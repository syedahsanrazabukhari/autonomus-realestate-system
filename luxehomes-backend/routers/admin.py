from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from typing import List
from datetime import datetime, timedelta
from database import get_db
from models.lead import Lead
from models.property import Property
from models.admin_user import AdminUser
from schemas.lead import LeadOut, LeadUpdate
from schemas.property import PropertyOut, PropertyCreate
from routers.auth import get_current_user

router = APIRouter(prefix='/admin', tags=['admin'])

@router.get('/leads', response_model=List[LeadOut])
async def get_all_leads(
    status: str | None = None,
    min_score: int | None = None,
    current_user: AdminUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get all leads with filters (admin only)"""
    query = select(Lead).order_by(Lead.score.desc(), Lead.created_at.desc())

    if status:
        query = query.where(Lead.status == status)
    if min_score is not None:
        query = query.where(Lead.score >= min_score)

    result = await db.execute(query)
    leads = result.scalars().all()
    return leads

@router.get('/leads/{lead_id}', response_model=LeadOut)
async def get_lead_detail(
    lead_id: int,
    current_user: AdminUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get single lead with full details (admin only)"""
    result = await db.execute(
        select(Lead).where(Lead.id == lead_id)
    )
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(status_code=404, detail='Lead not found')

    return lead

@router.patch('/leads/{lead_id}', response_model=LeadOut)
async def update_lead(
    lead_id: int,
    lead_update: LeadUpdate,
    current_user: AdminUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Update lead status or notes (admin only)"""
    result = await db.execute(
        select(Lead).where(Lead.id == lead_id)
    )
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(status_code=404, detail='Lead not found')

    if lead_update.status is not None:
        lead.status = lead_update.status
    if lead_update.notes is not None:
        lead.notes = lead_update.notes
    if lead_update.score is not None:
        lead.score = lead_update.score

    lead.updated_at = datetime.utcnow()
    await db.commit()
    await db.refresh(lead)

    return lead

@router.get('/analytics')
async def get_analytics(
    current_user: AdminUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get dashboard analytics (admin only)"""
    # Total leads
    total_leads_result = await db.execute(select(func.count(Lead.id)))
    total_leads = total_leads_result.scalar()

    # Leads by status
    new_leads_result = await db.execute(
        select(func.count(Lead.id)).where(Lead.status == 'new')
    )
    new_leads = new_leads_result.scalar()

    contacted_leads_result = await db.execute(
        select(func.count(Lead.id)).where(Lead.status == 'contacted')
    )
    contacted_leads = contacted_leads_result.scalar()

    closed_leads_result = await db.execute(
        select(func.count(Lead.id)).where(Lead.status == 'closed')
    )
    closed_leads = closed_leads_result.scalar()

    # Hot leads (score >= 75)
    hot_leads_result = await db.execute(
        select(func.count(Lead.id)).where(Lead.score >= 75)
    )
    hot_leads = hot_leads_result.scalar()

    # Leads today
    today = datetime.utcnow().date()
    today_leads_result = await db.execute(
        select(func.count(Lead.id)).where(
            func.date(Lead.created_at) == today
        )
    )
    today_leads = today_leads_result.scalar()

    # Average score
    avg_score_result = await db.execute(select(func.avg(Lead.score)))
    avg_score = avg_score_result.scalar() or 0

    # Total properties
    total_properties_result = await db.execute(
        select(func.count(Property.id)).where(Property.status == 'available')
    )
    total_properties = total_properties_result.scalar()

    return {
        'total_leads': total_leads,
        'new_leads': new_leads,
        'contacted_leads': contacted_leads,
        'closed_leads': closed_leads,
        'hot_leads': hot_leads,
        'today_leads': today_leads,
        'avg_score': round(avg_score, 1),
        'total_properties': total_properties
    }

@router.post('/properties', response_model=PropertyOut)
async def create_property(
    property_data: PropertyCreate,
    current_user: AdminUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create new property listing (admin only)"""
    property = Property(**property_data.model_dump())
    db.add(property)
    await db.commit()
    await db.refresh(property)
    return property

@router.patch('/properties/{property_id}', response_model=PropertyOut)
async def update_property(
    property_id: int,
    property_data: PropertyCreate,
    current_user: AdminUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Update property listing (admin only)"""
    result = await db.execute(
        select(Property).where(Property.id == property_id)
    )
    property = result.scalar_one_or_none()

    if not property:
        raise HTTPException(status_code=404, detail='Property not found')

    for key, value in property_data.model_dump().items():
        setattr(property, key, value)

    await db.commit()
    await db.refresh(property)
    return property
