# LuxeHomes Pakistan - Data Model

**Version:** 1.0.0  
**Date:** 2026-05-07  
**Status:** Design  
**Database:** PostgreSQL 16+

---

## Database Schema Overview

The LuxeHomes database consists of 4 core tables:
1. **leads** - Captured leads with contact information and scores
2. **properties** - Property listings
3. **appointments** - Property viewing requests
4. **admin_users** - Admin authentication

Additionally, the OpenAI Agents SDK manages:
- **agent_sessions** - Conversation persistence (managed by SQLAlchemySession)

---

## Table: leads

**Purpose:** Store all captured leads with contact information, preferences, and scores.

### Schema

```sql
CREATE TABLE leads (
    id SERIAL PRIMARY KEY,
    
    -- Contact Information
    name VARCHAR(100),
    email VARCHAR(200),
    phone VARCHAR(30),
    
    -- Preferences
    budget VARCHAR(50),              -- e.g., '1.5-2 crore', '50 lakh'
    location VARCHAR(100),           -- e.g., 'DHA Phase 6', 'Bahria Town'
    property_type VARCHAR(50),       -- 'apartment', 'house', 'villa', 'plot'
    timeline VARCHAR(50),            -- 'immediate', '3 months', 'just exploring'
    
    -- Metadata
    source VARCHAR(30) DEFAULT 'chatbot',  -- 'chatbot', 'voice'
    status VARCHAR(30) DEFAULT 'new',      -- 'new', 'contacted', 'closed_won', 'closed_lost', 'unsubscribed'
    score INTEGER DEFAULT 0,               -- 0-100 lead quality score
    notes TEXT,                            -- Admin notes
    session_id VARCHAR(100),               -- Chat session ID
    
    -- Timestamps
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Indexes
    INDEX idx_leads_status (status),
    INDEX idx_leads_score (score),
    INDEX idx_leads_created_at (created_at),
    INDEX idx_leads_email (email),
    INDEX idx_leads_phone (phone)
);
```

### SQLAlchemy Model

```python
from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from database import Base

class Lead(Base):
    __tablename__ = 'leads'
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Contact Information
    name = Column(String(100), nullable=True)
    email = Column(String(200), nullable=True, index=True)
    phone = Column(String(30), nullable=True, index=True)
    
    # Preferences
    budget = Column(String(50), nullable=True)
    location = Column(String(100), nullable=True)
    property_type = Column(String(50), nullable=True)
    timeline = Column(String(50), nullable=True)
    
    # Metadata
    source = Column(String(30), default='chatbot')
    status = Column(String(30), default='new', index=True)
    score = Column(Integer, default=0, index=True)
    notes = Column(Text, nullable=True)
    session_id = Column(String(100), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
```

### Field Descriptions

| Field | Type | Nullable | Description |
|-------|------|----------|-------------|
| id | INTEGER | No | Primary key, auto-increment |
| name | VARCHAR(100) | Yes | Full name of the lead |
| email | VARCHAR(200) | Yes | Email address |
| phone | VARCHAR(30) | Yes | Pakistani phone number (e.g., 0300-1234567) |
| budget | VARCHAR(50) | Yes | Budget range (e.g., '1.5-2 crore') |
| location | VARCHAR(100) | Yes | Preferred area (e.g., 'DHA Phase 6') |
| property_type | VARCHAR(50) | Yes | Type: 'apartment', 'house', 'villa', 'plot' |
| timeline | VARCHAR(50) | Yes | When they want to buy (e.g., 'immediate') |
| source | VARCHAR(30) | No | 'chatbot' or 'voice' |
| status | VARCHAR(30) | No | Lead status (see Status Values below) |
| score | INTEGER | No | Lead quality score (0-100) |
| notes | TEXT | Yes | Admin notes about the lead |
| session_id | VARCHAR(100) | Yes | Chat session ID for conversation tracking |
| created_at | TIMESTAMP | No | When lead was captured |
| updated_at | TIMESTAMP | No | Last update time |

### Status Values

| Status | Description | Next Action |
|--------|-------------|-------------|
| new | Just captured, agent not yet notified | Send notification |
| contacted | Agent made first contact | Follow up |
| closed_won | Deal completed successfully | Archive |
| closed_lost | Lead did not convert | Archive |
| unsubscribed | User opted out of communications | No contact |

### Indexes

- **idx_leads_status**: For filtering by status in admin dashboard
- **idx_leads_score**: For sorting by score (hot leads first)
- **idx_leads_created_at**: For sorting by date (recent leads first)
- **idx_leads_email**: For duplicate checking and lookups
- **idx_leads_phone**: For duplicate checking and lookups

### Sample Data

