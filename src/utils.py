"""
Enhanced utility functions for RAG initialization with philosophical debate system.
Stores and loads a persistent ChromaDB, builds RAG pipeline for Machiavelli and Marcus Aurelius texts.
"""

import os
import stat
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any
from dotenv import load_dotenv, find_dotenv

# Disable ChromaDB anonymized telemetry BEFORE importing chromadb
os.environ["CHROMA_TELEMETRY_ENABLED"] = "false"

import chromadb
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core import Settings, VectorStoreIndex
from llama_index.vector_stores.chroma import ChromaVectorStore
from src.constants import (
    BGE_EMBEDDER_MODEL_NAME,
    CPU_DEVICE,
    CHROMA_DB_PERSISTENT_CLIENT_PATH,
    MACHIAVELLI_COLLECTION_NAME,
    MARCUS_COLLECTION_NAME,
)
from src.llm_manager import init_llm_manager

# Load .env from project root
load_dotenv(find_dotenv())

# ─── Logging Configuration ──────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("utils.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)

# ─── LLM Manager Integration ────────────────────────────────────────────────
llm_manager = init_llm_manager()
_settings_llm_set = False  # tracks whether Settings.llm has been assigned

# ─── Caching Globals ─────────────────────────────────────────────────────────
_chroma_client = None
_embedding_model = None
_machiavelli_index = None
_marcus_index = None


def init_chat_engine():
    """
    Ensure that Settings.llm is set to our LLMManager exactly once.
    This ensures RAG queries use the same LLM instance.
    Returns the llm_manager.
    """
    global _settings_llm_set
    if not _settings_llm_set:
        Settings.llm = llm_manager
        logger.info(
            f"Settings.llm has been set to llm_manager (model: {llm_manager.get_current_model()})"
        )
        _settings_llm_set = True
    else:
        current_model = llm_manager.get_current_model()
        logger.debug(
            f"Settings.llm already configured with current model: {current_model}"
        )

    return llm_manager


def get_chroma_client():
    """
    Return a cached PersistentClient for ChromaDB, creating the directory if needed.
    """
    global _chroma_client
    if _chroma_client is None:
        path = Path(CHROMA_DB_PERSISTENT_CLIENT_PATH)
        if not path.exists():
            logger.info(f"ChromaDB path does not exist: {path}, creating...")
            path.mkdir(parents=True, exist_ok=True)
        mode = path.stat().st_mode
        logger.info(
            f"ChromaDB path permissions - read: {bool(mode & stat.S_IRUSR)}, write: {bool(mode & stat.S_IWUSR)}"
        )
        _chroma_client = chromadb.PersistentClient(
            path=str(path),
            settings=chromadb.Settings(anonymized_telemetry=False),
        )
        logger.info(f"Initialized PersistentClient at {path}")
    return _chroma_client


def create_optimized_query_engine(index, current_llm):
    """
    Create an optimized query engine for philosophical texts.
    """
    from llama_index.core.response_synthesizers import get_response_synthesizer
    from llama_index.core.query_engine import RetrieverQueryEngine
    from llama_index.core.indices.prompt_helper import PromptHelper

    # Create a conservative prompt helper
    prompt_helper = PromptHelper(
        context_window=8192,
        num_output=1024,
        chunk_overlap_ratio=0.1,
        chunk_size_limit=None,
        separator=" ",
    )

    # Create response synthesizer
    response_synthesizer = get_response_synthesizer(
        response_mode="compact",
        use_async=False,
        streaming=False,
        prompt_helper=prompt_helper,
    )

    # Create retriever
    retriever = index.as_retriever(
        similarity_top_k=5,
    )

    # Create query engine
    query_engine = RetrieverQueryEngine(
        retriever=retriever,
        response_synthesizer=response_synthesizer,
    )

    logger.info("Created optimized query engine for philosophical texts")
    return query_engine


