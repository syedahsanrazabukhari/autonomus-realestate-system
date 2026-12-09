# Example: JWT Authentication Endpoints
# This shows how to implement JWT-based authentication in LuxeHomes

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel, EmailStr

from database import get_db
from models.admin_user import AdminUser
from config import settings

router = APIRouter()

# ============================================================================
# SECURITY SETUP
# ============================================================================

# Password hashing
pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

# JWT Bearer token scheme
security = HTTPBearer()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    '''Verify a password against its hash.'''
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    '''Hash a password for storing.'''
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    '''Create JWT access token.'''
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({'exp': expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    return encoded_jwt


async def get_current_admin(
    credentials: HTTPAuthCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
) -> AdminUser:
    '''Dependency to get current authenticated admin user.

    Use this in protected endpoints:
    @router.get('/admin/protected')
    async def protected_route(current_admin: AdminUser = Depends(get_current_admin)):
        ...
    '''
    token = credentials.credentials

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Could not validate credentials',
        headers={'WWW-Authenticate': 'Bearer'},
    )

    try:
        # Decode JWT token
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        admin_id: int = payload.get('sub')

        if admin_id is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    # Get admin user from database
    result = await db.execute(
        select(AdminUser).where(AdminUser.id == admin_id)
    )
    admin = result.scalar_one_or_none()

    if admin is None:
        raise credentials_exception

    if not admin.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Admin account is inactive'
        )

    return admin


# ============================================================================
# PYDANTIC SCHEMAS
# ============================================================================

class LoginRequest(BaseModel):
    '''Schema for login request.'''
    email: EmailStr
    password: str

    class Config:
        json_schema_extra = {
            'example': {
                'email': 'admin@luxehomes.pk',
                'password': 'secure_password_123'
            }
        }


class LoginResponse(BaseModel):
    '''Schema for login response.'''
    access_token: str
    token_type: str = 'bearer'
    expires_in: int  # seconds
    admin: dict

    class Config:
        json_schema_extra = {
            'example': {
                'access_token': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...',
                'token_type': 'bearer',
                'expires_in': 3600,
                'admin': {
                    'id': 1,
                    'email': 'admin@luxehomes.pk',
                    'name': 'Admin User'
                }
            }
        }


class RegisterRequest(BaseModel):
    '''Schema for admin registration.'''
    email: EmailStr
    password: str
    name: str
    role: str = 'admin'

    class Config:
        json_schema_extra = {
            'example': {
                'email': 'newadmin@luxehomes.pk',
                'password': 'secure_password_123',
                'name': 'New Admin',
                'role': 'admin'
            }
        }


class ChangePasswordRequest(BaseModel):
    '''Schema for password change.'''
    current_password: str
    new_password: str


# ============================================================================
# AUTHENTICATION ENDPOINTS
# ============================================================================

@router.post('/auth/login', response_model=LoginResponse)
async def login(
    credentials: LoginRequest,
    db: AsyncSession = Depends(get_db)
):
    '''Login endpoint - returns JWT token.

    Usage:
    1. Send POST request with email and password
    2. Receive JWT token in response
    3. Include token in subsequent requests: Authorization: Bearer <token>
    '''
    # Find admin by email
    result = await db.execute(
        select(AdminUser).where(AdminUser.email == credentials.email)
    )
    admin = result.scalar_one_or_none()

    # Verify admin exists and password is correct
    if not admin or not verify_password(credentials.password, admin.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Incorrect email or password',
            headers={'WWW-Authenticate': 'Bearer'},
        )

    if not admin.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Admin account is inactive'
        )

    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={'sub': admin.id},
        expires_delta=access_token_expires
    )

    # Update last login
    admin.last_login = datetime.utcnow()
    await db.commit()

    return LoginResponse(
        access_token=access_token,
        token_type='bearer',
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        admin={
            'id': admin.id,
            'email': admin.email,
            'name': admin.name,
            'role': admin.role
        }
    )


