---
name: luxehomes-database-model
description: Create new SQLAlchemy models and Alembic migrations for the LuxeHomes database. Use this skill when the user wants to add new database tables, modify existing schemas, create relationships between models, add indexes for performance, or generate and apply database migrations. Also use when extending the data model with new fields, creating junction tables, or implementing soft deletes.
---

# LuxeHomes Database Model & Migration Creator

Create SQLAlchemy models and Alembic migrations following LuxeHomes patterns: async operations, proper relationships, indexes for performance, and safe migration strategies.

## When to Use This Skill

- Adding new database tables (appointments, reviews, favorites, etc.)
- Modifying existing table schemas (adding columns, changing types)
- Creating relationships between tables (foreign keys, many-to-many)
- Adding indexes for query performance
- Implementing soft deletes or audit trails
- Generating and applying Alembic migrations
- Rolling back migrations safely

## Core Database Patterns

### 1. SQLAlchemy Model Structure

Every model follows this pattern:

```python
# backend/models/example.py
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Example(Base):
    __tablename__ = 'examples'
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True)
    
    # Required fields
    name = Column(String(100), nullable=False)
    email = Column(String(200), nullable=False, unique=True, index=True)
    
    # Optional fields
    description = Column(Text, nullable=True)
    score = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    
    # Foreign keys
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Relationships
    user = relationship('User', back_populates='examples')
    
    # Timestamps (always include these)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
```

**Model guidelines:**
- Always inherit from `Base` (imported from `database.py`)
- Use `__tablename__` to specify table name (plural, lowercase)
- Always include `id` as primary key with index
- Add `created_at` and `updated_at` timestamps to all tables
- Use `nullable=False` for required fields
- Add `index=True` for fields used in WHERE clauses
- Use `unique=True` for fields that must be unique (email, phone)
- Use proper column types (String, Integer, Float, Boolean, Text, DateTime, JSON)

### 2. Column Types Reference

```python
from sqlalchemy import Column, Integer, String, Text, Float, Boolean, DateTime, JSON, Enum
from datetime import datetime
import enum

# String fields (specify max length)
name = Column(String(100), nullable=False)
email = Column(String(200), nullable=False)
phone = Column(String(30), nullable=True)

# Text fields (unlimited length)
description = Column(Text, nullable=True)
notes = Column(Text, nullable=True)

# Numeric fields
price_crore = Column(Float, nullable=False)
bedrooms = Column(Integer, nullable=True)
score = Column(Integer, default=0)

# Boolean fields
is_active = Column(Boolean, default=True)
is_verified = Column(Boolean, default=False)

# DateTime fields
created_at = Column(DateTime, default=datetime.utcnow)
scheduled_at = Column(DateTime, nullable=True)

# JSON fields (for lists, dicts)
images = Column(JSON, default=list)  # ['url1', 'url2']
amenities = Column(JSON, default=list)  # ['pool', 'gym']
metadata = Column(JSON, default=dict)  # {'key': 'value'}

# Enum fields
class LeadStatus(enum.Enum):
    NEW = 'new'
    CONTACTED = 'contacted'
    CLOSED = 'closed'

status = Column(Enum(LeadStatus), default=LeadStatus.NEW)
```

### 3. Relationships

**One-to-Many:**

```python
# Parent model (User)
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    
    # Relationship
    leads = relationship('Lead', back_populates='assigned_agent')

# Child model (Lead)
class Lead(Base):
    __tablename__ = 'leads'
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    
    # Foreign key
    assigned_agent_id = Column(Integer, ForeignKey('users.id'), nullable=True)
    
    # Relationship
    assigned_agent = relationship('User', back_populates='leads')
```

**Many-to-Many:**

```python
# Junction table
from sqlalchemy import Table

lead_property_association = Table(
    'lead_property_favorites',
    Base.metadata,
    Column('lead_id', Integer, ForeignKey('leads.id'), primary_key=True),
    Column('property_id', Integer, ForeignKey('properties.id'), primary_key=True),
    Column('created_at', DateTime, default=datetime.utcnow),
)

# Lead model
class Lead(Base):
    __tablename__ = 'leads'
    id = Column(Integer, primary_key=True)
    
    # Many-to-many relationship
    favorite_properties = relationship(
        'Property',
        secondary=lead_property_association,
        back_populates='favorited_by'
    )

# Property model
class Property(Base):
    __tablename__ = 'properties'
    id = Column(Integer, primary_key=True)
    
    # Many-to-many relationship
    favorited_by = relationship(
        'Lead',
        secondary=lead_property_association,
        back_populates='favorite_properties'
    )
```

### 4. Indexes for Performance

