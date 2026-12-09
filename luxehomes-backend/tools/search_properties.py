from agents import function_tool
from database import AsyncSessionLocal
from models.property import Property
from sqlalchemy import select, and_

@function_tool
async def search_properties(
    location: str,
    max_budget_crore: float,
    bedrooms: int = 0,
    property_type: str = 'any',
) -> str:
    '''Search available properties matching user preferences.

    Args:
        location: Area name e.g. 'DHA', 'Bahria Town', 'Clifton', 'Gulshan'.
        max_budget_crore: Maximum budget in crore PKR e.g. 2.5.
        bedrooms: Number of bedrooms. 0 means any.
        property_type: 'apartment', 'house', 'villa', 'plot', or 'any'.
    '''
    async with AsyncSessionLocal() as db:
        query = select(Property).where(
            and_(
                Property.city_area.ilike(f'%{location}%'),
                Property.price_crore <= max_budget_crore,
                Property.status == 'available',
            )
        )

        if bedrooms > 0:
            query = query.where(Property.bedrooms == bedrooms)
        if property_type != 'any':
            query = query.where(Property.property_type == property_type)

        # Limit to 3 for conversational flow
        query = query.limit(3)
        result = await db.execute(query)
        props = result.scalars().all()

    if not props:
        return f'No properties found in {location} under {max_budget_crore} crore. Try nearby areas or adjusting your budget.'

    # Format results for conversation
    lines = []
    for p in props:
        verified = ' ✓ VERIFIED' if p.is_verified else ''
        lines.append(
            f'• {p.title}{verified}\n'
            f'  {p.price_display} | {p.bedrooms} bed | {p.area_sqft} sqft | {p.city_area}'
        )

    return 'Here are matching properties:\n\n' + '\n\n'.join(lines)