```sql
INSERT INTO leads (name, email, phone, budget, location, property_type, timeline, source, status, score, session_id)
VALUES 
    ('Ahmed Khan', 'ahmed@example.com', '0300-1234567', '2 crore', 'DHA Phase 6', 'apartment', 'immediate', 'chatbot', 'new', 85, 'sess-123'),
    ('Fatima Ali', 'fatima@example.com', '0321-9876543', '1.5 crore', 'Bahria Town', 'house', '3 months', 'voice', 'contacted', 65, 'sess-456');
```

---

## Table: properties

**Purpose:** Store property listings with details, pricing, and location.

### Schema

```sql
CREATE TABLE properties (
    id SERIAL PRIMARY KEY,
    
    -- Basic Information
    title VARCHAR(200) NOT NULL,
    description TEXT,
    
    -- Pricing
    price_crore FLOAT NOT NULL,          -- Price in PKR crore
    price_display VARCHAR(50) NOT NULL,  -- Formatted price (e.g., '1.5 Crore')
    
    -- Property Details
    bedrooms INTEGER,
    bathrooms INTEGER,
    area_sqft INTEGER,
    area_marla FLOAT,
    
    -- Location
    city_area VARCHAR(100) NOT NULL,     -- e.g., 'DHA Phase 6'
    city VARCHAR(50) DEFAULT 'Karachi',
    latitude FLOAT,
    longitude FLOAT,
    
    -- Classification
    property_type VARCHAR(50) NOT NULL,  -- 'apartment', 'house', 'villa', 'plot'
    purpose VARCHAR(20) DEFAULT 'sale',  -- 'sale', 'rent'
    status VARCHAR(20) DEFAULT 'available',  -- 'available', 'sold', 'rented'
    
    -- Features
    is_featured BOOLEAN DEFAULT FALSE,
    is_verified BOOLEAN DEFAULT FALSE,
    images JSON DEFAULT '[]',            -- Array of image URLs
    amenities JSON DEFAULT '[]',         -- Array of amenities
    
    -- Timestamps
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Indexes
    INDEX idx_properties_city_area (city_area),
    INDEX idx_properties_price (price_crore),
    INDEX idx_properties_status (status),
    INDEX idx_properties_type (property_type),
    INDEX idx_properties_city_price (city, price_crore)
);
```

### SQLAlchemy Model

```python
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, JSON, Boolean
from datetime import datetime
from database import Base

class Property(Base):
    __tablename__ = 'properties'
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Basic Information
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    
    # Pricing
    price_crore = Column(Float, nullable=False, index=True)
    price_display = Column(String(50), nullable=False)
    
    # Property Details
    bedrooms = Column(Integer, nullable=True)
    bathrooms = Column(Integer, nullable=True)
    area_sqft = Column(Integer, nullable=True)
    area_marla = Column(Float, nullable=True)
    
    # Location
    city_area = Column(String(100), nullable=False, index=True)
    city = Column(String(50), default='Karachi')
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    
    # Classification
    property_type = Column(String(50), nullable=False, index=True)
    purpose = Column(String(20), default='sale')
    status = Column(String(20), default='available', index=True)
    
    # Features
    is_featured = Column(Boolean, default=False)
    is_verified = Column(Boolean, default=False)
    images = Column(JSON, default=list)
    amenities = Column(JSON, default=list)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Composite index
    __table_args__ = (
        Index('idx_city_price', 'city', 'price_crore'),
    )
```

### Field Descriptions

| Field | Type | Nullable | Description |
|-------|------|----------|-------------|
| id | INTEGER | No | Primary key, auto-increment |
| title | VARCHAR(200) | No | Property title/headline |
| description | TEXT | Yes | Detailed description |
| price_crore | FLOAT | No | Price in PKR crore (e.g., 2.5) |
| price_display | VARCHAR(50) | No | Formatted price (e.g., '2.5 Crore') |
| bedrooms | INTEGER | Yes | Number of bedrooms |
| bathrooms | INTEGER | Yes | Number of bathrooms |
| area_sqft | INTEGER | Yes | Area in square feet |
| area_marla | FLOAT | Yes | Area in marla (Pakistani unit) |
| city_area | VARCHAR(100) | No | Specific area (e.g., 'DHA Phase 6') |
| city | VARCHAR(50) | No | City name (default: 'Karachi') |
| latitude | FLOAT | Yes | GPS latitude |
| longitude | FLOAT | Yes | GPS longitude |
| property_type | VARCHAR(50) | No | 'apartment', 'house', 'villa', 'plot' |
| purpose | VARCHAR(20) | No | 'sale' or 'rent' |
| status | VARCHAR(20) | No | 'available', 'sold', 'rented' |
| is_featured | BOOLEAN | No | Featured on homepage |
| is_verified | BOOLEAN | No | Verified by LuxeHomes |
| images | JSON | No | Array of image URLs |
| amenities | JSON | No | Array of amenities (e.g., ['pool', 'gym']) |
| created_at | TIMESTAMP | No | When property was added |

