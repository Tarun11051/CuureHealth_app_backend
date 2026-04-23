"""Run this once to seed a few doctors: python -m app.seed"""
from datetime import time
from app.db.database import SessionLocal, Base, engine
from app.models.models import Doctor


def _initials_from_name(name: str) -> str:
    parts = [p for p in name.replace("Dr.", "").strip().split() if p]
    if not parts:
        return "DR"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return f"{parts[0][0]}{parts[-1][0]}".upper()


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # Mirrors Firstapp/src/data/doctors.ts (ids + primary doctor details)
        doctors = [
            Doctor(
                id="doc-1",
                name="Dr. Sheryas",
                specialization="General Physician",
                experience_years=4.5,
                rating=4.8,
                recommendation=96,
                clinic="cuure.health",
                initials="DS",
                email="benakackp469@gmail.com",
                available_from=time(9, 0),
                available_to=time(19, 0),
            ),
            Doctor(
                id="doc-2",
                name="Dr.Rohit",
                specialization="Dermatologist",
                experience_years=2.5,
                rating=4.6,
                recommendation=92,
                clinic="Care Clinic",
                initials=_initials_from_name("Dr.Rohit"),
                email="dr.rohit@careclinic.com",
                available_from=time(10, 0),
                available_to=time(17, 0),
            ),
            Doctor(
                id="doc-3",
                name="Dr.Bharath",
                specialization="Dermatologist",
                experience_years=10.0,
                rating=4.6,
                recommendation=94,
                clinic="Care Clinic",
                initials=_initials_from_name("Dr.Bharath"),
                email="dr.bharath@careclinic.com",
                available_from=time(7, 0),
                available_to=time(13, 0),
            ),
            Doctor(
                id="doc-4",
                name="Dr.Chandrashekar",
                specialization="Cardiologist",
                experience_years=8.5,
                rating=4.6,
                recommendation=95,
                clinic="HeartWell",
                initials=_initials_from_name("Dr.Chandrashekar"),
                email="dr.chandrashekar@heartwell.com",
                available_from=time(12, 0),
                available_to=time(20, 0),
            ),
            Doctor(
                id="doc-5",
                name="Dr.Soujanya",
                specialization="General Physician",
                experience_years=10.5,
                rating=4.6,
                recommendation=93,
                clinic="Care Clinic",
                initials=_initials_from_name("Dr.Soujanya"),
                email="dr.soujanya@careclinic.com",
                available_from=time(9, 0),
                available_to=time(15, 0),
            ),
            Doctor(
                id="doc-6",
                name="Dr.Neah Naidu",
                specialization="General Physician",
                experience_years=12.5,
                rating=4.6,
                recommendation=94,
                clinic="Care Clinic",
                initials=_initials_from_name("Dr.Neah Naidu"),
                email="dr.neah.naidu@careclinic.com",
                available_from=time(11, 0),
                available_to=time(19, 0),
            ),
            Doctor(
                id="doc-7",
                name="Dr.Hemanth",
                specialization="General Physician",
                experience_years=8.5,
                rating=4.6,
                recommendation=93,
                clinic="Care Clinic",
                initials=_initials_from_name("Dr.Hemanth"),
                email="dr.hemanth@careclinic.com",
                available_from=time(6, 0),
                available_to=time(12, 0),
            ),
            Doctor(
                id="doc-8",
                name="Dr.Anudeep",
                specialization="General Physician",
                experience_years=6.5,
                rating=4.6,
                recommendation=92,
                clinic="Care Clinic",
                initials=_initials_from_name("Dr.Anudeep"),
                email="dr.anudeep@careclinic.com",
                available_from=time(14, 0),
                available_to=time(22, 0),
            ),
        ]
        incoming_by_id = {d.id: d for d in doctors}
        existing = db.query(Doctor).all()
        existing_ids = {d.id for d in existing}

        # Update existing rows so rerunning seed stays in sync with frontend data.
        for row in existing:
            incoming = incoming_by_id.get(row.id)
            if not incoming:
                continue
            row.name = incoming.name
            row.specialization = incoming.specialization
            row.experience_years = incoming.experience_years
            row.rating = incoming.rating
            row.recommendation = incoming.recommendation
            row.clinic = incoming.clinic
            row.initials = incoming.initials
            row.email = incoming.email
            row.available_from = incoming.available_from
            row.available_to = incoming.available_to

        # Insert any missing doctors.
        new_rows = [doc for doc in doctors if doc.id not in existing_ids]
        if new_rows:
            db.add_all(new_rows)

        db.commit()
        print("Seed synced:", len(doctors), "frontend doctors.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()