from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from database import Base

class Lead(Base):
    __tablename__ = 'leads'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=True)
    email = Column(String(200), nullable=True)
    phone = Column(String(30), nullable=True)
    budget = Column(String(50), nullable=True)  # '1.5-2 crore'
    location = Column(String(100), nullable=True)  # 'DHA Phase 6'
    property_type = Column(String(50), nullable=True)  # 'apartment'
    timeline = Column(String(50), nullable=True)  # 'immediate'
    source = Column(String(30), default='chatbot')  # 'voice'|'chatbot'
    status = Column(String(30), default='new')  # new/contacted/closed
    score = Column(Integer, default=0)  # 0-100
    notes = Column(Text, nullable=True)
    session_id = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
