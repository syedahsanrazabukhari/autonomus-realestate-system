from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class LeadBase(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    budget: Optional[str] = None
    location: Optional[str] = None
    property_type: Optional[str] = None
    timeline: Optional[str] = None
    source: str = 'chatbot'
    notes: Optional[str] = None

class LeadCreate(LeadBase):
    session_id: Optional[str] = None

class LeadUpdate(BaseModel):
    status: Optional[str] = None
    notes: Optional[str] = None
    score: Optional[int] = None

class LeadOut(LeadBase):
    id: int
    status: str
    score: int
    session_id: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
