from fastapi import FastAPI
from app.schemas import EmailRequest, PredictionResponse
from app.model import predict_email

app = FastAPI(title="Gmail Importance Classifier")

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictionResponse)
def predict(req: EmailRequest):
    label, confidence = predict_email(req.subject, req.body)
    return {
        "label": label,
        "confidence": round(confidence, 4)
    }