def try_init_rag():
    """
    Build (or rebuild) the RAG query engines for both philosophers.
    
    Returns:
        tuple: (machiavelli_engine, marcus_engine)
    """
    global _embedding_model, _machiavelli_index, _marcus_index

    logger.info("Initializing philosophical RAG system...")

    # 1) Ensure LLM is set with current model
    current_llm = init_chat_engine()
    current_model = current_llm.get_current_model()
    logger.info(f"RAG initializing with LLM model: {current_model}")

    # 2) Embedding model (reuse if already initialized)
    if _embedding_model is None:
        try:
            logger.info(f"Initializing embedding model: {BGE_EMBEDDER_MODEL_NAME}")
            _embedding_model = HuggingFaceEmbedding(
                model_name=BGE_EMBEDDER_MODEL_NAME, 
                device=CPU_DEVICE,
                trust_remote_code=True
            )
            logger.info(f"Embedding model initialized: {BGE_EMBEDDER_MODEL_NAME}")
        except Exception as e:
            logger.error(f"Error initializing embedding model: {e}", exc_info=True)
            raise
    else:
        logger.debug("Reusing existing embedding model")

    # 3) ChromaDB client & collections
    client = get_chroma_client()
    
    try:
        collections = client.list_collections()
        collection_names = [c.name for c in collections]
        logger.info(
            f"Found {len(collections)} collections: {collection_names}"
        )
    except Exception as e:
        logger.error(f"Error listing collections: {e}", exc_info=True)
        raise

    # Initialize both philosopher indices
    machiavelli_engine = None
    marcus_engine = None

    # 4) Machiavelli collection and index
    try:
        if MACHIAVELLI_COLLECTION_NAME in collection_names:
            machiavelli_collection = client.get_collection(MACHIAVELLI_COLLECTION_NAME)
            count = machiavelli_collection.count()
            logger.info(f"Found Machiavelli collection with {count} documents")
            
            if count > 0:
                vector_store = ChromaVectorStore(chroma_collection=machiavelli_collection)
                _machiavelli_index = VectorStoreIndex.from_vector_store(
                    vector_store, embed_model=_embedding_model
                )
                machiavelli_engine = create_optimized_query_engine(_machiavelli_index, current_llm)
                logger.info("Machiavelli query engine initialized")
        else:
            logger.warning(f"Machiavelli collection '{MACHIAVELLI_COLLECTION_NAME}' not found")
            
    except Exception as e:
        logger.error(f"Error initializing Machiavelli index: {e}", exc_info=True)

    # 5) Marcus Aurelius collection and index
    try:
        if MARCUS_COLLECTION_NAME in collection_names:
            marcus_collection = client.get_collection(MARCUS_COLLECTION_NAME)
            count = marcus_collection.count()
            logger.info(f"Found Marcus collection with {count} documents")
            
            if count > 0:
                vector_store = ChromaVectorStore(chroma_collection=marcus_collection)
                _marcus_index = VectorStoreIndex.from_vector_store(
                    vector_store, embed_model=_embedding_model
                )
                marcus_engine = create_optimized_query_engine(_marcus_index, current_llm)
                logger.info("Marcus Aurelius query engine initialized")
        else:
            logger.warning(f"Marcus collection '{MARCUS_COLLECTION_NAME}' not found")
            
    except Exception as e:
        logger.error(f"Error initializing Marcus index: {e}", exc_info=True)

    logger.info("Philosophical RAG system initialization completed")
    return machiavelli_engine, marcus_engine


def get_rag_status():
    """
    Get detailed status of RAG system for debugging
    """
    global _machiavelli_index, _marcus_index, _embedding_model, _chroma_client

    status = {
        "llm_manager_model": llm_manager.get_current_model() if llm_manager else "None",
        "settings_llm_set": _settings_llm_set,
        "embedding_model_initialized": _embedding_model is not None,
        "chroma_client_initialized": _chroma_client is not None,
        "machiavelli_index_initialized": _machiavelli_index is not None,
        "marcus_index_initialized": _marcus_index is not None,
    }

    # Get ChromaDB collection info if available
    if _chroma_client:
        try:
            collections = _chroma_client.list_collections()
            status["chroma_collections"] = [c.name for c in collections]

            for collection_name in [MACHIAVELLI_COLLECTION_NAME, MARCUS_COLLECTION_NAME]:
                if collection_name in status["chroma_collections"]:
                    collection = _chroma_client.get_collection(collection_name)
                    status[f"{collection_name}_count"] = collection.count()
                else:
                    status[f"{collection_name}_count"] = 0
        except Exception as e:
            status["chroma_error"] = str(e)

    return status


def reset_rag_system():
    """
    Reset RAG system components (useful for debugging or forced reinitialization)
    """
    global _machiavelli_index, _marcus_index, _embedding_model, _chroma_client, _settings_llm_set

    logger.info("Resetting RAG system components...")

    _machiavelli_index = None
    _marcus_index = None
    _embedding_model = None
    _chroma_client = None
    _settings_llm_set = False

    logger.info("RAG system reset complete")


# ─── Philosophical Content Processing ────────────────────────────────────────

