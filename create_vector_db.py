"""
Standalone script to create vector databases for philosophical debate system.
Processes The Prince (Machiavelli) and Meditations (Marcus Aurelius) PDFs.
"""
import os
import stat
import logging
from pathlib import Path
from typing import List, Optional
import fitz  # PyMuPDF for PDF processing
from dotenv import load_dotenv, find_dotenv
# Disable ChromaDB telemetry
os.environ["CHROMA_TELEMETRY_ENABLED"] = "false"
import chromadb
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core import Document, VectorStoreIndex
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core.node_parser import SentenceSplitter
from src.constants import (
    BGE_EMBEDDER_MODEL_NAME,
    GPU_DEVICE,
    CHROMA_DB_PERSISTENT_CLIENT_PATH,
    MACHIAVELLI_COLLECTION_NAME,
    MARCUS_COLLECTION_NAME,
    MACHIAVELLI_PDF_PATH,
    MARCUS_PDF_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

# Load environment
load_dotenv(find_dotenv())

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("vector_db_creation.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)

class PhilosophicalVectorDBCreator:
    """Creates and manages vector databases for philosophical texts"""
    
    def __init__(self):
        self.embedding_model = None
        self.chroma_client = None
        self.text_splitter = SentenceSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
        )
        
    def initialize_components(self):
        """Initialize embedding model and ChromaDB client"""
        
        # Initialize embedding model
        if not self.embedding_model:
            logger.info(f"Initializing embedding model: {BGE_EMBEDDER_MODEL_NAME}")
            logger.info("Using GPU device for embeddings - GTX 1050 4GB VRAM")
            try:
                self.embedding_model = HuggingFaceEmbedding(
                    model_name=BGE_EMBEDDER_MODEL_NAME,
                    device=GPU_DEVICE,
                    trust_remote_code=True
                )
                logger.info("Embedding model initialized successfully on GPU")
            except Exception as e:
                logger.error(f"Failed to initialize embedding model on GPU: {e}")
                logger.warning("Falling back to CPU for embeddings")
                self.embedding_model = HuggingFaceEmbedding(
                    model_name=BGE_EMBEDDER_MODEL_NAME,
                    device="cpu",
                    trust_remote_code=True
                )
                logger.info("Embedding model initialized successfully on CPU")
        
        # Initialize ChromaDB client
        if not self.chroma_client:
            db_path = Path(CHROMA_DB_PERSISTENT_CLIENT_PATH)
            if not db_path.exists():
                logger.info(f"Creating ChromaDB directory: {db_path}")
                db_path.mkdir(parents=True, exist_ok=True)
            
            # Check permissions
            mode = db_path.stat().st_mode
            logger.info(
                f"ChromaDB permissions - read: {bool(mode & stat.S_IRUSR)}, "
                f"write: {bool(mode & stat.S_IWUSR)}"
            )
            
            try:
                self.chroma_client = chromadb.PersistentClient(
                    path=str(db_path),
                    settings=chromadb.Settings(anonymized_telemetry=False),
                )
                logger.info(f"ChromaDB client initialized at: {db_path}")
            except Exception as e:
                logger.error(f"Failed to initialize ChromaDB client: {e}")
                raise
    
    def validate_pdf_paths(self):
        """Validate that both PDF files exist"""
        missing_files = []
        
        if not os.path.exists(MACHIAVELLI_PDF_PATH):
            missing_files.append(f"Machiavelli PDF: {MACHIAVELLI_PDF_PATH}")
        
        if not os.path.exists(MARCUS_PDF_PATH):
            missing_files.append(f"Marcus Aurelius PDF: {MARCUS_PDF_PATH}")
            
        if missing_files:
            error_msg = "Missing PDF files:\n" + "\n".join(f"- {f}" for f in missing_files)
            logger.error(error_msg)
            raise FileNotFoundError(error_msg)
        
        logger.info("PDF file validation successful")
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF using PyMuPDF"""
        logger.info(f"Extracting text from: {pdf_path}")
        
        try:
            doc = fitz.open(pdf_path)
            text = ""
            total_pages = len(doc)
            
            for page_num in range(total_pages):
                page = doc.load_page(page_num)
                page_text = page.get_text()
                text += page_text
                
                # Log progress for large documents
                if (page_num + 1) % 10 == 0:
                    logger.debug(f"Processed {page_num + 1}/{total_pages} pages")
            
            logger.info(f"Extracted {len(text):,} characters from {total_pages} pages")
            doc.close()
            return text
            
        except Exception as e:
            logger.error(f"Failed to extract text from {pdf_path}: {e}")
            raise
    
    def create_documents_from_text(self, text: str, source: str) -> List[Document]:
        """Split text into chunks and create LlamaIndex Documents"""
        logger.info(f"Splitting text from {source} into chunks")
        
        # Split text into chunks
        chunks = self.text_splitter.split_text(text)
        logger.info(f"Created {len(chunks)} chunks from {source}")
        
        # Create Document objects with metadata
        documents = []
        for i, chunk in enumerate(chunks):
            doc = Document(
                text=chunk,
                metadata={
                    "source": source,
                    "chunk_id": i,
                    "total_chunks": len(chunks),
                    "chunk_size": len(chunk)
                }
            )
            documents.append(doc)
        
        # Log chunk statistics
        avg_chunk_size = sum(len(chunk) for chunk in chunks) // len(chunks) if chunks else 0
        logger.info(f"Average chunk size: {avg_chunk_size} characters")
        
        return documents
    
    def create_or_get_collection(self, collection_name: str) -> chromadb.Collection:
        """Create or retrieve a ChromaDB collection"""
        try:
            # Try to get existing collection
            collection = self.chroma_client.get_or_create_collection(collection_name)
            count = collection.count()
            logger.info(f"Found or created collection '{collection_name}' with {count} documents")
            return collection
        except Exception as e:
            logger.error(f"Failed to create/get collection {collection_name}: {e}")
            raise
    
    def build_vector_index(self, documents: List[Document], collection_name: str) -> VectorStoreIndex:
        """Build VectorStoreIndex from documents with explicit insertion"""
        logger.info(f"Building vector index for {collection_name} with {len(documents)} documents")
        
        # Get or create collection
        collection = self.create_or_get_collection(collection_name)
        
        # Explicitly add documents to ChromaDB
        try:
            embeddings = self.embedding_model.get_text_embedding_batch([doc.text for doc in documents])
            collection.add(
                ids=[f"{collection_name}_doc_{i}" for i in range(len(documents))],
                embeddings=embeddings,
                documents=[doc.text for doc in documents],
                metadatas=[doc.metadata for doc in documents]
            )
            logger.info(f"Manually added {len(documents)} documents to {collection_name}. Count: {collection.count()}")
        except Exception as e:
            logger.error(f"Failed to manually add documents to {collection_name}: {e}")
            raise
        
        # Create vector store
        vector_store = ChromaVectorStore(chroma_collection=collection)
        
        # Build index
        try:
            index = VectorStoreIndex.from_documents(
                documents,
                vector_store=vector_store,
                embed_model=self.embedding_model,
                show_progress=True
            )
            
            # Verify index creation
            final_count = collection.count()
            logger.info(f"Vector index built for {collection_name}: {final_count} documents stored")
            if final_count == 0:
                logger.warning(f"No documents stored in {collection_name}. Sample document: {documents[0].text[:100]}...")
            else:
                sample_data = collection.peek(limit=5)
                logger.info(f"Sample data from {collection_name}: {sample_data.get('documents', [])[:2]}")
            
            return index
            
        except Exception as e:
            logger.error(f"Failed to build vector index for {collection_name}: {e}")
            raise
    
    def process_book(self, pdf_path: str, collection_name: str, book_title: str) -> VectorStoreIndex:
        """Complete processing pipeline for one book"""
        logger.info(f"Processing {book_title}...")
        
        # Check if collection already exists with data
        try:
            collection = self.chroma_client.get_collection(collection_name)
            if collection.count() > 0:
                logger.info(f"Collection {collection_name} already exists with {collection.count()} documents. Skipping processing.")
                vector_store = ChromaVectorStore(chroma_collection=collection)
                index = VectorStoreIndex.from_vector_store(
                    vector_store,
                    embed_model=self.embedding_model
                )
                return index
        except Exception:
            pass  # Collection doesn't exist, continue with processing
        
        # Extract text from PDF
        text = self.extract_text_from_pdf(pdf_path)
        
        # Create documents
        documents = self.create_documents_from_text(text, book_title)
        
        # Build vector index
        index = self.build_vector_index(documents, collection_name)
        
        logger.info(f"Completed processing {book_title}")
        return index
    
    def create_both_databases(self) -> tuple[VectorStoreIndex, VectorStoreIndex]:
        """Create vector databases for both philosophical works"""
        logger.info("Starting creation of philosophical vector databases")
        
        # Validate PDF files exist
        self.validate_pdf_paths()
        
        # Initialize components
        self.initialize_components()
        
        # Process Machiavelli's "The Prince"
        logger.info("=" * 50)
        logger.info("PROCESSING MACHIAVELLI'S 'THE PRINCE'")
        logger.info("=" * 50)
        
        machiavelli_index = self.process_book(
            MACHIAVELLI_PDF_PATH,
            MACHIAVELLI_COLLECTION_NAME,
            "The Prince by Niccolò Machiavelli"
        )
        
        # Process Marcus Aurelius' "Meditations"
        logger.info("=" * 50)
        logger.info("PROCESSING MARCUS AURELIUS' 'MEDITATIONS'")
        logger.info("=" * 50)
        
        marcus_index = self.process_book(
            MARCUS_PDF_PATH,
            MARCUS_COLLECTION_NAME,
            "Meditations by Marcus Aurelius"
        )
        
        logger.info("=" * 50)
        logger.info("VECTOR DATABASE CREATION COMPLETED")
        logger.info("=" * 50)
        
        # Log summary
        self.log_database_summary()
        
        return machiavelli_index, marcus_index
    
    def test_retrieval(self, machiavelli_index: VectorStoreIndex, marcus_index: VectorStoreIndex):
        """Test retrieval functionality on both indices"""
        logger.info("Testing retrieval capabilities...")
        
        test_queries = [
            "leadership and power",
            "virtue and ethics",
            "fate and fortune"
        ]
        
        for query in test_queries:
            logger.info(f"Testing query: '{query}'")
            
            # Test Machiavelli
            machiavelli_retriever = machiavelli_index.as_retriever(similarity_top_k=3)
            machiavelli_nodes = machiavelli_retriever.retrieve(query)
            logger.info(f"  Machiavelli: {len(machiavelli_nodes)} chunks retrieved")
            for i, node in enumerate(machiavelli_nodes):
                logger.info(f"    Chunk {i+1}: {node.text[:100]}...")
            
            # Test Marcus
            marcus_retriever = marcus_index.as_retriever(similarity_top_k=3)
            marcus_nodes = marcus_retriever.retrieve(query)
            logger.info(f"  Marcus: {len(marcus_nodes)} chunks retrieved")
            for i, node in enumerate(marcus_nodes):
                logger.info(f"    Chunk {i+1}: {node.text[:100]}...")
    
    def log_database_summary(self):
        """Log summary of created databases"""
        try:
            collections = self.chroma_client.list_collections()
            logger.info(f"Total collections: {len(collections)}")
            
            for collection in collections:
                count = collection.count()
                logger.info(f"- {collection.name}: {count:,} chunks")
                if count > 0:
                    sample_data = collection.peek(limit=5)
                    logger.info(f"Sample data from {collection.name}: {sample_data.get('documents', [])[:2]}")
                else:
                    logger.warning(f"No documents found in {collection.name}")
        except Exception as e:
            logger.error(f"Error getting database summary: {e}")
    
    def get_database_status(self) -> dict:
        """Get comprehensive status of both databases"""
        if not self.chroma_client:
            return {"status": "not_initialized"}
        
        try:
            collections = self.chroma_client.list_collections()
            collection_names = [c.name for c in collections]
            
            status = {
                "status": "initialized",
                "total_collections": len(collections),
                "collections": {},
                "embedding_model": BGE_EMBEDDER_MODEL_NAME,
                "device": GPU_DEVICE
            }
            
            for collection in collections:
                count = collection.count()
                status["collections"][collection.name] = {
                    "document_count": count,
                    "exists": True
                }
            
            # Check target collections
            status["machiavelli_ready"] = MACHIAVELLI_COLLECTION_NAME in collection_names
            status["marcus_ready"] = MARCUS_COLLECTION_NAME in collection_names
            status["both_ready"] = status["machiavelli_ready"] and status["marcus_ready"]
            
            return status
            
        except Exception as e:
            return {"status": "error", "error": str(e)}

def main():
    """Main execution function"""
    print("Philosophical Vector Database Creator")
    print("=" * 40)
    print(f"Target GPU: GTX 1050 4GB VRAM (using GPU for embeddings)")
    print(f"Embedding Model: {BGE_EMBEDDER_MODEL_NAME}")
    print(f"LLM Model: gemini-2.5-flash")
    print("=" * 40)
    
    creator = PhilosophicalVectorDBCreator()
    
    try:
        # Create both databases
        machiavelli_index, marcus_index = creator.create_both_databases()
        
        # Test retrieval
        creator.test_retrieval(machiavelli_index, marcus_index)
        
        # Final status
        status = creator.get_database_status()
        
        print("\n" + "="*50)
        print("VECTOR DATABASE CREATION SUCCESS!")
        print("="*50)
        print(f"Collections created: {status['total_collections']}")
        for name, info in status['collections'].items():
            print(f"- {name}: {info['document_count']:,} chunks")
        print(f"\nBoth databases ready: {status['both_ready']}")
        print("\nDatabases are ready for philosophical debate analysis!")
        
        return True
        
    except Exception as e:
        logger.error(f"Failed to create vector databases: {e}")
        print(f"\nERROR: {e}")
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        exit(1)