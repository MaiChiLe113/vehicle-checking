import uuid
import random
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from database import get_db
from models import Vehicle, Session as SessionModel
from schemas import ValidateTokenRequest, ValidateTokenResponse

router = APIRouter()


@router.post("/api/validate-token", response_model=ValidateTokenResponse)
def validate_token(body: ValidateTokenRequest, request: Request, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.license_plate == body.vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    token = str(uuid.uuid4())
    now = datetime.utcnow()
    expires_at = now + timedelta(minutes=random.randint(5, 10))

    client_ip = request.client.host if request.client else None

    session = SessionModel(
        token=token,
        vehicle_id=vehicle.id,
        ip_address=client_ip,
        created_at=now,
        expires_at=expires_at,
    )
    db.add(session)
    db.commit()

    return ValidateTokenResponse(
        token=token,
        vehicle_id=vehicle.license_plate,
        vehicle_name=vehicle.vehicle_name,
        expires_at=expires_at,
    )