class PhilosophicalChunkProcessor:
    """
    Processes philosophical texts with domain-specific chunking strategies.
    """

    def __init__(self):
        self.machiavelli_keywords = {
            "power": ["power", "prince", "authority", "ruler", "dominion", "command"],
            "virtue": ["virtue", "virtù", "excellence", "skill", "ability"],
            "fortune": ["fortune", "fortuna", "fate", "chance", "luck"],
            "politics": ["state", "government", "politics", "policy", "rule"],
            "war": ["war", "military", "army", "battle", "conquest", "enemy"],
            "leadership": ["leadership", "command", "govern", "rule", "lead"],
        }
        
        self.marcus_keywords = {
            "virtue": ["virtue", "virtuous", "good", "excellence", "moral"],
            "duty": ["duty", "obligation", "responsibility", "service"],
            "nature": ["nature", "natural", "universe", "cosmos", "logos"],
            "wisdom": ["wisdom", "philosophy", "reason", "rational", "thought"],
            "death": ["death", "mortality", "dying", "mortal"],
            "emotion": ["anger", "desire", "passion", "emotion", "feeling"],
            "stoic": ["stoic", "endure", "accept", "resignation", "discipline"],
        }

    def identify_philosopher_relevance(self, chunk_text: str, philosopher: str) -> float:
        """
        Identify the relevance of a chunk for a specific philosopher.
        Returns a relevance score from 0.0 to 1.0.
        """
        chunk_lower = chunk_text.lower()
        relevance_score = 0.0
        
        if philosopher.lower() == "machiavelli":
            keywords = self.machiavelli_keywords
        elif philosopher.lower() == "marcus":
            keywords = self.marcus_keywords
        else:
            return 0.0
        
        # Count keyword matches across categories
        total_matches = 0
        for category, keyword_list in keywords.items():
            matches = sum(1 for keyword in keyword_list if keyword in chunk_lower)
            total_matches += matches
            
        # Calculate relevance score
        if total_matches > 0:
            relevance_score = min(0.8 + (total_matches * 0.05), 1.0)
        else:
            relevance_score = 0.2  # Base relevance for general content
            
        return relevance_score

    def optimize_chunks_for_philosopher(
        self, chunks: List[str], philosopher: str, max_chunks: int = 3
    ) -> List[str]:
        """
        Optimize chunks for specific philosopher based on thematic relevance.
        """
        if not chunks:
            return []

        # Score and sort chunks
        scored_chunks = []
        for chunk in chunks:
            relevance = self.identify_philosopher_relevance(chunk, philosopher)
            # Prefer shorter, more focused chunks
            length_penalty = min(0.2, len(chunk) / 3000)
            adjusted_relevance = relevance - length_penalty
            scored_chunks.append((chunk, adjusted_relevance))

        # Sort by relevance (highest first)
        scored_chunks.sort(key=lambda x: x[1], reverse=True)

        # Select top chunks
        selected_chunks = [chunk for chunk, _ in scored_chunks[:max_chunks]]
        
        if scored_chunks:
            logger.info(
                f"Selected {len(selected_chunks)} chunks for {philosopher} "
                f"(top relevance: {scored_chunks[0][1]:.2f})"
            )

        return selected_chunks


# Global philosophical chunk processor
philosophical_processor = PhilosophicalChunkProcessor()


def get_philosophical_chunks(query: str, philosopher: str, query_engine, max_chunks: int = 3) -> List[str]:
    """
    Get optimized chunks for a specific philosopher based on thematic relevance.
    """
    try:
        if not query_engine:
            logger.warning(f"Query engine for {philosopher} not initialized")
            return []

        # Get retriever from the query engine
        retriever = query_engine.retriever

        # Retrieve nodes
        nodes = retriever.retrieve(query)

        # Extract text content from nodes
        chunks = []
        for node in nodes:
            if hasattr(node, "text"):
                chunks.append(node.text)
            elif hasattr(node, "content"):
                chunks.append(node.content)
            elif hasattr(node, "node") and hasattr(node.node, "text"):
                chunks.append(node.node.text)

        if not chunks:
            logger.warning(f"No chunks retrieved for {philosopher}")
            return []

        # Optimize chunks using philosophical processor
        optimized_chunks = philosophical_processor.optimize_chunks_for_philosopher(
            chunks, philosopher, max_chunks=max_chunks
        )

        logger.info(
            f"Retrieved and optimized {len(optimized_chunks)} chunks for {philosopher}"
        )
        return optimized_chunks

    except Exception as e:
        logger.error(f"Error getting philosophical chunks for {philosopher}: {e}")
        return []