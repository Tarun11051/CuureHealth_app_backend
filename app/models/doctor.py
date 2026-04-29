from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Float, Date, DateTime, ForeignKey, UniqueConstraint, Time
)
from sqlalchemy.orm import relationship

from app.db.database import Base


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    specialization = Column(String, nullable=False)
    experience_years = Column(Float, default=0)
    rating = Column(Float, default=0)
    recommendation = Column(Integer, default=0)  # 0-100 (%)
    clinic = Column(String, default="")
    initials = Column(String, default="")
    email = Column(String, nullable=False, default="")
    available_from = Column(Time, nullable=False)
    available_to = Column(Time, nullable=False)
    fee = Column(Float, default=0) 

    requests = relationship(
        "AppointmentRequest", back_populates="doctor", cascade="all, delete-orphan"
    )


