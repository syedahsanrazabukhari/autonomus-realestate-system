#!/usr/bin/env python3
"""Create admin user for testing"""
import asyncio
from database import AsyncSessionLocal
from models.admin_user import AdminUser
from routers.auth import get_password_hash

async def create_admin():
    async with AsyncSessionLocal() as db:
        # Check if admin exists
        from sqlalchemy import select
        result = await db.execute(
            select(AdminUser).where(AdminUser.username == 'admin')
        )
        existing = result.scalar_one_or_none()

        if existing:
            print("Updating existing admin user password...")
            existing.hashed_password = get_password_hash('admin123')
            await db.commit()
            print("Admin user updated")
        else:
            # Create admin user
            admin = AdminUser(
                username='admin',
                email='admin@luxehomes.pk',
                hashed_password=get_password_hash('admin123'),
                is_active=True
            )
            db.add(admin)
            await db.commit()
            print("Admin user created")

if __name__ == "__main__":
    asyncio.run(create_admin())
