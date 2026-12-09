# LuxeHomes Endpoint Examples

This folder contains complete, working examples of FastAPI endpoints for the LuxeHomes project. Each example demonstrates best practices and can be used as a reference when building new endpoints.

## 📁 Available Examples

### 1. `crud_endpoint.py` - Complete CRUD Operations
**Use this when:** Creating endpoints for managing resources (reviews, appointments, favorites, etc.)

**Demonstrates:**
- ✅ Full CRUD operations (Create, Read, Update, Delete)
- ✅ Public vs protected endpoints
- ✅ Pagination and filtering
- ✅ Aggregation queries (stats, counts, averages)
- ✅ Relationship handling (property → reviews)
- ✅ Validation and error handling
- ✅ Duplicate prevention
- ✅ Approval workflows

**Key patterns:**
```python
# Public endpoint with pagination
@router.get('/properties/{property_id}/reviews')
async def get_property_reviews(
    property_id: int,
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    ...

# Protected endpoint with JWT auth
@router.post('/admin/reviews')
async def create_review(
    data: ReviewCreate,
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)
):
    ...

# Aggregation endpoint
@router.get('/properties/{property_id}/reviews/stats')
async def get_property_review_stats(...):
    # Returns: total_reviews, average_rating, rating_distribution
    ...
```

---

### 2. `websocket_endpoint.py` - Real-Time Features
**Use this when:** Building real-time features (chat, notifications, live updates)

**Demonstrates:**
- ✅ WebSocket connection management
- ✅ Room-based broadcasting
- ✅ Personal messages vs broadcast
- ✅ Connection lifecycle (connect, disconnect, keepalive)
- ✅ JSON message handling
- ✅ Integration with other parts of the app

**Key patterns:**
```python
# WebSocket endpoint
@router.websocket('/ws/chat/{session_id}')
async def websocket_chat(websocket: WebSocket, session_id: str):
    await manager.connect(websocket, session_id)
    try:
        while True:
            data = await websocket.receive_text()
            # Process and respond
    except WebSocketDisconnect:
        manager.disconnect(session_id)

# Broadcasting to room
await manager.broadcast_to_room(message, room_id, exclude=sender_id)

# Notify from other parts of app
async def notify_new_lead(lead_data: dict):
    await manager.broadcast_to_room(
        json.dumps({'type': 'new_lead', 'data': lead_data}),
        'admin_dashboard'
    )
```

**Use cases:**
- Real-time chat with Aria
- Admin dashboard live updates
- Property update notifications
- Typing indicators
- Live lead notifications

---

### 3. `protected_endpoint.py` - JWT Authentication
**Use this when:** Building authentication or protected admin endpoints

**Demonstrates:**
- ✅ JWT token generation and validation
- ✅ Password hashing with bcrypt
- ✅ Login/register/logout endpoints
- ✅ Protected endpoint pattern
- ✅ Password change functionality
- ✅ Token expiration handling
- ✅ User info retrieval

**Key patterns:**
```python
# Login endpoint
@router.post('/auth/login')
async def login(credentials: LoginRequest, db: AsyncSession = Depends(get_db)):
    # Verify credentials
    admin = await verify_admin(credentials.email, credentials.password, db)
    
    # Create JWT token
    access_token = create_access_token(data={'sub': admin.id})
    
    return {'access_token': access_token, 'token_type': 'bearer'}

# Protected endpoint
@router.get('/admin/dashboard/stats')
async def get_dashboard_stats(
    current_admin: AdminUser = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db)
):
    # Only accessible with valid JWT token
    ...

# Dependency for JWT auth
async def get_current_admin(
    credentials: HTTPAuthCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
) -> AdminUser:
    # Decode JWT, verify, return admin user
    ...
```

**Security features:**
- Password hashing (bcrypt)
- JWT token expiration
- Active user check
- Password strength validation
- Current password verification for changes

---

## 🎯 How to Use These Examples

### 1. Copy-Paste Approach
```bash
# Copy example to your routers folder
cp examples/crud_endpoint.py backend/routers/reviews.py

# Customize for your resource
# Replace: Review → YourModel, ReviewCreate → YourSchema, etc.
```

### 2. Reference Approach
Open the example and reference specific patterns:
- "How do I add pagination?" → See `crud_endpoint.py` line 30
- "How do I broadcast WebSocket messages?" → See `websocket_endpoint.py` line 85
- "How do I protect an endpoint?" → See `protected_endpoint.py` line 180

### 3. Learning Approach
Read through examples to understand:
- FastAPI best practices
- Async/await patterns
- Error handling strategies
- Database query patterns
- Security implementations

---

## 🔗 Related Files

### Templates (in `../templates/`)
Use these when creating new endpoints from scratch:
- `router_template.py` - Boilerplate router with placeholders
- `schema_template.py` - Pydantic schemas template
- `test_template.py` - Test file template

### Main Skill (in `../SKILL.md`)
Complete guide to creating FastAPI endpoints with:
- Detailed explanations
- Best practices
- Common pitfalls
- Testing strategies

---

## 📚 Common Patterns Reference

### Pattern: Pagination
```python
@router.get('/items')
async def list_items(
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    query = select(Item).offset(skip).limit(min(limit, 100))
    result = await db.execute(query)
    return result.scalars().all()
```

### Pattern: Filtering
```python
@router.get('/items')
async def list_items(
    status: str | None = None,
    min_price: float | None = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(Item)
    if status:
        query = query.where(Item.status == status)
    if min_price:
        query = query.where(Item.price >= min_price)
    result = await db.execute(query)
    return result.scalars().all()
```

### Pattern: Error Handling
```python
# 404 Not Found
if not item:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f'Item {item_id} not found'
    )

# 400 Bad Request
if invalid_data:
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail='Invalid data: reason here'
    )

# 401 Unauthorized
if not authenticated:
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Authentication required',
        headers={'WWW-Authenticate': 'Bearer'}
    )
```

### Pattern: Aggregation
```python
from sqlalchemy import func

# Count
total = await db.scalar(select(func.count(Item.id)))

# Average
avg_price = await db.scalar(select(func.avg(Item.price)))

# Group by
result = await db.execute(
    select(Item.category, func.count(Item.id))
    .group_by(Item.category)
)
```

---

## 🚀 Next Steps

1. **Read the examples** - Understand the patterns
2. **Copy templates** - Use templates for new endpoints
3. **Customize** - Adapt to your specific needs
4. **Test** - Use test_template.py for testing
5. **Iterate** - Improve based on real usage

---

## 💡 Tips

**DO:**
- ✅ Use async/await for all database operations
- ✅ Add proper error handling (404, 400, 401, etc.)
- ✅ Validate input with Pydantic schemas
- ✅ Use Depends() for dependency injection
- ✅ Add pagination to list endpoints
- ✅ Document with docstrings

**DON'T:**
- ❌ Use sync functions for database operations
- ❌ Expose internal errors to users
- ❌ Skip input validation
- ❌ Forget to handle edge cases
- ❌ Return unlimited results (always paginate)
- ❌ Hardcode credentials or secrets

---

**Built for LuxeHomes Pakistan** — Your properties sell 24/7, even while you sleep.

*Last updated: 2026-05-07*
