from contextlib import asynccontextmanager
from pathlib import Path
import logging
import json

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


# ---------------------------------------
# Logging
# ---------------------------------------

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("mp219_api")


# ---------------------------------------
# Model Configuration
# ---------------------------------------

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "model.joblib"

model = None


# ---------------------------------------
# Load Model at Startup
# ---------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):
    global model

    if not MODEL_PATH.exists():
        raise RuntimeError(f"Model file not found: {MODEL_PATH}")

    model = joblib.load(MODEL_PATH)
    logger.info("Model loaded successfully.")

    yield

    model = None


# ---------------------------------------
# FastAPI Application
# ---------------------------------------

app = FastAPI(
    title="MP219 Canteen Prediction API",
    description="API for predicting canteen lunch plates sold.",
    version="1.0.0",
    lifespan=lifespan,
)


# ---------------------------------------
# Input Schema
# ---------------------------------------

class PredictionInput(BaseModel):
    students_on_campus: int = Field(ge=0)
    menu_price_rs: float = Field(gt=0, le=200)
    temp_c: float | None = None
    exam_days_left: int
    special_dishes: str
    queue_minutes_yesterday: float = Field(ge=0)
    day_type: str
    block: str


# ---------------------------------------
# Home Endpoint
# ---------------------------------------

@app.get("/")
def home():
    return {
        "message": "MP219 Canteen Prediction API",
        "docs": "/docs",
        "health": "/health",
    }


# ---------------------------------------
# Health Endpoint
# ---------------------------------------

@app.get("/health")
def health():
    return {
        "status": "ok" if model is not None else "unavailable",
        "model_loaded": model is not None,
    }


# ---------------------------------------
# Prediction Endpoint
# ---------------------------------------

@app.post("/predict")
def predict(data: PredictionInput):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded."
        )

    input_data = pd.DataFrame([{
        "students_on_campus": data.students_on_campus,
        "menu_price_rs": data.menu_price_rs,
        "temp_c": data.temp_c,
        "exam_days_left": data.exam_days_left,
        "special_dishes": data.special_dishes,
        "queue_minutes_yesterday": data.queue_minutes_yesterday,
        "day_type": data.day_type,
        "block": data.block,
    }])

    prediction = model.predict(input_data)[0]

    prediction = max(0, round(float(prediction)))

    logger.info(json.dumps({
        "event": "prediction",
        "prediction": prediction,
    }))

    return {
        "predicted_plates_sold": prediction
    }
