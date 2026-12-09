from sqlalchemy import Column, Integer, String, DateTime, Text, Float, JSON, Boolean
from datetime import datetime
from database import Base

class Property(Base):
    __tablename__ = 'properties'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    price_crore = Column(Float, nullable=False)  # in PKR crore
    price_display = Column(String(50), nullable=False)  # '1.5 Crore'
    bedrooms = Column(Integer, nullable=True)
    bathrooms = Column(Integer, nullable=True)
    area_sqft = Column(Integer, nullable=True)
    area_marla = Column(Float, nullable=True)
    city_area = Column(String(100), nullable=False)  # 'DHA Phase 6'
    city = Column(String(50), default='Karachi')
    property_type = Column(String(50), nullable=False)  # apartment/villa/plot
    purpose = Column(String(20), default='sale')  # sale/rent
    status = Column(String(20), default='available')  # available/sold
    is_featured = Column(Boolean, default=False)
    is_verified = Column(Boolean, default=False)
    images = Column(JSON, default=list)  # list of image URLs
    amenities = Column(JSON, default=list)  # ['pool','gym',...]
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
