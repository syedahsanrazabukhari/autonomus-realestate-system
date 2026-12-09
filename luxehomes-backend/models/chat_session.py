from sqlalchemy import Column, String, JSON, DateTime
from sqlalchemy.sql import func
from database import Base

class ChatSession(Base):
    """Stores conversation state for agent continuity"""
    __tablename__ = 'chat_sessions'

    session_id = Column(String(255), primary_key=True)

    # UserContext fields stored as JSON for flexibility
    context_data = Column(JSON, nullable=False, default=dict)

    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    def to_dict(self):
        return {
            'session_id': self.session_id,
            'context_data': self.context_data,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }
