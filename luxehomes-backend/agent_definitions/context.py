from pydantic import BaseModel
from typing import Optional, List

class UserContext(BaseModel):
    """Tracks user conversation state across agent interactions"""
    session_id: str
    page_referrer: str = '/'
    viewed_property_ids: List[int] = []

    # Collected by Aria during conversation
    collected_name: Optional[str] = None
    collected_phone: Optional[str] = None
    collected_email: Optional[str] = None
    budget: Optional[str] = None
    location: Optional[str] = None
    property_type: Optional[str] = None
    timeline: Optional[str] = None

    # Sentiment tracking
    detected_mood: str = 'neutral'  # excited/hesitant/ready_to_buy
