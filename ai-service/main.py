from fastapi import FastAPI
from pydantic import BaseModel, Field

from classifier import classify  # Model burada bir kez yüklenir

app = FastAPI(title="AI Service")


class ClassifyRequest(BaseModel):
    text: str = Field(min_length=3, max_length=1000)


class ClassifyResponse(BaseModel):
    category: str
    scores: dict[str, float]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/classify", response_model=ClassifyResponse)
def classify_ticket(request: ClassifyRequest):
    return classify(request.text)