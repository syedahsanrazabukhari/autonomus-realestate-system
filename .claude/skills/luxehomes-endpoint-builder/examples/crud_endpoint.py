# Example: Complete CRUD Endpoint for Reviews
# This is a real, working implementation showing all CRUD operations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List

from database import get_db
from models.review import Review
from models.property import Property
from models.lead import Lead
from models.admin_user import AdminUser
from schemas.review import ReviewCreate, ReviewUpdate, ReviewOut
from services.auth import get_current_admin

router = APIRouter()

# ============================================================================
# PUBLIC ENDPOINTS
# ============================================================================

@router.get('/properties/{property_id}/reviews', response_model=List[ReviewOut])
async def get_property_reviews(
    property_id: int,
    approved_only: bool = True,
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    '''Get all reviews for a property.

    Query params:
    - approved_only: Only show approved reviews (default true)
    - skip: Pagination offset
    - limit: Max results (max 100)
    '''
    query = select(Review).where(Review.property_id == property_id)

    if approved_only:
        query = query.where(Review.is_approved == True)

    query = query.order_by(Review.created_at.desc()).offset(skip).limit(min(limit, 100))
    result = await db.execute(query)
    reviews = result.scalars().all()

    return reviews


@router.get('/properties/{property_id}/reviews/stats')
async def get_property_review_stats(
    property_id: int,
    db: AsyncSession = Depends(get_db)
):
    '''Get review statistics for a property.'''
    # Verify property exists
    prop_result = await db.execute(
        select(Property).where(Property.id == property_id)
    )
    if not prop_result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Property {property_id} not found'
        )

    # Get stats
    total_reviews = await db.scalar(
        select(func.count(Review.id)).where(
            Review.property_id == property_id,
            Review.is_approved == True
        )
    )

    avg_rating = await db.scalar(
        select(func.avg(Review.rating)).where(
            Review.property_id == property_id,
            Review.is_approved == True
        )
    )

    # Rating distribution
    rating_dist = {}
    for rating in range(1, 6):
        count = await db.scalar(
            select(func.count(Review.id)).where(
                Review.property_id == property_id,
                Review.rating == rating,
                Review.is_approved == True
            )
        )
        rating_dist[f'{rating}_star'] = count

    return {
        'property_id': property_id,
        'total_reviews': total_reviews or 0,
        'average_rating': round(avg_rating, 1) if avg_rating else 0,
        'rating_distribution': rating_dist
    }


# ============================================================================
# PROTECTED ENDPOINTS (Admin Only)
# ============================================================================

@router.post('/admin/reviews', response_model=ReviewOut, status_code=status.HTTP_201_CREATED)
async def create_review(
    data: ReviewCreate,
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)
):
    '''Create a new review. Admin only.'''
    # Verify property exists
    prop_result = await db.execute(
        select(Property).where(Property.id == data.property_id)
    )
    if not prop_result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Property {data.property_id} not found'
        )

    # Verify lead exists
    lead_result = await db.execute(
        select(Lead).where(Lead.id == data.lead_id)
    )
    if not lead_result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Lead {data.lead_id} not found'
        )

    # Check for duplicate review
    existing = await db.execute(
        select(Review).where(
            Review.property_id == data.property_id,
            Review.lead_id == data.lead_id
        )
    )
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Lead has already reviewed this property'
        )

    # Create review
    review = Review(**data.dict())
    db.add(review)
    await db.commit()
    await db.refresh(review)

    return review


@router.patch('/admin/reviews/{review_id}', response_model=ReviewOut)
async def update_review(
    review_id: int,
    data: ReviewUpdate,
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)
):
    '''Update a review. Admin only.'''
    result = await db.execute(
        select(Review).where(Review.id == review_id)
    )
    review = result.scalar_one_or_none()

    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Review {review_id} not found'
        )

    # Update fields
    for field, value in data.dict(exclude_unset=True).items():
        setattr(review, field, value)

    await db.commit()
    await db.refresh(review)

    return review


@router.patch('/admin/reviews/{review_id}/approve')
async def approve_review(
    review_id: int,
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)
):
    '''Approve a review for public display. Admin only.'''
    result = await db.execute(
        select(Review).where(Review.id == review_id)
    )
    review = result.scalar_one_or_none()

    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Review {review_id} not found'
        )

    review.is_approved = True
    await db.commit()

    return {'message': 'Review approved', 'review_id': review_id}


@router.delete('/admin/reviews/{review_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_review(
    review_id: int,
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)
):
    '''Delete a review. Admin only.'''
    result = await db.execute(
        select(Review).where(Review.id == review_id)
    )
    review = result.scalar_one_or_none()

    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Review {review_id} not found'
        )

    await db.delete(review)
    await db.commit()


@router.get('/admin/reviews/pending', response_model=List[ReviewOut])
async def get_pending_reviews(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)
):
    '''Get all pending (unapproved) reviews. Admin only.'''
    query = select(Review).where(
        Review.is_approved == False
    ).order_by(Review.created_at.desc()).offset(skip).limit(limit)

    result = await db.execute(query)
    reviews = result.scalars().all()

    return reviews
