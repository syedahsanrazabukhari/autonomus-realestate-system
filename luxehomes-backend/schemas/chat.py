from pydantic import BaseModel
from typing import Optional, List

class ChatRequest(BaseModel):
    message: str
    session_id: str
    referrer: Optional[str] = None
    viewed_ids: Optional[List[int]] = []

class ChatResponse(BaseModel):
    reply: str
    session_id: str
    lead_captured: bool = False
