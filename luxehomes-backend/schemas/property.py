from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class PropertyBase(BaseModel):
    title: str
    description: Optional[str] = None
    price_crore: float
    price_display: str
    bedrooms: Optional[int] = None
    bathrooms: Optional[int] = None
    area_sqft: Optional[int] = None
    area_marla: Optional[float] = None
    city_area: str
    city: str = 'Karachi'
    property_type: str
    purpose: str = 'sale'
    is_featured: bool = False
    is_verified: bool = False
    images: List[str] = []
    amenities: List[str] = []
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class PropertyCreate(PropertyBase):
    pass

class PropertyOut(PropertyBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class PropertyFilter(BaseModel):
    city: Optional[str] = None
    city_area: Optional[str] = None
    property_type: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    bedrooms: Optional[int] = None
    purpose: Optional[str] = None
    is_featured: Optional[bool] = None
