import os
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from src.config import settings
from src.ingestion.chunker import load_and_chunk_policies

def build_vector_store():
    """Generates embeddings and stores policy chunks into ChromaDB."""
    print("⚡ Initializing HuggingFace Embedding Model...")
    embeddings = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL)
    
    # Load chunks
    chunks = load_and_chunk_policies()
    
    print(f"💾 Saving vector database to: {settings.CHROMA_DB_DIR}")
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=settings.CHROMA_DB_DIR
    )
    print("✅ Vector Database Ingestion Complete!")
    return vector_store

def get_retriever():
    """Returns persistent retriever for RAG pipeline."""
    embeddings = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL_NAME)
    vector_store = Chroma(
        persist_directory=settings.CHROMA_DB_DIR,
        embedding_function=embeddings
    )
    return vector_store.as_retriever(search_kwargs={"k": 3})

if __name__ == "__main__":
    build_vector_store()