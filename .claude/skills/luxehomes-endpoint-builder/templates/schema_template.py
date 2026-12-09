# Template: Pydantic Schemas for LuxeHomes
# Usage: Copy this template when creating schemas for a new resource
# Replace: {{ResourceName}}, {{resource_name}}

from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

# ============================================================================
# CREATE SCHEMA (for POST requests)
# ============================================================================

class {{ResourceName}}Create(BaseModel):
    '''Schema for creating a new {{resource_name}}.'''

    # Required fields
    name: str = Field(..., min_length=1, max_length=100, description="Name of the {{resource_name}}")
    email: EmailStr = Field(..., description="Email address")

    # Optional fields
    description: Optional[str] = Field(None, max_length=500, description="Optional description")
    is_active: bool = Field(True, description="Whether the {{resource_name}} is active")

    # Example with validation
    # phone: str = Field(..., pattern=r'^03\d{9}$', description="Pakistani mobile number")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Example Name",
                "email": "example@luxehomes.pk",
                "description": "Optional description here",
                "is_active": True
            }
        }


# ============================================================================
# UPDATE SCHEMA (for PATCH requests)
# ============================================================================

class {{ResourceName}}Update(BaseModel):
    '''Schema for updating an existing {{resource_name}}.

    All fields are optional - only provided fields will be updated.
    '''

    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    description: Optional[str] = Field(None, max_length=500)
    is_active: Optional[bool] = None

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Updated Name",
                "is_active": False
            }
        }


# ============================================================================
# OUTPUT SCHEMA (for responses)
# ============================================================================

class {{ResourceName}}Out(BaseModel):
    '''Schema for {{resource_name}} in API responses.

    Includes all fields from the database model.
    '''

    id: int
    name: str
    email: str
    description: Optional[str]
    is_active: bool

    # Timestamps
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Allows conversion from SQLAlchemy models
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Example Name",
                "email": "example@luxehomes.pk",
                "description": "Example description",
                "is_active": True,
                "created_at": "2026-05-07T00:00:00Z",
                "updated_at": "2026-05-07T00:00:00Z"
            }
        }


# ============================================================================
# LIST RESPONSE SCHEMA (for paginated lists)
# ============================================================================

class {{ResourceName}}ListResponse(BaseModel):
    '''Schema for paginated list of {{resource_name}}s.'''

    items: list[{{ResourceName}}Out]
    total: int
    skip: int
    limit: int

    class Config:
        json_schema_extra = {
            "example": {
                "items": [
                    {
                        "id": 1,
                        "name": "Example 1",
                        "email": "example1@luxehomes.pk",
                        "description": None,
                        "is_active": True,
                        "created_at": "2026-05-07T00:00:00Z",
                        "updated_at": "2026-05-07T00:00:00Z"
                    }
                ],
                "total": 1,
                "skip": 0,
                "limit": 20
            }
        }


# ============================================================================
# COMMON VALIDATION PATTERNS
# ============================================================================

# Pakistani phone number validation
# phone: str = Field(..., pattern=r'^03\d{9}$', description="Format: 03XXXXXXXXX")

# Price validation (positive only)
# price: float = Field(..., gt=0, description="Price must be positive")

# Enum validation
# from enum import Enum
# class Status(str, Enum):
#     ACTIVE = "active"
#     INACTIVE = "inactive"
# status: Status = Field(Status.ACTIVE)

# Date validation
# from datetime import date
# birth_date: date = Field(..., description="Birth date in YYYY-MM-DD format")

# URL validation
# from pydantic import HttpUrl
# website: HttpUrl = Field(..., description="Website URL")

# Custom validator
# from pydantic import field_validator
# @field_validator('email')
# @classmethod
# def email_must_be_lowercase(cls, v: str) -> str:
#     return v.lower()
