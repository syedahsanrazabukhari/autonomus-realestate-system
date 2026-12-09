from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from typing import List, Optional
from database import get_db
from models.property import Property
from schemas.property import PropertyOut, PropertyCreate

from services.redis_cache import cache
import json

router = APIRouter(tags=['properties'])

@router.get('/properties', response_model=List[PropertyOut])
async def get_properties(
    city: Optional[str] = None,
    city_area: Optional[str] = None,
    property_type: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    bedrooms: Optional[int] = None,
    purpose: Optional[str] = None,
    is_featured: Optional[bool] = None,
    limit: int = Query(default=100, le=500),
    offset: int = Query(default=0, ge=0),
    db: AsyncSession = Depends(get_db)
):
    """Get all properties with optional filters (with Redis caching)"""
    
    # Try to get from cache if no filters (simplification)
    cache_key = f"properties_all_{limit}_{offset}"
    if not any([city, city_area, property_type, min_price, max_price, bedrooms, purpose, is_featured]):
        cached_data = await cache.get(cache_key)
        if cached_data:
            return cached_data

    query = select(Property).where(Property.status == 'available')

    if city:
        query = query.where(Property.city.ilike(f'%{city}%'))
    if city_area:
        query = query.where(Property.city_area.ilike(f'%{city_area}%'))
    if property_type:
        query = query.where(Property.property_type == property_type)
    if min_price is not None:
        query = query.where(Property.price_crore >= min_price)
    if max_price is not None:
        query = query.where(Property.price_crore <= max_price)
    if bedrooms is not None:
        query = query.where(Property.bedrooms == bedrooms)
    if purpose:
        query = query.where(Property.purpose == purpose)
    if is_featured is not None:
        query = query.where(Property.is_featured == is_featured)

    query = query.order_by(Property.is_featured.desc(), Property.created_at.desc())
    query = query.limit(limit).offset(offset)

    result = await db.execute(query)
    properties = result.scalars().all()
    
    # Store in cache if no filters
    if not any([city, city_area, property_type, min_price, max_price, bedrooms, purpose, is_featured]):
        # Convert to list of dicts for JSON serialization
        props_dict = [PropertyOut.model_validate(p).model_dump() for p in properties]
        await cache.set(cache_key, props_dict, expire=300) # Cache for 5 mins
        
    return properties

@router.get('/properties/{property_id}', response_model=PropertyOut)
async def get_property(
    property_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a single property by ID (with caching)"""
    cache_key = f"property_{property_id}"
    cached_data = await cache.get(cache_key)
    if cached_data:
        return cached_data

    result = await db.execute(
        select(Property).where(Property.id == property_id)
    )
    property = result.scalar_one_or_none()

    if not property:
        raise HTTPException(status_code=404, detail='Property not found')

    # Store in cache
    prop_dict = PropertyOut.model_validate(property).model_dump()
    await cache.set(cache_key, prop_dict, expire=600) # Cache for 10 mins

    return property
