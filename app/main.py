# app/main.py
import os

from typing import List, Optional, Dict, Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# model name (use the exact HF repo)
MODEL_NAME = os.getenv("MODEL_NAME", "albarpambagio/distilbert-finetuned-phishing")

app = FastAPI(title="Phishing Scanner (local model)", version="0.1")


class ScanRequest(BaseModel):
    text: str
    candidate_labels: Optional[List[str]] = None  # not required for this model


class ScanResult(BaseModel):
    label: str
    score: float
    raw: Dict[str, Any]


# Use transformers pipeline for text-classification
from transformers import pipeline, logging as hf_logging
hf_logging.set_verbosity_error()  # reduce noisy logs

print(f"Loading model: {MODEL_NAME} (this may take a minute on first run)")
classifier = pipeline("text-classification", model=MODEL_NAME, truncation=True)

@app.post("/scan", response_model=ScanResult)
def scan(req: ScanRequest):
    text = req.text
    if not text or not text.strip():
        raise HTTPException(status_code=400, detail="text is required")

    try:
        # pipeline returns a list like [{'label':'PHISHING','score':0.99}]
        out = classifier(text)
        if isinstance(out, list) and out:
            best = out[0]
            label = best.get("label")
            score = float(best.get("score", 0.0))
            return {"label": label, "score": score, "raw": best}
        else:
            raise RuntimeError("Unexpected model output format")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
def root():
    return {"status": "phishing-scanner ready", "model": MODEL_NAME}
