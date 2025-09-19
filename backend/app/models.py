from sqlalchemy import Column, Integer, String, Enum, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    token = Column(String, index=True)
    status = Column(String, default="pending")  # pending/in/dilated/referred
    opd_assigned = Column(String)
