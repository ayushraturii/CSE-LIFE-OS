from datetime import datetime, timezone
from fastapi import APIRouter, Depends

from database.mongo import get_db
from models.schemas import BurnoutPredictRequest
from services.dependencies import get_current_user
from services.burnout_service.predictor import predict_burnout

router = APIRouter()


@router.post("/predict")
def predict(payload: BurnoutPredictRequest, user: dict = Depends(get_current_user)):
    result = predict_burnout(payload.model_dump())
    db = get_db()
    db.burnout_scores.insert_one(
        {
            "user_id": user["id"],
            "date": datetime.now(timezone.utc),
            "score": result["burnout"],
            "confidence": result["confidence"],
            "features": payload.model_dump(),
        }
    )
    return result
