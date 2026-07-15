from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    specialty = Column(String(255))

    patients = relationship("Patient", back_populates="doctor")