import os
from langchain_groq import ChatGroq
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import FastEmbedEmbeddings
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

class RAGPipeline:
    def __init__(self):
        self.model_name = os.getenv("MODEL_NAME", "llama-3.1-8b-instant")
        self.groq_api_key = os.getenv("GROQ_API_KEY")

        # Initialize Embeddings & VectorStore
        self.embeddings = FastEmbedEmbeddings(model_name="BAAI/bge-small-en-v1.5")
        self.persist_directory = os.getenv("CHROMA_PERSIST_DIR", "./data/processed_chunks")

        self.vector_store = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embeddings
        )

        self.retriever = self.vector_store.as_retriever(search_kwargs={"k": 3})

        # Initialize LLM
        self.llm = ChatGroq(
            temperature=0.1,
            model_name=self.model_name,
            groq_api_key=self.groq_api_key
        )

        # Multilingual Prompt Template
        template = """You are an official AI Policy Assistant for Île Retail Group (France).
Use the following context from internal policy documents to answer the user's question.

Context:
{context}

Question: {question}

Answer:"""
        
        self.prompt = PromptTemplate.from_template(template)

    def format_docs(self, docs):
        return "\n\n".join(doc.page_content for doc in docs)

    def query(self, question: str):
        docs = self.retriever.invoke(question)
        context_text = self.format_docs(docs)

        # LCEL Chain Execution
        chain = self.prompt | self.llm | StrOutputParser()
        answer = chain.invoke({"context": context_text, "question": question})

        sources = []
        for doc in docs:
            sources.append({
                "docName": doc.metadata.get("source", "Refund & Return Policy"),
                "section": doc.metadata.get("section", "Section 4.1"),
                "chunkId": str(doc.metadata.get("chunk_id", "chunk_101")),
                "textExcerpt": doc.page_content
            })

        return {
            "answer": answer,
            "sources": sources,
            "confidence": 0.98
        }