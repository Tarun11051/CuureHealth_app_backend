from datetime import date as date_cls, datetime, timedelta
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from ..db.database import get_db
from ..models.doctor import Doctor
from ..models.AppointmentRequest import AppointmentRequest
from ..schemas.doctor import DoctorOut, DoctorsResponse
from ..schemas.Appointment import AvailableSlotsResponse

router = APIRouter(prefix="/api", tags=["doctors"])


@router.get("/doctors", response_model=DoctorsResponse)
def list_doctors(
    date: Optional[str] = Query(None, description="YYYY-MM-DD (currently not filtering, reserved)"),
    mode: Optional[str] = Query(None, description="Video | In-Clinic | At-Home"),
    db: Session = Depends(get_db),
):
    """
    The RN app calls /api/doctors?date=...&mode=...
    For now we return all doctors; date/mode filtering can be added later
    (e.g., link doctors to modes/clinics).
    """
    rows = db.query(Doctor).order_by(Doctor.name.asc()).all()
    return {"doctors": [DoctorOut.model_validate(d) for d in rows]}


@router.get("/doctors/{doctor_id}/available-slots", response_model=AvailableSlotsResponse)
def get_available_slots(
    doctor_id: str,
    date: date_cls = Query(..., description="YYYY-MM-DD"),
    db: Session = Depends(get_db),
):
    doctor = db.get(Doctor, doctor_id)
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    booked_slots = {
        row.slot
        for row in (
            db.query(AppointmentRequest)
            .filter(
                AppointmentRequest.doctor_id == doctor_id,
                AppointmentRequest.date == date,
                AppointmentRequest.status != "cancelled",
            )
            .all()
        )
    }

    start_dt = datetime.combine(date, doctor.available_from)
    end_dt = datetime.combine(date, doctor.available_to)
    slots = []
    current = start_dt
    while current < end_dt:
        slot_label = current.strftime("%I:%M %p")
        if slot_label not in booked_slots:
            slots.append(slot_label)
        current += timedelta(hours=1)

    return {"doctor_id": doctor_id, "date": date, "slots": slots}