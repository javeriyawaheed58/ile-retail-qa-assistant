from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from src.rag.chain import RAGPipeline
import time

router = APIRouter()
rag_service = RAGPipeline()

# In-Memory Real-Time Metrics Tracker
analytics_data = {
    "total_queries": 0,
    "total_latency_ms": 0,
    "voice_queries": 0,
    "text_queries": 0,
    "topic_counts": {
        "Damaged Goods & Refunds": 0,
        "Loyalty Points & Promos": 0,
        "Store Operations & Security": 0
    }
}

class QueryRequest(BaseModel):
    question: str
    is_voice: bool = False

@router.post("/query")
async def process_query(request: QueryRequest):
    try:
        start_time = time.time()
        
        # Exact vector retrieval measurement
        retrieval_start = time.time()
        docs = rag_service.retriever.invoke(request.question)
        retrieval_ms = round((time.time() - retrieval_start) * 1000, 1)
        
        # Full chain response execution
        result = rag_service.query(request.question)
        total_latency = round((time.time() - start_time) * 1000, 2)

        # Update Analytics
        analytics_data["total_queries"] += 1
        analytics_data["total_latency_ms"] += total_latency
        
        if request.is_voice:
            analytics_data["voice_queries"] += 1
        else:
            analytics_data["text_queries"] += 1

        # Heuristic Topic Classifier based on Query Keywords
        q_lower = request.question.lower()
        if any(k in q_lower for k in ["refund", "return", "damaged", "product", "receipt"]):
            analytics_data["topic_counts"]["Damaged Goods & Refunds"] += 1
        elif any(k in q_lower for k in ["loyalty", "promo", "point", "discount", "tier", "voucher"]):
            analytics_data["topic_counts"]["Loyalty Points & Promos"] += 1
        else:
            analytics_data["topic_counts"]["Store Operations & Security"] += 1
        
        return {
            "answer": result["answer"],
            "sources": result["sources"],
            "confidence": result.get("confidence", 0.98),
            "latency_ms": total_latency,
            "retrieval_latency_ms": retrieval_ms,
            "cached": False
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/analytics")
async def get_analytics():
    total = analytics_data["total_queries"]
    avg_latency = round(analytics_data["total_latency_ms"] / total / 1000, 2) if total > 0 else 0.0
    voice_ratio = round((analytics_data["voice_queries"] / total) * 100) if total > 0 else 0

    topics = analytics_data["topic_counts"]
    topic_percentages = {
        k: round((v / total) * 100) if total > 0 else 0 
        for k, v in topics.items()
    }

    return {
        "total_queries": total,
        "avg_response_time": f"{avg_latency}s" if avg_latency > 0 else "0.0s",
        "voice_ratio": f"{voice_ratio}%",
        "text_ratio": f"{100 - voice_ratio}%",
        "indexed_docs": 3,
        "topics": topic_percentages
    }