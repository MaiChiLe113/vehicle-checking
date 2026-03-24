from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import UsersResponse, UserOut

router = APIRouter()


@router.get("/api/users", response_model=UsersResponse)
def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return {"users": [{"name": u.name} for u in users]}
