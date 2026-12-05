import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

from generate_data import generate_students
from model import FEATURES, predict, train_model

app = FastAPI(title="Student Cloud Analytics API", version="1.0.0")
model = train_model(generate_students()).pipeline


class StudentInput(BaseModel):
    attendance: float = Field(ge=0, le=100)
    practice_score: float = Field(ge=0, le=100)
    activity: float = Field(ge=0, le=100)
    missed_tasks: int = Field(ge=0, le=50)


class ReportInput(BaseModel):
    students: list[StudentInput] = Field(min_length=1)


class ReportPrediction(BaseModel):
    row_number: int
    risk_level: str
    confidence: float


class ReportOutput(BaseModel):
    total_students: int
    risk_distribution: dict[str, int]
    predictions: list[ReportPrediction]


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "student-cloud-analytics"}


@app.post("/predict")
def prediction(student: StudentInput) -> dict:
    frame = pd.DataFrame([student.model_dump()], columns=FEATURES)
    row = predict(model, frame).iloc[0]
    return {"risk_level": row["predicted_risk"], "confidence": float(row["confidence"])}


@app.post("/report", response_model=ReportOutput)
def report(batch: ReportInput) -> ReportOutput:
    frame = pd.DataFrame([student.model_dump() for student in batch.students], columns=FEATURES)
    predicted = predict(model, frame)
    counts = predicted["predicted_risk"].value_counts()

    predictions = [
        ReportPrediction(row_number=number, risk_level=risk, confidence=float(confidence))
        for number, (risk, confidence) in enumerate(
            predicted[["predicted_risk", "confidence"]].itertuples(index=False, name=None), start=1
        )
    ]
    return ReportOutput(
        total_students=len(predictions),
        risk_distribution={str(level): int(counts.get(level, 0)) for level in model.classes_},
        predictions=predictions,
    )

