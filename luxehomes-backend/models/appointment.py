from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from database import Base

class Appointment(Base):
    __tablename__ = 'appointments'

    id = Column(Integer, primary_key=True, index=True)
    lead_name = Column(String(100), nullable=False)
    lead_phone = Column(String(30), nullable=False)
    property_title = Column(String(200), nullable=False)
    preferred_date = Column(String(100), nullable=False)
    status = Column(String(30), default='pending')  # pending/confirmed/completed/cancelled
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
