from sqlalchemy.orm import Session
from models import User, Vehicle


def seed_data(db: Session):
    if db.query(User).count() > 0:
        return

    users = [
        User(name="Le Mai Chi", phone="0912345678"),
        User(name="Le Mai Tuan", phone="0987654321"),
        User(name="Le Mai Huong", phone="0901111111"),
    ]
    db.add_all(users)

    vehicles = [
        Vehicle(license_plate="VH-001", vehicle_name="Toyota Camry"),
        Vehicle(license_plate="VH-002", vehicle_name="Honda Civic"),
    ]
    db.add_all(vehicles)

    db.commit()
