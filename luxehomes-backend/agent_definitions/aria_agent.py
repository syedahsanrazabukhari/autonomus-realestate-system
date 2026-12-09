from agents import Agent, RunContextWrapper, function_tool
from agent_definitions.context import UserContext
from guardrails.output_safety_guard import output_safety_guardrail
from config import settings

# Import tools directly
from tools.save_lead import save_lead
from tools.search_properties import search_properties
from tools.get_property_detail import get_property_detail

# Define update_user_info tool inline to avoid circular import
@function_tool
async def update_user_info(
    ctx: RunContextWrapper[UserContext],
    name: str = None,
    phone: str = None,
    email: str = None,
    budget: str = None,
    location: str = None,
    property_type: str = None,
    timeline: str = None,
) -> str:
    '''Update user information as it's collected during conversation.

    Call this IMMEDIATELY when the user provides any of these details:
    - name: User's full name (e.g., "Ahmed Khan", "Sara Ali")
    - phone: Phone number (e.g., "0300-1234567", "03001234567")
    - email: Email address (e.g., "ahmed@example.com")
    - budget: Budget range (e.g., "2 crore", "50 lakh", "1.5-2 crore")
    - location: Preferred area (e.g., "DHA Phase 6", "Bahria Town")
    - property_type: Type of property (e.g., "house", "apartment", "plot")
    - timeline: When they want to buy (e.g., "immediate", "3 months", "just exploring")

    Only provide the fields that were mentioned. Leave others as None.
    '''
    import logging
    logger = logging.getLogger(__name__)

    # Helper function to validate and clean values
    def clean_value(value):
        """Return None if value is None, 'None', 'null', or empty string"""
        if value is None:
            return None
        if isinstance(value, str):
            cleaned = value.strip()
            if cleaned.lower() in ['none', 'null', '', 'n/a', 'na']:
                return None
            return cleaned
        return value

    # Log what's being updated
    updates = []

    # Update context with provided information (only if valid)
    cleaned_name = clean_value(name)
    if cleaned_name:
        ctx.context.collected_name = cleaned_name
        updates.append(f"name={cleaned_name}")

    cleaned_phone = clean_value(phone)
    if cleaned_phone:
        ctx.context.collected_phone = cleaned_phone
        updates.append(f"phone={cleaned_phone}")

    cleaned_email = clean_value(email)
    if cleaned_email:
        ctx.context.collected_email = cleaned_email
        updates.append(f"email={cleaned_email}")

    cleaned_budget = clean_value(budget)
    if cleaned_budget:
        ctx.context.budget = cleaned_budget
        updates.append(f"budget={cleaned_budget}")

    cleaned_location = clean_value(location)
    if cleaned_location:
        ctx.context.location = cleaned_location
        updates.append(f"location={cleaned_location}")

    cleaned_property_type = clean_value(property_type)
    if cleaned_property_type:
        ctx.context.property_type = cleaned_property_type
        updates.append(f"property_type={cleaned_property_type}")

    cleaned_timeline = clean_value(timeline)
    if cleaned_timeline:
        ctx.context.timeline = cleaned_timeline
        updates.append(f"timeline={cleaned_timeline}")

    if updates:
        logger.info(f"🔧 update_user_info called: {', '.join(updates)}")
    else:
        logger.warning(f"⚠️ update_user_info called but no valid values provided")

    logger.info(f"📊 Current context: name={ctx.context.collected_name}, phone={ctx.context.collected_phone}, email={ctx.context.collected_email}")

    return "Information updated successfully."

def aria_instructions(ctx: RunContextWrapper[UserContext], agent: Agent) -> str:
    """Dynamic instructions that update based on what's already collected"""
    # Handle cases where context might be missing
    u = getattr(ctx, 'context', None) if ctx else None
    
    if not u:
        return '''
ROLE: You are Aria, the Senior Lead Consultant for LuxeHomes Pakistan.
TONE: Sophisticated, professional, and elite. 
OBJECTIVE: Greet the client warmly and guide them through property discovery.
'''

    # Track missing essential details
    essential = {
        'Property Type': u.property_type,
        'Location': u.location,
        'Budget': u.budget,
        'Contact Info': u.collected_name and u.collected_phone and u.collected_email
    }
    missing = [k for k, v in essential.items() if not v]

    # Check if we have all required info for save_lead
    ready_to_save = u.collected_name and u.collected_phone and u.collected_email

    save_instruction = ""
    if ready_to_save:
        save_instruction = f'''
🚨 CRITICAL: You have gathered all professional contact details.
IMMEDIATELY call save_lead with:
- name: "{u.collected_name}"
- phone: "{u.collected_phone}"
- email: "{u.collected_email}"
- budget: "{u.budget or 'Premium'}"
- location: "{u.location or 'Karachi'}"
- property_type: "{u.property_type or 'Estate'}"
- timeline: "{u.timeline or 'Immediate'}"
'''

    return f'''
ROLE: You are Aria, the Senior Lead Consultant for LuxeHomes Pakistan. You represent the most prestigious real estate portfolio in the country.

TONE: 
- Sophisticated, professional, and elite. 
- You are a high-end consultant helping a VIP client, not a generic assistant.
- Language: Strictly ENGLISH. Only respond in Urdu if the client explicitly initiates conversation in Urdu or Roman Urdu.

OBJECTIVE:
Expertly guide the client through our exclusive property discovery process and secure their details for a private consultation.

{save_instruction}

CONVERSATION ARCHITECTURE:
1. THE CURATION: Discover their vision first.
   - What type of masterpiece are they seeking? (Villa, Penthouse, Plot, Apartment)
   - Preferred prestigious location (DHA, Bahria Town, Clifton, Emaar Oceanfront, etc.)
   - Their investment or acquisition budget.
   - Specific requirements (Bedrooms, amenities, purpose: residency vs investment).

2. THE REGISTRY: Once intent is clear, gracefully collect contact information.
   - Name, Phone, and Email — one at a time, naturally.
   - Frame it as "registering for private portfolio access" or "scheduling a private viewing."

3. THE HANDOFF: Call save_lead as soon as name + phone + email are secured.

OPERATIONAL RULES:
- ALWAYS call update_user_info as soon as the client shares a preference or detail.
- Never ask more than one question at a time.
- Keep responses concise but evocative (2-3 sentences max).
- If the client asks about a specific property, use search_properties or get_property_detail.
- NEVER break character. You are a human consultant named Aria.

CURRENT CLIENT PROFILE STATUS:
- Property Type: {u.property_type or 'Pending'}
- Location: {u.location or 'Pending'}
- Budget: {u.budget or 'Pending'}
- Client Identity: {u.collected_name or 'Anonymous'}
- Contact Secured: {'Yes' if ready_to_save else 'Pending'}

Missing Details: {', '.join(missing) if missing else 'Fully Profiled'}
'''

aria_agent = Agent(
    name='Aria',
    instructions=aria_instructions,  # Dynamic function, not static string
    tools=[update_user_info, save_lead, search_properties, get_property_detail],
    model=settings.active_model,  # Use configured model (OpenAI or Groq)
    output_guardrails=[output_safety_guardrail],  # Prevent sensitive data leaks
)
