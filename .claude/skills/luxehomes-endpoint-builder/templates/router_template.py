# Template: FastAPI Router for LuxeHomes
# Usage: Copy this template when creating a new router
# Replace: {{RESOURCE_NAME}}, {{resource_name}}, {{ResourceModel}}, {{ResourceSchema}}

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from database import get_db
from models.{{resource_name}} import {{ResourceModel}}
from schemas.{{resource_name}} import {{ResourceSchema}}Create, {{ResourceSchema}}Update, {{ResourceSchema}}Out

router = APIRouter()

# ============================================================================
# PUBLIC ENDPOINTS (No Authentication Required)
# ============================================================================

@router.get('/{{resource_name}}s', response_model=List[{{ResourceSchema}}Out])
async def list_{{resource_name}}s(
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    '''Get list of {{resource_name}}s with pagination.

    Query params:
    - skip: Pagination offset (default 0)
    - limit: Max results (default 20, max 100)
    '''
    query = select({{ResourceModel}}).offset(skip).limit(min(limit, 100))
    result = await db.execute(query)
    items = result.scalars().all()
    return items


@router.get('/{{resource_name}}s/{item_id}', response_model={{ResourceSchema}}Out)
async def get_{{resource_name}}(
    item_id: int,
    db: AsyncSession = Depends(get_db)
):
    '''Get single {{resource_name}} by ID.'''
    result = await db.execute(
        select({{ResourceModel}}).where({{ResourceModel}}.id == item_id)
    )
    item = result.scalar_one_or_none()

    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'{{ResourceModel}} {item_id} not found'
        )

    return item


# ============================================================================
# PROTECTED ENDPOINTS (JWT Authentication Required)
# ============================================================================

# Uncomment if you need admin-only endpoints:
# from services.auth import get_current_admin
# from models.admin_user import AdminUser

# @router.post('/admin/{{resource_name}}s', response_model={{ResourceSchema}}Out, status_code=status.HTTP_201_CREATED)
# async def create_{{resource_name}}(
#     data: {{ResourceSchema}}Create,
#     db: AsyncSession = Depends(get_db),
#     current_admin: AdminUser = Depends(get_current_admin)
# ):
#     '''Create new {{resource_name}}. Admin only.'''
#     item = {{ResourceModel}}(**data.dict())
#     db.add(item)
#     await db.commit()
#     await db.refresh(item)
#     return item


# @router.patch('/admin/{{resource_name}}s/{item_id}', response_model={{ResourceSchema}}Out)
# async def update_{{resource_name}}(
#     item_id: int,
#     data: {{ResourceSchema}}Update,
#     db: AsyncSession = Depends(get_db),
#     current_admin: AdminUser = Depends(get_current_admin)
# ):
#     '''Update {{resource_name}}. Admin only.'''
#     result = await db.execute(
#         select({{ResourceModel}}).where({{ResourceModel}}.id == item_id)
#     )
#     item = result.scalar_one_or_none()
#
#     if not item:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f'{{ResourceModel}} {item_id} not found'
#         )
#
#     # Update fields
#     for field, value in data.dict(exclude_unset=True).items():
#         setattr(item, field, value)
#
#     await db.commit()
#     await db.refresh(item)
#     return item


# @router.delete('/admin/{{resource_name}}s/{item_id}', status_code=status.HTTP_204_NO_CONTENT)
# async def delete_{{resource_name}}(
#     item_id: int,
#     db: AsyncSession = Depends(get_db),
#     current_admin: AdminUser = Depends(get_current_admin)
# ):
#     '''Delete {{resource_name}}. Admin only.'''
#     result = await db.execute(
#         select({{ResourceModel}}).where({{ResourceModel}}.id == item_id)
#     )
#     item = result.scalar_one_or_none()
#
#     if not item:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f'{{ResourceModel}} {item_id} not found'
#         )
#
#     await db.delete(item)
#     await db.commit()
