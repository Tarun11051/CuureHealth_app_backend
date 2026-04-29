from dotenv import load_dotenv
load_dotenv()
from app.db.database import Base, engine

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import inspect, text

from app.controllers.availability_controller import router as doctors_router
from app.controllers.bookings_controller import router as bookings_router


def _ensure_required_columns():
    """Backfill new columns for existing DBs."""
    dialect = engine.dialect.name
    with engine.begin() as conn:
        inspector = inspect(conn)
        tables = set(inspector.get_table_names())
        if "doctors" not in tables:
            return
        columns = {col["name"] for col in inspector.get_columns("doctors")}
        if "email" not in columns:
            conn.execute(
                text("ALTER TABLE doctors ADD COLUMN email VARCHAR NOT NULL DEFAULT ''")
            )
        if "available_from" not in columns:
            if dialect == "postgresql":
                conn.execute(
                    text(
                        "ALTER TABLE doctors "
                        "ADD COLUMN available_from TIME WITHOUT TIME ZONE NOT NULL DEFAULT '09:00:00'"
                    )
                )
            else:
                conn.execute(
                    text(
                        "ALTER TABLE doctors ADD COLUMN available_from TIME NOT NULL DEFAULT '09:00:00'"
                    )
                )
        if "available_to" not in columns:
            if dialect == "postgresql":
                conn.execute(
                    text(
                        "ALTER TABLE doctors "
                        "ADD COLUMN available_to TIME WITHOUT TIME ZONE NOT NULL DEFAULT '18:00:00'"
                    )
                )
            else:
                conn.execute(
                    text("ALTER TABLE doctors ADD COLUMN available_to TIME NOT NULL DEFAULT '18:00:00'")
                )

        if "appointment_requests" in tables:
            appt_columns = {col["name"] for col in inspector.get_columns("appointment_requests")}
            if "patient_email" not in appt_columns:
                conn.execute(
                    text(
                        "ALTER TABLE appointment_requests "
                        "ADD COLUMN patient_email VARCHAR NOT NULL DEFAULT ''"
                    )
                )


# Create tables on startup (for quick dev; switch to Alembic later)
Base.metadata.create_all(bind=engine)
_ensure_required_columns()

app = FastAPI(title="Medical App API", version="1.0.0")

# Allow your RN app (web + emulators) to hit the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(doctors_router)
app.include_router(bookings_router)

@app.get("/")
def root():
    return {"ok": True, "service": "medical-app"}