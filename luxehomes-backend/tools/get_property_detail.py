from agents import function_tool
from database import AsyncSessionLocal
from models.property import Property
from sqlalchemy import select

@function_tool
async def get_property_detail(property_id: int) -> str:
    '''Get detailed information about a specific property.

    Args:
        property_id: The database ID of the property.
    '''
    async with AsyncSessionLocal() as db:
        result = await db.execute(
            select(Property).where(Property.id == property_id)
        )
        prop = result.scalar_one_or_none()

    if not prop:
        return f'Property ID {property_id} not found.'

    # Format detailed view
    details = [
        f'**{prop.title}**',
        f'Price: {prop.price_display}',
        f'Location: {prop.city_area}, {prop.city}',
        f'Size: {prop.area_sqft} sqft ({prop.area_marla} marla)',
        f'Bedrooms: {prop.bedrooms} | Bathrooms: {prop.bathrooms}',
        f'Type: {prop.property_type.title()}',
        f'Status: {"✓ Verified" if prop.is_verified else "Pending verification"}',
    ]

    if prop.amenities:
        details.append(f'Amenities: {", ".join(prop.amenities)}')

    if prop.description:
        details.append(f'\n{prop.description}')

    return '\n'.join(details)
