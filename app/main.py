import logging
import time
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from app.models.schemas import PredictionInput, PredictionOutput
from app.logging_config import setup_logging

logger = setup_logging()

# This variable will hold our trained ML model
model = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global model

    # Find the model file
    model_path = Path(__file__).resolve().parent.parent / "ml" / "saved_model" / "model.joblib"

    # Load the trained model ONCE when FastAPI starts
    model = joblib.load(model_path)

    print("✅ ML model loaded successfully!")
    logger.info("ML model loaded successfully from %s", model_path)

    yield

    print("🛑 FastAPI shutting down")
    logger.info("FastAPI shutting down")


class InvalidFeatureShapeError(Exception):
    pass


app = FastAPI(lifespan=lifespan)


@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id

    start_time = time.perf_counter()

    try:
        response = await call_next(request)

        duration = time.perf_counter() - start_time

        logger.info(
            "request_id=%s | method=%s | path=%s | status_code=%s | duration=%.4fs",
            request_id,
            request.method,
            request.url.path,
            response.status_code,
            duration,
        )

        return response

    except Exception:
        duration = time.perf_counter() - start_time

        logger.exception(
            "request_id=%s | method=%s | path=%s | duration=%.4fs",
            request_id,
            request.method,
            request.url.path,
            duration,
        )

        raise


@app.get("/")
def root():
    return {
        "message": "ML API is running"
    }


@app.post("/predict", response_model=PredictionOutput)
async def predict(data: PredictionInput, request: Request):
    request_id = request.state.request_id

    try:
        features = np.array([[
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]])

        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]

        confidence = float(np.max(probabilities))

        logger.info(
            "prediction_success | request_id=%s | prediction=%s | confidence=%.4f",
            request_id,
            prediction,
            confidence,
        )

        return PredictionOutput(
            prediction=prediction,
            confidence=confidence,
            request_id=request_id,
        )

    except Exception as exc:
        logger.error(
            "prediction_failed | request_id=%s | error=%s",
            request_id,
            str(exc),
            exc_info=True,
        )

        raise