# PFC/app/routes.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from .ibm_api import IBMWatsonxNLU
from .utils import process_nlu_results # We'll define this in utils.py

router = APIRouter()
nlu_service = IBMWatsonxNLU()

class TextAnalysisRequest(BaseModel):
    text: str

@router.post("/analyze-text", tags=["Analysis"])
async def analyze_text_endpoint(request: TextAnalysisRequest):
    """
    Analyzes the provided text using IBM Watsonx NLU for keywords, entities, and sentiment.
    """
    if not request.text:
        raise HTTPException(status_code=400, detail="Text cannot be empty.")

    raw_results = nlu_service.analyze_text(request.text)

    if "error" in raw_results:
        raise HTTPException(status_code=500, detail=raw_results["error"])

    processed_results = process_nlu_results(raw_results)
    return {"status": "success", "analysis": processed_results}