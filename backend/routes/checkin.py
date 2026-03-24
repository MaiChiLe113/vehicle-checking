from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from database import get_db
from models import Session as SessionModel, User, CheckIn, Vehicle
from schemas import CheckInRequest, CheckInResponse, CheckInDetail

router = APIRouter()


@router.post("/api/checkin/submit", response_model=CheckInResponse)
def submit_checkin(body: CheckInRequest, request: Request, db: Session = Depends(get_db)):
    # 1. Token validation
    session = db.query(SessionModel).filter(SessionModel.token == body.token).first()
    if not session:
        raise HTTPException(status_code=401, detail="Invalid token")
    if session.expires_at < datetime.utcnow():
        raise HTTPException(status_code=401, detail="Token expired")

    # 2. User verification
    user = db.query(User).filter(User.name == body.name, User.phone == body.phone).first()
    if not user:
        raise HTTPException(status_code=400, detail="Name and phone number do not match any registered user")

    # 3. IP mismatch detection
    client_ip = request.client.host if request.client else None
    ip_warning = False
    five_minutes_ago = datetime.utcnow() - timedelta(minutes=5)
    recent_checkin = (
        db.query(CheckIn)
        .filter(
            CheckIn.user_id == user.id,
            CheckIn.check_in_time >= five_minutes_ago,
            CheckIn.ip_address != client_ip,
        )
        .first()
    )
    if recent_checkin:
        ip_warning = True

    # 4. Create CheckIn record
    vehicle = db.query(Vehicle).filter(Vehicle.id == session.vehicle_id).first()
    checkin = CheckIn(
        vehicle_id=session.vehicle_id,
        user_id=user.id,
        phone_entered=body.phone,
        check_in_time=datetime.utcnow(),
        ip_address=client_ip,
    )
    db.add(checkin)

    # 5. Update session with user_id
    session.user_id = user.id
    db.commit()
    db.refresh(checkin)

    return CheckInResponse(
        success=True,
        message="Check-in successful",
        check_in=CheckInDetail(
            id=checkin.id,
            vehicle=vehicle.vehicle_name,
            license_plate=vehicle.license_plate,
            user=user.name,
            check_in_time=checkin.check_in_time,
        ),
        ip_warning=ip_warning,
    )
