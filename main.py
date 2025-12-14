import os
from fastapi import FastAPI
import pickle

app = FastAPI()

# загрузка модели
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.get("/health")
def health():
    return {"status": "ok", "version": os.getenv("MODEL_VERSION", "v1.0.0")}

@app.post("/predict")
def predict(data: dict):
    prediction = model.predict([data["x"]])
    return {"prediction": float(prediction[0])}