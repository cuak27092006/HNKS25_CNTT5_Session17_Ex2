from sqlalchemy import Table, Column, Integer, ForeignKey
from database import Base

patient_medication = Table(
    "patient_medication",Base.metadata,
    Column("patient_id", Integer, ForeignKey("patients.id"), primary_key=True),
    Column("medication_id", Integer, ForeignKey("medications.id"), primary_key=True)
)