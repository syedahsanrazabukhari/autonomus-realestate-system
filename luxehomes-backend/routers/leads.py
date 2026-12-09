from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from database import get_db
from models.lead import Lead
from schemas.lead import LeadOut, LeadCreate
from services.lead_scorer import calculate_score
from services.notifications import notify_agent_whatsapp, notify_admin_email
import asyncio

router = APIRouter(tags=['leads'])

@router.get('/leads', response_model=List[LeadOut])
async def get_leads(
    status: str | None = None,
    db: AsyncSession = Depends(get_db)
):
    """Get all leads with optional status filter"""
    query = select(Lead).order_by(Lead.created_at.desc())

    if status:
        query = query.where(Lead.status == status)

    result = await db.execute(query)
    leads = result.scalars().all()
    return leads

@router.post('/leads', response_model=LeadOut)
async def create_lead(
    lead_data: LeadCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new lead and calculate score"""
    # Calculate lead score
    score = calculate_score(
        budget=lead_data.budget or '',
        timeline=lead_data.timeline or '',
        viewed_ids=[]
    )

    # Create lead
    lead = Lead(
        name=lead_data.name,
        email=lead_data.email,
        phone=lead_data.phone,
        budget=lead_data.budget,
        location=lead_data.location,
        property_type=lead_data.property_type,
        timeline=lead_data.timeline,
        source=lead_data.source,
        notes=lead_data.notes,
        session_id=lead_data.session_id,
        score=score
    )

    db.add(lead)
    await db.commit()
    await db.refresh(lead)

    # Send notifications asynchronously (fire and forget)
    if lead.name and lead.phone:
        asyncio.create_task(notify_agent_whatsapp(
            name=lead.name,
            phone=lead.phone,
            budget=lead.budget or 'Not specified',
            location=lead.location or 'Not specified',
            score=score
        ))
        asyncio.create_task(notify_admin_email(lead))

    return lead

@router.get('/leads/{lead_id}', response_model=LeadOut)
async def get_lead(
    lead_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a single lead by ID"""
    result = await db.execute(
        select(Lead).where(Lead.id == lead_id)
    )
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(status_code=404, detail='Lead not found')

    return lead
