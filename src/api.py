from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Biomy Azure AI Deployment Demo")

class PredictionInput(BaseModel):
    patient_id: str
    slide_id: str
    ai_score: float
    phenotype: str

class ProcessedOutput(BaseModel):
    patient_id: str
    slide_id: str
    risk_category: str
    comment: str

@app.post("/process", response_model=ProcessedOutput)
def process_prediction(input_data: PredictionInput):
    if input_data.ai_score >= 0.7:
        risk_category = "High"
    elif input_data.ai_score >= 0.4:
        risk_category = "Intermediate"
    else:
        risk_category = "Low"

    comment = (
        f"Patient {input_data.patient_id}, slide {input_data.slide_id}: "
        f"{risk_category} risk based on phenotype {input_data.phenotype}."
    )

    return ProcessedOutput(
        patient_id=input_data.patient_id,
        slide_id=input_data.slide_id,
        risk_category=risk_category,
        comment=comment,
    )
