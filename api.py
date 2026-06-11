from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil, os

from ingestion.parser import parse_file
from ingestion.chunker import chunk_documents
from ingestion.embedder import store_chunks
from rag.retriever import get_rag_chain
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Doc Intelligence API", version="1.0")



app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ── Modèles Pydantic ──────────────────────────
class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    question: str
    answer: str
    sources: list[dict]

# ── Endpoints ────────────────────────────────
@app.get("/health")
def health():
    return {"status": "ok", "message": "Doc Intelligence API running"}

@app.post("/ingest")
async def ingest_document(file: UploadFile = File(...)):
    # Vérifier format
    if not file.filename.endswith((".pdf", ".docx")):
        raise HTTPException(400, "Format non supporté. PDF ou DOCX uniquement.")
    
    # Sauvegarder temporairement
    tmp_path = f"./tmp_{file.filename}"
    with open(tmp_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    
    try:
        docs = parse_file(tmp_path)
        chunks = chunk_documents(docs)
        store_chunks(chunks)
        return {
            "status": "success",
            "filename": file.filename,
            "chunks_created": len(chunks)
        }
    finally:
        os.remove(tmp_path)

@app.post("/chat", response_model=AnswerResponse)
async def chat(request: QuestionRequest):
    if not request.question.strip():
        raise HTTPException(400, "Question vide.")
    
    chain, retriever = get_rag_chain()
    
    answer = chain.invoke(request.question)
    docs = retriever.invoke(request.question)
    
    sources = [
        {
            "file": doc.metadata.get("source", "?"),
            "page": doc.metadata.get("page", "?")
        }
        for doc in docs
    ]
    
    return AnswerResponse(
        question=request.question,
        answer=answer,
        sources=sources
    )
