from datetime import date, datetime, time
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, Field




class DoctorOut(BaseModel):
    id: str
    name: str
    specialization: str
    experience_years: float
    rating: float
    recommendation: int
    clinic: str
    initials: str
    email: str
    available_from: time
    available_to: time
    fee: Optional[float] = None

    model_config = ConfigDict(from_attributes=True)


class DoctorsResponse(BaseModel):
    doctors: List[DoctorOut]




