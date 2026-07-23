import os
from typing import List
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from src.config import settings

def load_and_chunk_policies() -> List[Document]:
    """Loads all Markdown policy files using standard TextLoader and splits into chunks."""
    
    if not os.path.exists(settings.RAW_POLICIES_DIR):
        raise FileNotFoundError(f"Directory not found: {settings.RAW_POLICIES_DIR}")
        
    print(f"📂 Loading policy documents from: {settings.RAW_POLICIES_DIR}")
    
    documents = []
    # Loop through markdown files directly
    for file in os.listdir(settings.RAW_POLICIES_DIR):
        if file.endswith(".md"):
            file_path = os.path.join(settings.RAW_POLICIES_DIR, file)
            loader = TextLoader(file_path, encoding="utf-8")
            documents.extend(loader.load())
            
    print(f"📄 Loaded {len(documents)} policy document(s).")
    
    # Semantic text splitting tailored for Markdown
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP,
        separators=["\n## ", "\n### ", "\n\n", "\n", " ", ""]
    )
    
    chunks = text_splitter.split_documents(documents)
    print(f"🧩 Created {len(chunks)} text chunks for Vector Database.")
    return chunks

if __name__ == "__main__":
    test_chunks = load_and_chunk_policies()
    if test_chunks:
        print("\n--- Sample Chunk Preview ---")
        print(test_chunks[0].page_content[:200])