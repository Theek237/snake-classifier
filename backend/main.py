"""
main.py — FastAPI backend for the Snake Classifier.

Run with:
    uvicorn main:app --reload --port 8000
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import os

from model import classifier

# ── App setup ──────────────────────────────────────────
app = FastAPI(
    title       = "🐍 Snake Classifier API",
    description = "Upload a snake image and get species prediction + venom status",
    version     = "1.0.0",
)

# ── CORS — allows React frontend to call this API ──────
app.add_middleware(
    CORSMiddleware,
    allow_origins     = ["http://localhost:3000", "http://localhost:5173"],
    allow_credentials = True,
    allow_methods     = ["*"],
    allow_headers     = ["*"],
)

# ── Allowed image types ────────────────────────────────
ALLOWED_TYPES = {"image/jpeg", "image/jpg", "image/png", "image/webp"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


# ── Response models ────────────────────────────────────
class Prediction(BaseModel):
    rank:        int
    class_name:  str
    binomial:    str
    confidence:  float
    poisonous:   bool


class PredictionResponse(BaseModel):
    top_prediction:   Prediction
    all_predictions:  List[Prediction]
    warning:          str


# ── Routes ─────────────────────────────────────────────
@app.get("/")
def root():
    return {
        "message": "🐍 Snake Classifier API is running",
        "docs":    "/docs",
        "predict": "/predict"
    }


@app.get("/health")
def health():
    return {"status": "ok", "classes": len(classifier.class_names)}


@app.post("/predict", response_model=PredictionResponse)
async def predict(file: UploadFile = File(...)):
    # Validate file type
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code = 400,
            detail      = f"Invalid file type: {file.content_type}. Use JPEG, PNG or WebP."
        )

    # Read & validate file size
    image_bytes = await file.read()
    if len(image_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code = 413,
            detail      = "File too large. Maximum size is 10MB."
        )

    # Run prediction
    try:
        result = classifier.predict(image_bytes, top_k=3)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

    # Build warning message
    top  = result["top_prediction"]
    if top["poisonous"]:
        warning = f"⚠️ WARNING: {top['binomial']} is venomous. Do not approach."
    else:
        warning = f"✅ {top['binomial']} is non-venomous."

    return {
        "top_prediction":  top,
        "all_predictions": result["all_predictions"],
        "warning":         warning,
    }