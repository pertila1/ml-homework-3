import os
import pickle
import numpy as np
import logging
from fastapi import FastAPI

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

app = FastAPI()

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

MODEL_VERSION = os.getenv("MODEL_VERSION", "v1.0.0")

@app.get("/health")
def health():
    logging.info("Health check for version %s", MODEL_VERSION)
    return {"status": "ok", "version": MODEL_VERSION}

@app.post("/predict")
def predict(data: dict):
    logging.info("Predict called on version %s with data=%s", MODEL_VERSION, data)
    x = np.array(data["x"]).reshape(1, -1)
    prediction = model.predict(x)
    return {"prediction": float(prediction[0]), "version": MODEL_VERSION}