### Sample Data

```sql
INSERT INTO properties (title, description, price_crore, price_display, bedrooms, bathrooms, area_sqft, area_marla, city_area, city, property_type, purpose, status, is_featured, is_verified, images, amenities)
VALUES 
    ('Luxury 3 Bed Apartment in DHA Phase 6', 'Spacious apartment with modern amenities', 2.5, '2.5 Crore', 3, 3, 1800, 4.0, 'DHA Phase 6', 'Karachi', 'apartment', 'sale', 'available', TRUE, TRUE, '["img1.jpg", "img2.jpg"]', '["pool", "gym", "parking"]'),
    ('Beautiful Villa in Bahria Town', 'Stunning villa with garden', 4.0, '4 Crore', 5, 4, 3500, 7.8, 'Bahria Town', 'Karachi', 'villa', 'sale', 'available', TRUE, TRUE, '["img3.jpg", "img4.jpg"]', '["garden", "garage", "security"]');
```

---

## Table: appointments

**Purpose:** Store property viewing requests that require admin approval.

### Schema

```sql
CREATE TABLE appointments (
    id SERIAL PRIMARY KEY,
    
    -- Lead Information
    lead_name VARCHAR(100) NOT NULL,
    lead_phone VARCHAR(30) NOT NULL,
    
    -- Property Information
    property_title VARCHAR(200) NOT NULL,
    
    -- Scheduling
    preferred_date VARCHAR(100) NOT NULL,  -- Free-form date (e.g., 'Saturday afternoon')
    
    -- Status
    status VARCHAR(30) DEFAULT 'pending',  -- 'pending', 'confirmed', 'completed', 'cancelled'
    
    -- Timestamps
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Indexes
    INDEX idx_appointments_status (status),
    INDEX idx_appointments_created_at (created_at)
);
```

### SQLAlchemy Model

```python
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base

class Appointment(Base):
    __tablename__ = 'appointments'
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Lead Information
    lead_name = Column(String(100), nullable=False)
    lead_phone = Column(String(30), nullable=False)
    
    # Property Information
    property_title = Column(String(200), nullable=False)
    
    # Scheduling
    preferred_date = Column(String(100), nullable=False)
    
    # Status
    status = Column(String(30), default='pending', index=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
```

### Status Values

| Status | Description |
|--------|-------------|
| pending | Awaiting admin approval |
| confirmed | Admin approved, viewing scheduled |
| completed | Viewing completed |
| cancelled | Viewing cancelled |

---

## Table: admin_users

**Purpose:** Store admin user accounts for dashboard access.

### Schema

```sql
CREATE TABLE admin_users (
    id SERIAL PRIMARY KEY,
    
    -- Authentication
    email VARCHAR(200) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    
    -- Profile
    name VARCHAR(100) NOT NULL,
    role VARCHAR(50) DEFAULT 'admin',  -- 'admin', 'super_admin'
    
    -- Status
    is_active BOOLEAN DEFAULT TRUE,
    last_login TIMESTAMP,
    
    -- Timestamps
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Indexes
    UNIQUE INDEX idx_admin_email (email)
);
```

### SQLAlchemy Model

```python
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from datetime import datetime
from database import Base

class AdminUser(Base):
    __tablename__ = 'admin_users'
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Authentication
    email = Column(String(200), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    
    # Profile
    name = Column(String(100), nullable=False)
    role = Column(String(50), default='admin')
    
    # Status
    is_active = Column(Boolean, default=True)
    last_login = Column(DateTime, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
```

### Sample Data

```sql
-- Password: admin123 (hashed with bcrypt)
INSERT INTO admin_users (email, hashed_password, name, role, is_active)
VALUES 
    ('admin@luxehomes.pk', '$2b$12$...', 'Admin User', 'super_admin', TRUE);
```

---

## Relationships

### Current Relationships

Currently, tables are independent (no foreign keys). This is intentional for Phase 1 to keep the schema simple.

### Future Relationships (Phase 2+)

```sql
-- Add foreign key from appointments to leads
ALTER TABLE appointments 
ADD COLUMN lead_id INTEGER REFERENCES leads(id);

-- Add foreign key from appointments to properties
ALTER TABLE appointments 
ADD COLUMN property_id INTEGER REFERENCES properties(id);

-- Add many-to-many for favorite properties
CREATE TABLE lead_property_favorites (
    lead_id INTEGER REFERENCES leads(id),
    property_id INTEGER REFERENCES properties(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (lead_id, property_id)
);
```

