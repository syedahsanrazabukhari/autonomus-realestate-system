"""
Seed script for LuxeHomes database

Run this after setting up PostgreSQL:
1. Create database: createdb luxehomes
2. Run migrations: uv run alembic upgrade head
3. Run this script: uv run python seed_data.py
"""

import asyncio
import os
from sqlalchemy import delete
from sqlalchemy.ext.asyncio import AsyncSession
from database import AsyncSessionLocal, engine, Base
from models.property import Property
from models.admin_user import AdminUser
from routers.auth import get_password_hash

async def seed_properties():
    """Seed exactly 48 Karachi properties to use all 47 images"""
    async with AsyncSessionLocal() as db:
        # Clear existing properties
        await db.execute(delete(Property))
        await db.commit()
        
        properties = []
        
        areas = [
            "DHA Phase 8", "DHA Phase 6", "Clifton Block 4", "Bahria Town Karachi", 
            "Emaar Crescent Bay", "PECHS Block 6", "North Nazimabad Block L", 
            "Gulshan-e-Iqbal Block 13", "Malir Cantt", "KDA Scheme 1", 
            "Garden East", "Gulshan-e-Maymar"
        ]
        
        # We need exactly 48 properties (6 per page x 8 pages)
        # We have 47 images.
        for i in range(1, 49):
            # i = 1 to 48
            area = areas[i % len(areas)]
            
            # Use images 1-47 uniquely. For 48, repeat prop1.
            img_num = i if i <= 47 else 1
            
            # Extension detection logic
            img_path = f"/inventory/prop{img_num}.jpg" # Default
            for ext in ['.jpg', '.jpeg', '.png', '.jfif', '.webp']:
                full_path = os.path.join("luxehomes-frontend", "public", "inventory", f"prop{img_num}{ext}")
                if os.path.exists(full_path):
                    img_path = f"/inventory/prop{img_num}{ext}"
                    break

            # Property type distribution
            if i % 8 == 0: p_type = "Mansion"
            elif i % 5 == 0: p_type = "Penthouse"
            elif i % 4 == 0: p_type = "Villa"
            elif i % 3 == 0: p_type = "Duplex"
            elif i % 2 == 0: p_type = "House"
            else: p_type = "Apartment"

            # Price logic (diversified)
            if p_type == "Mansion": price = round(55.0 + (i * 0.4), 1)
            elif p_type == "Penthouse": price = round(25.0 + (i * 0.3), 1)
            elif p_type == "Villa": price = round(12.0 + (i * 0.2), 1)
            else: price = round(1.5 + (i * 0.25), 1)

            beds = 2 + (i % 6)
            baths = beds + (1 if i % 3 == 0 else 0)
            sqft = 1200 + (i * 300) % 15000

            title_adj = ["Grand", "Boutique", "Majestic", "Elite", "Royal", "Contemporary", "Iconic", "Serene"]
            title = f"{title_adj[i % len(title_adj)]} {beds} Bed {p_type} in {area}"

            properties.append(Property(
                title=title,
                description=f"A state-of-the-art {p_type} offering premium luxury in the prestigious {area}. Features modern architecture, high-end imported fittings, and 24/7 world-class security.",
                price_crore=price,
                price_display=f"{price} Crore" if price >= 1 else f"{int(price*100)} Lakh",
                bedrooms=beds,
                bathrooms=baths,
                area_sqft=sqft,
                area_marla=round(sqft/225, 1),
                city_area=area,
                city="Karachi",
                property_type=p_type.lower(),
                purpose="sale",
                status="available",
                is_featured=i <= 6, # First 6 as featured for homepage
                is_verified=True,
                images=[img_path],
                amenities=["security", "parking", "smart_home", "water_supply", "generator"],
                latitude=24.8 + (i * 0.0004),
                longitude=67.0 + (i * 0.0004)
            ))

        db.add_all(properties)
        await db.commit()
        print(f"[OK] Seeded {len(properties)} properties using all custom images")

async def seed_admin_user():
    """Create default admin user"""
    async with AsyncSessionLocal() as db:
        # Check if admin already exists
        from sqlalchemy import select
        result = await db.execute(
            select(AdminUser).where(AdminUser.username == 'admin')
        )
        existing = result.scalar_one_or_none()

        if existing:
            print("[OK] Admin user already exists")
            return

        admin = AdminUser(
            username="admin",
            email="admin@luxehomes.pk",
            hashed_password=get_password_hash("admin123"),
            full_name="LuxeHomes Admin",
            is_active=True,
            is_superuser=True
        )

        db.add(admin)
        await db.commit()
        print("[OK] Created admin user (username: admin, password: admin123)")

async def main():
    """Run all seed functions"""
    print("Starting database seed...")

    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("[OK] Tables created")

    await seed_admin_user()
    await seed_properties()

    print("\n[SUCCESS] Database seeded successfully!")
    print("\nAdmin credentials:")
    print("  Username: admin")
    print("  Password: admin123")
    print("\nAPI Documentation: http://localhost:8000/docs")

if __name__ == "__main__":
    asyncio.run(main())
