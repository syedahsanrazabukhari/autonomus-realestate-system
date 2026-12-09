from agents import function_tool

@function_tool(needs_approval=True)
async def schedule_viewing(
    lead_name: str,
    lead_phone: str,
    property_title: str,
    preferred_date: str,
) -> str:
    '''Book a confirmed property viewing. REQUIRES admin approval before executing.

    Args:
        lead_name: Full name of the person who wants to view.
        lead_phone: Their phone number for confirmation call.
        property_title: Name/address of property to view.
        preferred_date: Preferred viewing date e.g. 'Saturday 15 June afternoon'.
    '''
    # This code runs ONLY after admin approves from dashboard
    from database import AsyncSessionLocal
    from models.appointment import Appointment

    async with AsyncSessionLocal() as db:
        appt = Appointment(
            lead_name=lead_name,
            lead_phone=lead_phone,
            property_title=property_title,
            preferred_date=preferred_date,
            status='confirmed'
        )
        db.add(appt)
        await db.commit()

    return f'Viewing confirmed for {lead_name} at {property_title} on {preferred_date}.'