@router.post('/auth/register', response_model=LoginResponse, status_code=status.HTTP_201_CREATED)
async def register(
    data: RegisterRequest,
    db: AsyncSession = Depends(get_db)
):
    '''Register new admin user.

    Note: In production, this should be protected or disabled.
    Only super admins should be able to create new admin accounts.
    '''
    # Check if email already exists
    result = await db.execute(
        select(AdminUser).where(AdminUser.email == data.email)
    )
    if result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Email already registered'
        )

    # Validate password strength
    if len(data.password) < 8:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Password must be at least 8 characters'
        )

    # Create new admin
    hashed_password = get_password_hash(data.password)
    admin = AdminUser(
        email=data.email,
        hashed_password=hashed_password,
        name=data.name,
        role=data.role,
        is_active=True
    )

    db.add(admin)
    await db.commit()
    await db.refresh(admin)

    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={'sub': admin.id},
        expires_delta=access_token_expires
    )

    return LoginResponse(
        access_token=access_token,
        token_type='bearer',
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        admin={
            'id': admin.id,
            'email': admin.email,
            'name': admin.name,
            'role': admin.role
        }
    )


@router.get('/auth/me')
async def get_current_user_info(
    current_admin: AdminUser = Depends(get_current_admin)
):
    '''Get current authenticated admin user info.

    This endpoint requires authentication.
    Include JWT token in Authorization header: Bearer <token>
    '''
    return {
        'id': current_admin.id,
        'email': current_admin.email,
        'name': current_admin.name,
        'role': current_admin.role,
        'is_active': current_admin.is_active,
        'created_at': current_admin.created_at,
        'last_login': current_admin.last_login
    }


@router.post('/auth/change-password')
async def change_password(
    data: ChangePasswordRequest,
    current_admin: AdminUser = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db)
):
    '''Change password for current authenticated admin.'''
    # Verify current password
    if not verify_password(data.current_password, current_admin.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Current password is incorrect'
        )

    # Validate new password
    if len(data.new_password) < 8:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='New password must be at least 8 characters'
        )

    if data.new_password == data.current_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='New password must be different from current password'
        )

    # Update password
    current_admin.hashed_password = get_password_hash(data.new_password)
    await db.commit()

    return {'message': 'Password changed successfully'}


@router.post('/auth/logout')
async def logout(current_admin: AdminUser = Depends(get_current_admin)):
    '''Logout endpoint.

    Note: JWT tokens are stateless, so we can't truly "logout" on the server.
    The client should delete the token from storage.

    In production, you might want to implement a token blacklist.
    '''
    return {'message': 'Logged out successfully'}


# ============================================================================
# EXAMPLE PROTECTED ENDPOINTS
# ============================================================================

@router.get('/admin/dashboard/stats')
async def get_dashboard_stats(
    current_admin: AdminUser = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db)
):
    '''Example protected endpoint - requires JWT authentication.

    This endpoint can only be accessed with a valid JWT token.
    '''
    from models.lead import Lead
    from models.property import Property
    from sqlalchemy import func

    # Get stats
    total_leads = await db.scalar(select(func.count(Lead.id)))
    total_properties = await db.scalar(select(func.count(Property.id)))

    return {
        'admin': current_admin.name,
        'stats': {
            'total_leads': total_leads or 0,
            'total_properties': total_properties or 0
        }
    }


# ============================================================================
# USAGE EXAMPLES
# ============================================================================

# Frontend JavaScript example:
'''
// 1. Login
const loginResponse = await fetch('http://localhost:8000/api/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
        email: 'admin@luxehomes.pk',
        password: 'secure_password_123'
    })
});

const { access_token } = await loginResponse.json();

// 2. Store token (localStorage or secure cookie)
localStorage.setItem('token', access_token);

// 3. Use token in subsequent requests
const statsResponse = await fetch('http://localhost:8000/api/admin/dashboard/stats', {
    headers: {
        'Authorization': `Bearer ${access_token}`
    }
});

const stats = await statsResponse.json();
console.log(stats);
'''

# Python client example:
'''
import httpx

# Login
response = httpx.post('http://localhost:8000/api/auth/login', json={
    'email': 'admin@luxehomes.pk',
    'password': 'secure_password_123'
})
token = response.json()['access_token']

# Use token
headers = {'Authorization': f'Bearer {token}'}
stats = httpx.get('http://localhost:8000/api/admin/dashboard/stats', headers=headers)
print(stats.json())
'''
