from fastapi import APIRouter, UploadFile, File, HTTPException
import tempfile
import os

from app.ingestion import ingest_pdf
from app.extraction.orchestrator import extract_fields
from app.explainability.reasoning import calculate_confidence
from app.routing.router import route_claim

router = APIRouter()

@router.post("/fnol/process")
async def process_fnol(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files supported")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    try:
        text = ingest_pdf(tmp_path)

        if not text or not text.strip():
            raise HTTPException(
                status_code=422,
                detail="Unable to extract text from PDF"
            )

        fields, validation = extract_fields(text)
        confidence = calculate_confidence(fields)
        routing = route_claim(validation, confidence)

        return {
            "extracted_fields": fields.model_dump(),
            "validation": validation,
            "confidence": confidence,
            "routing": routing,
        }

    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
