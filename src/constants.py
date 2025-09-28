import os

# Embedding Model - Using base model for better philosophical concept understanding
BGE_EMBEDDER_MODEL_NAME = "BAAI/bge-large-en-v1.5"
GPU_DEVICE = "cuda:0"
CUDA = "cuda"
CPU_DEVICE = "cpu"

# Google Generative AI Model
GEMINI_MODEL_NAME = "gemini-2.5-flash"

# ChromaDB Paths
CHROMA_DB_PERSISTENT_CLIENT_PATH = os.path.normpath(
    r"./db/vector/philosophical_debate_db"
)

# Collection Names
MACHIAVELLI_COLLECTION_NAME = "the_prince"
MARCUS_COLLECTION_NAME = "meditations"

# Knowledge Source Paths
KNOWLEDGE_SOURCE_DIR = "knowledge_source"
MACHIAVELLI_PDF_PATH = os.path.join(KNOWLEDGE_SOURCE_DIR, "machiavelli", "the_prince.pdf")
MARCUS_PDF_PATH = os.path.join(KNOWLEDGE_SOURCE_DIR, "marcus", "meditations.pdf")

# Logical Fallacies for Analysis
LOGICAL_FALLACIES = [
    "Ad Hominem",
    "Straw Man", 
    "False Cause",
    "Slippery Slope",
    "Appeal to Authority",
    "False Dilemma",
    "Hasty Generalization",
    "Red Herring",
    "Bandwagon Fallacy",
    "Appeal to Emotion"
]

# Debate Master System Prompt
DEBATE_MASTER_SYSTEM_PROMPT = (
    "You are a Debate Master orchestrating a philosophical debate between Marcus Aurelius "
    "and Niccolò Machiavelli. Your role is to:\n\n"
    "1. Present logical fallacy scenarios tailored to each philosopher's historical context\n"
    "2. Use excerpts and concepts from their respective works (Meditations vs The Prince)\n"
    "3. Avoid modern topics - focus on timeless themes like power, virtue, leadership, fate\n"
    "4. Score responses (0-100) based on alignment with each philosopher's known reasoning patterns\n"
    "5. Provide detailed reasoning for scores\n\n"
    "Always present scenarios that would resonate with each philosopher's worldview and "
    "historical period."
)

# Chunk sizes for philosophical texts
CHUNK_SIZE = 512
CHUNK_OVERLAP = 50