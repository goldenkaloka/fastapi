from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from app.services.rag_engine import rag_engine
from typing import Optional


router = APIRouter()


class QueryRequest(BaseModel):
    question: str
    note_id: str
    course_id: str
    history: list[dict] = []


@router.post("/query")
async def copilot_query(request: QueryRequest):
    """
    Stream RAG response using Server-Sent Events
    
    The AI will:
    1. Generate embedding for the question
    2. Search vector store for relevant chunks
    3. Use Gemini Pro to generate context-aware answer
    4. Stream response back to client
    """
    
    async def generate():
        try:
            # Stream chunks from RAG engine
            async for chunk in rag_engine.query_stream(
                question=request.question,
                note_id=request.note_id,
                history=request.history
            ):
                # Format as Server-Sent Events
                yield f"data: {chunk}\n\n"
                
        except Exception as e:
            yield f"data: [ERROR] {str(e)}\n\n"
        finally:
            yield "data: [DONE]\n\n"
    
    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )


class SearchRequest(BaseModel):
    query: str
    course_id: str
    limit: int = 10


@router.post("/search")
async def semantic_search(request: SearchRequest):
    """
    Perform semantic search across all course notes
    """
    try:
        results = await rag_engine.semantic_search(
            query=request.query,
            course_id=request.course_id,
            limit=request.limit
        )
        return {"results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
