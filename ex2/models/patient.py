from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from models.association import patient_medication

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True)
    patient_code = Column(String(100), unique=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"))



    doctor = relationship("Doctor", back_populates="patients")
    insurance = relationship("Insurance",back_populates="patient",uselist=False)
    medications = relationship("Medication",secondary=patient_medication,back_populates="patients")