Add indexes to columns used in WHERE, JOIN, or ORDER BY clauses:

```python
class Lead(Base):
    __tablename__ = 'leads'
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(200), nullable=False, unique=True, index=True)
    phone = Column(String(30), nullable=True, index=True)
    status = Column(String(30), default='new', index=True)  # Filtered often
    score = Column(Integer, default=0, index=True)  # Sorted often
    created_at = Column(DateTime, default=datetime.utcnow, index=True)  # Sorted often
```

**Composite indexes** (for queries with multiple WHERE conditions):

```python
from sqlalchemy import Index

class Property(Base):
    __tablename__ = 'properties'
    
    city = Column(String(50))
    price_crore = Column(Float)
    bedrooms = Column(Integer)
    
    # Composite index for common query: WHERE city = ? AND price_crore <= ?
    __table_args__ = (
        Index('idx_city_price', 'city', 'price_crore'),
    )
```

### 5. Soft Deletes

Instead of deleting records, mark them as deleted:

```python
class Lead(Base):
    __tablename__ = 'leads'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    
    # Soft delete fields
    is_deleted = Column(Boolean, default=False, index=True)
    deleted_at = Column(DateTime, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

**Query with soft deletes:**

```python
from sqlalchemy import select

# Only get non-deleted records
query = select(Lead).where(Lead.is_deleted == False)
```

### 6. Alembic Migration Workflow

**Step 1: Create migration**

After adding or modifying models, generate a migration:

```bash
# Auto-generate migration from model changes
uv run alembic revision --autogenerate -m "add_appointments_table"

