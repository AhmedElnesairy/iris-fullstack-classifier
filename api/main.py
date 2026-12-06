from contextlib import asynccontextmanager

import joblib
from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

import models
from database import SessionLocal, init_db

artifact = joblib.load("model.joblib")
model = artifact["model"]
CLASSES = artifact["classes"]


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Iris Classifier API", version="1.0.0", lifespan=lifespan)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class IrisInput(BaseModel):
    sepal_length: float = Field(..., gt=0, le=20, description="cm", examples=[5.1])
    sepal_width: float = Field(..., gt=0, le=20, description="cm", examples=[3.5])
    petal_length: float = Field(..., gt=0, le=20, description="cm", examples=[1.4])
    petal_width: float = Field(..., gt=0, le=20, description="cm", examples=[0.2])


class PredictionOut(BaseModel):
    species: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionOut)
def predict(data: IrisInput, db: Session = Depends(get_db)):
    features = [[data.sepal_length, data.sepal_width,
                 data.petal_length, data.petal_width]]
    species = CLASSES[int(model.predict(features)[0])]

    db.add(models.Inference(**data.model_dump(), predicted_species=species))
    db.commit()
    return {"species": species}


@app.get("/inferences")
def list_inferences(limit: int = 20, db: Session = Depends(get_db)):
    rows = (
        db.query(models.Inference)
        .order_by(models.Inference.id.desc())
        .limit(limit)
        .all()
    )
    return [
        {
            "id": r.id,
            "sepal_length": r.sepal_length,
            "sepal_width": r.sepal_width,
            "petal_length": r.petal_length,
            "petal_width": r.petal_width,
            "predicted_species": r.predicted_species,
            "created_at": r.created_at,
        }
        for r in rows
    ]
