from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class UserOut(BaseModel):
    name: str

    class Config:
        from_attributes = True


class UsersResponse(BaseModel):
    users: list[UserOut]


class ValidateTokenRequest(BaseModel):
    vehicle_id: str


class ValidateTokenResponse(BaseModel):
    token: str
    vehicle_id: str
    vehicle_name: str
    expires_at: datetime


class CheckInRequest(BaseModel):
    token: str
    name: str
    phone: str


class CheckInDetail(BaseModel):
    id: int
    vehicle: str
    license_plate: str
    user: str
    check_in_time: datetime


class CheckInResponse(BaseModel):
    success: bool
    message: str
    check_in: CheckInDetail
    ip_warning: bool
