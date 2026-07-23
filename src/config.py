import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    MODEL_NAME: str = "llama-3.3-70b-versatile"
    EMBEDDING_MODEL_NAME: str = os.getenv("EMBEDDING_MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")
    
    # Vector store path matching attributes
    PROCESSED_CHUNKS_DIR: str = os.getenv("CHROMA_DB_DIR", "data/processed_chunks")
    CHROMA_DB_DIR: str = os.getenv("CHROMA_DB_DIR", "data/processed_chunks")
    RAW_POLICIES_DIR: str = os.getenv("RAW_POLICIES_DIR", "data/raw_policies")
    
    # Chunking settings
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    
    # Redis settings
    REDIS_HOST: str = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT: int = int(os.getenv("REDIS_PORT", 6379))
    REDIS_TTL: int = 3600

settings = Settings()