---

## Indexes Strategy

### Why These Indexes?

**leads table:**
- `status`: Filtered in admin dashboard ("show me all new leads")
- `score`: Sorted for prioritization ("show hot leads first")
- `created_at`: Sorted for recency ("show recent leads")
- `email`, `phone`: Duplicate checking and lookups

**properties table:**
- `city_area`: Most common search filter
- `price_crore`: Most common search filter
- `status`: Filter out sold properties
- `property_type`: Common filter
- `(city, price_crore)`: Composite index for common query pattern

**appointments table:**
- `status`: Filter pending approvals
- `created_at`: Sort by date

**admin_users table:**
- `email`: Login lookups (unique constraint also creates index)

---

## Database Migrations

### Initial Migration

```bash
# Generate migration
uv run alembic revision --autogenerate -m "initial_tables"

# Review migration file
# alembic/versions/xxxx_initial_tables.py

# Apply migration
uv run alembic upgrade head
```

### Migration Best Practices

1. **Always review auto-generated migrations** - Alembic can make mistakes
2. **Test on dev database first** - Never run untested migrations on production
3. **Write reversible migrations** - Implement proper `downgrade()` functions
4. **One change per migration** - Don't mix schema changes with data migrations
5. **Backup before migrating** - Always have a rollback plan

---

## Query Patterns

### Common Queries

**Get hot leads (score >= 75):**
```sql
SELECT * FROM leads 
WHERE score >= 75 AND status = 'new'
ORDER BY score DESC, created_at DESC;
```

**Search properties:**
```sql
SELECT * FROM properties 
WHERE city_area ILIKE '%DHA%' 
  AND price_crore <= 2.5 
  AND status = 'available'
ORDER BY price_crore ASC
LIMIT 3;
```

**Get pending viewing requests:**
```sql
SELECT * FROM appointments 
WHERE status = 'pending'
ORDER BY created_at ASC;
```

**Dashboard analytics:**
```sql
SELECT 
    COUNT(*) as total_leads,
    AVG(score) as avg_score,
    COUNT(CASE WHEN status = 'new' THEN 1 END) as new_leads,
    COUNT(CASE WHEN status = 'contacted' THEN 1 END) as contacted_leads
FROM leads;
```

---

## Data Validation

### Application-Level Validation (Pydantic)

```python
from pydantic import BaseModel, EmailStr, Field

class LeadCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    phone: str = Field(..., pattern=r'^03\d{9}$')  # Pakistani mobile
    budget: str
    location: str
    property_type: str
    timeline: str
```

### Database-Level Constraints

```sql
-- Add check constraints
ALTER TABLE leads 
ADD CONSTRAINT ck_leads_score CHECK (score >= 0 AND score <= 100);

ALTER TABLE properties 
ADD CONSTRAINT ck_properties_price CHECK (price_crore > 0);

ALTER TABLE properties 
ADD CONSTRAINT ck_properties_bedrooms CHECK (bedrooms >= 0);
```

---

## Backup & Recovery

### Backup Strategy

**Daily Backups:**
```bash
# Automated daily backup
pg_dump -h localhost -U postgres luxehomes > backup_$(date +%Y%m%d).sql
```

**Retention:**
- Keep daily backups for 7 days
- Keep weekly backups for 4 weeks
- Keep monthly backups for 12 months

### Recovery

```bash
# Restore from backup
psql -h localhost -U postgres luxehomes < backup_20260507.sql
```

---

## Performance Considerations

### Connection Pooling

SQLAlchemy handles connection pooling automatically:

```python
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,
    pool_size=10,        # Max 10 connections
    max_overflow=20,     # Allow 20 overflow connections
    pool_pre_ping=True,  # Verify connections before use
)
```

### Query Optimization

1. **Use indexes** - All filtered/sorted columns have indexes
2. **Limit results** - Always paginate (max 100 results)
3. **Select specific columns** - Don't use `SELECT *` in production
4. **Use async** - All database operations are async
5. **Avoid N+1 queries** - Use joins or eager loading

---

## Security

### Password Storage

```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

# Hash password
hashed = pwd_context.hash('plain_password')

# Verify password
is_valid = pwd_context.verify('plain_password', hashed)
```

### SQL Injection Prevention

SQLAlchemy ORM prevents SQL injection by using parameterized queries:

```python
# Safe - uses parameterized query
result = await db.execute(
    select(Lead).where(Lead.email == user_input)
)

# Unsafe - never do this
result = await db.execute(
    f"SELECT * FROM leads WHERE email = '{user_input}'"
)
```

---

**Next Steps:**
1. Review and approve data model
2. Create initial migration
3. Apply migration to dev database
4. Seed sample data
5. Begin implementation
