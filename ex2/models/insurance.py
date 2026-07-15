from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Insurance(Base):
    __tablename__ = "insurances"

    id = Column(Integer, primary_key=True)
    insurance_number = Column(String(100))
    expiry_date = Column(Date)

    patient_id = Column(Integer, ForeignKey("patients.id"), unique=True)
    patient = relationship("Patient", back_populates="insurance")