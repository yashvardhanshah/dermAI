from pydantic import BaseModel
from typing import List, Optional


class PredictionResult(BaseModel):
    label: str
    friendly_name: str
    confidence: float  # 0.0 – 1.0


class PredictResponse(BaseModel):
    top3: List[PredictionResult]
    disclaimer: str = (
        "⚠️ This tool is for educational purposes only and does NOT replace "
        "professional medical advice. Always consult a qualified dermatologist "
        "for diagnosis and treatment."
    )


class DiseaseListItem(BaseModel):
    key: str
    friendly_name: str
    category: str
    severity: str
    emoji: str


class DiseaseDetail(BaseModel):
    key: str
    friendly_name: str
    emoji: str
    severity: str
    contagious: bool
    category: str
    description: str
    symptoms: List[str]
    causes: List[str]
    treatments: List[str]
    when_to_see_doctor: str
    prevention: List[str]


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    version: str = "1.0.0"