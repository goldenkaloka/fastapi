from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from pydantic import BaseModel
from app.services.document_processor import document_processor
from app.services.rag_engine import rag_engine


router = APIRouter()


class UploadResponse(BaseModel):
    success: bool
    note_id: str
    chunks_count: int
    message: str


@router.post("/upload", response_model=UploadResponse)
async def upload_and_analyze(
    file: UploadFile = File(...),
    note_id: str = Form(...),
    course_id: str = Form(...)
):
    """
    Upload a document and process it with RAG
    
    Steps:
    1. Extract text from PDF/DOCX
    2. Chunk text intelligently
    3. Generate embeddings
    4. Store in pgvector
    """
    try:
        # Validate file size (limit: 10MB)
        # Note: 10MB limit is set to prevent memory issues on small servers.
        # Can be increased if running on a server with >2GB RAM.
        MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB
        
        # Check size without reading if content-length is available
        content_length = file.headers.get("content-length")
        if content_length and int(content_length) > MAX_FILE_SIZE:
             raise HTTPException(
                status_code=400,
                detail=f"File too large. Maximum size is {MAX_FILE_SIZE / (1024*1024)}MB"
            )

        # Read file
        file_bytes = await file.read()
        
        if len(file_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File too large. Maximum size is {MAX_FILE_SIZE / (1024*1024)}MB"
            )
        
        # Extract text
        text = await document_processor.extract_text(
            file_bytes, 
            file.content_type or file.filename
        )
        
        if not text or len(text) < 50:
            raise HTTPException(
                status_code=400,
                detail="Document contains too little text to process"
            )
        
        # Process with RAG engine
        result = await rag_engine.process_document(text, note_id)
        
        return UploadResponse(
            success=True,
            note_id=note_id,
            chunks_count=result["chunks_count"],
            message=f"Successfully processed {result['chunks_count']} chunks"
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")