# This creates: alembic/versions/xxxx_add_appointments_table.py
```

**Step 2: Review migration**

Always review the generated migration before applying:

```python
# alembic/versions/xxxx_add_appointments_table.py
def upgrade():
    op.create_table(
        'appointments',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('lead_name', sa.String(length=100), nullable=False),
        sa.Column('lead_phone', sa.String(length=30), nullable=False),
        sa.Column('property_title', sa.String(length=200), nullable=False),
        sa.Column('preferred_date', sa.String(length=100), nullable=False),
        sa.Column('status', sa.String(length=30), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_appointments_id'), 'appointments', ['id'], unique=False)

def downgrade():
    op.drop_index(op.f('ix_appointments_id'), table_name='appointments')
    op.drop_table('appointments')
```

**Step 3: Apply migration**

```bash
# Apply migration to database
uv run alembic upgrade head

# Check current version
uv run alembic current

# View migration history
uv run alembic history
```

**Step 4: Rollback if needed**

```bash
# Rollback one migration
uv run alembic downgrade -1

# Rollback to specific version
uv run alembic downgrade <revision_id>

# Rollback all migrations
uv run alembic downgrade base
```

### 7. Manual Migrations

Sometimes you need to write migrations manually (data migrations, complex changes):

```bash
# Create empty migration
uv run alembic revision -m "migrate_lead_status_values"
```

```python
# alembic/versions/xxxx_migrate_lead_status_values.py
from alembic import op
import sqlalchemy as sa

def upgrade():
    # Rename 'new' status to 'pending'
    op.execute(
        "UPDATE leads SET status = 'pending' WHERE status = 'new'"
    )
    
    # Add new column with default
    op.add_column('leads', sa.Column('priority', sa.String(20), server_default='normal'))

def downgrade():
    # Reverse the changes
    op.execute(
        "UPDATE leads SET status = 'new' WHERE status = 'pending'"
    )
    op.drop_column('leads', 'priority')
```

### 8. Safe Migration Practices

**Adding nullable columns (safe):**

```python
def upgrade():
    # Safe: new column is nullable
    op.add_column('leads', sa.Column('notes', sa.Text(), nullable=True))
```

**Adding non-nullable columns (requires default):**

```python
def upgrade():
    # Safe: provides default value
    op.add_column('leads', sa.Column('source', sa.String(30), server_default='chatbot', nullable=False))
    
    # Then remove default in next migration if needed
    op.alter_column('leads', 'source', server_default=None)
```

**Renaming columns (requires downtime or careful migration):**

```python
def upgrade():
    # Step 1: Add new column
    op.add_column('leads', sa.Column('phone_number', sa.String(30), nullable=True))
    
    # Step 2: Copy data
    op.execute("UPDATE leads SET phone_number = phone")
    
    # Step 3: Make new column non-nullable
    op.alter_column('leads', 'phone_number', nullable=False)
    
    # Step 4: Drop old column (do this in a separate migration after deploy)
    # op.drop_column('leads', 'phone')

def downgrade():
    op.add_column('leads', sa.Column('phone', sa.String(30), nullable=True))
    op.execute("UPDATE leads SET phone = phone_number")
    op.alter_column('leads', 'phone', nullable=False)
    op.drop_column('leads', 'phone_number')
```

## Model Creation Checklist

When creating a new model, verify:

- [ ] Model inherits from `Base`
- [ ] `__tablename__` is set (plural, lowercase)
- [ ] Primary key `id` is defined with index
- [ ] All required fields have `nullable=False`
- [ ] Timestamps (`created_at`, `updated_at`) are included
- [ ] Foreign keys are properly defined
- [ ] Relationships are bidirectional (both sides defined)
- [ ] Indexes are added for filtered/sorted columns
- [ ] Model is imported in `models/__init__.py`
- [ ] Migration is generated and reviewed
- [ ] Migration is tested on dev database before production

## Testing Your Model

After creating a model, test it:

```python
# Test script: tests/test_models.py
import asyncio
from database import AsyncSessionLocal, engine, Base
from models.example import Example

async def test_example_model():
    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Create record
    async with AsyncSessionLocal() as db:
        example = Example(
            name='Test Example',
            email='test@example.com',
            description='Test description',
        )
        db.add(example)
        await db.commit()
        await db.refresh(example)
        
        print(f'Created: {example.id} - {example.name}')
        assert example.id is not None
        assert example.created_at is not None
    
    # Query record
    async with AsyncSessionLocal() as db:
        from sqlalchemy import select
        result = await db.execute(select(Example).where(Example.email == 'test@example.com'))
        example = result.scalar_one()
        
        print(f'Found: {example.id} - {example.name}')
        assert example.name == 'Test Example'
    
    print('✓ Model test passed')

if __name__ == '__main__':
    asyncio.run(test_example_model())
```

## Common Pitfalls

**Don't:**
- Forget to add indexes on filtered columns (slow queries)
- Use `nullable=False` without providing defaults for existing data
- Skip reviewing auto-generated migrations (they can be wrong)
- Apply migrations directly to production without testing
- Delete columns without a rollback plan
- Use synchronous operations (use async)

**Do:**
- Always include timestamps (created_at, updated_at)
- Add indexes for performance-critical queries
- Test migrations on dev database first
- Write reversible migrations (proper downgrade)
- Use soft deletes for important data
- Document complex migrations

## File Locations

- Models: `backend/models/`
- Migrations: `backend/alembic/versions/`
- Alembic config: `backend/alembic.ini`
- Database setup: `backend/database.py`

## Example: Creating a Reviews Model

```python
# backend/models/review.py
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Review(Base):
    __tablename__ = 'reviews'
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Foreign keys
    property_id = Column(Integer, ForeignKey('properties.id'), nullable=False, index=True)
    lead_id = Column(Integer, ForeignKey('leads.id'), nullable=False, index=True)
    
    # Review content
    rating = Column(Integer, nullable=False)  # 1-5
    title = Column(String(200), nullable=False)
    comment = Column(Text, nullable=True)
    
    # Moderation
    is_approved = Column(Boolean, default=False, index=True)
    is_verified_buyer = Column(Boolean, default=False)
    
    # Relationships
    property = relationship('Property', back_populates='reviews')
    lead = relationship('Lead', back_populates='reviews')
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Constraints
    __table_args__ = (
        # One review per lead per property
        UniqueConstraint('property_id', 'lead_id', name='uq_property_lead_review'),
        # Rating must be 1-5
        CheckConstraint('rating >= 1 AND rating <= 5', name='ck_rating_range'),
    )
```

Update related models:

```python
# backend/models/property.py
class Property(Base):
    # ... existing fields ...
    
    # Add relationship
    reviews = relationship('Review', back_populates='property')

# backend/models/lead.py
class Lead(Base):
    # ... existing fields ...
    
    # Add relationship
    reviews = relationship('Review', back_populates='lead')
```

Generate and apply migration:

```bash
uv run alembic revision --autogenerate -m "add_reviews_table"
uv run alembic upgrade head
```

## Next Steps After Creating a Model

1. **Create the model file** in `backend/models/`
2. **Import in models/__init__.py** so Alembic can detect it
3. **Generate migration** with `alembic revision --autogenerate`
4. **Review migration** file carefully
5. **Test migration** on dev database
6. **Apply migration** with `alembic upgrade head`
7. **Create Pydantic schemas** in `backend/schemas/` for API validation
8. **Create CRUD operations** if needed
9. **Update documentation** with new model

---

Remember: Database migrations are irreversible in production. Always test thoroughly on dev/staging before applying to production. Keep migrations small and focused on one change at a time.
