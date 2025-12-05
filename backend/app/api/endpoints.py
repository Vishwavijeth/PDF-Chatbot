from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from app.services.pdf_service import save_upload_file, load_and_split_pdf
from app.services.rag_service import create_vector_store, get_answer
from pydantic import BaseModel

router = APIRouter()

class ChatRequest(BaseModel):
    question: str

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    try:
        file_path = await save_upload_file(file)
        chunks = load_and_split_pdf(file_path)
        create_vector_store(chunks)
        return {"message": "PDF processed successfully", "chunks": len(chunks)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/chat")
async def chat(request: ChatRequest):
    try:
        response = get_answer(request.question)
        if isinstance(response, str):
             return {"answer": response}
        return {"answer": response["result"], "sources": [doc.metadata for doc in response["source_documents"]]}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
