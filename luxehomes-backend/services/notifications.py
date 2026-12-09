from twilio.rest import Client
import resend
from config import settings
from services.lead_scorer import score_label

# Initialize Twilio client
twilio_client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

async def notify_agent_whatsapp(
    name: str,
    phone: str,
    budget: str,
    location: str,
    score: int
) -> None:
    """Send WhatsApp notification to agent about new lead"""
    if settings.DRY_RUN:
        print(f'[DRY RUN] WhatsApp to agent: {name} | {phone} | score {score}')
        return

    try:
        label = score_label(score)
        message = (
            f'🏠 NEW LEAD — LuxeHomes\n\n'
            f'Name: {name}\n'
            f'Phone: {phone}\n'
            f'Budget: {budget}\n'
            f'Area: {location}\n\n'
            f'Score: {score}/100\n{label}'
        )

        twilio_client.messages.create(
            from_=settings.TWILIO_WHATSAPP_FROM,
            to=settings.AGENT_WHATSAPP_NUMBER,
            body=message
        )
    except Exception as e:
        print(f'WhatsApp notification failed: {e}')

async def notify_admin_email(lead) -> None:
    """Send email notification to admin about new lead"""
    if settings.DRY_RUN:
        print(f'[DRY RUN] Email to admin: {lead.name} | score {lead.score}')
        return

    try:
        resend.api_key = settings.RESEND_API_KEY

        label = score_label(lead.score)

        resend.Emails.send({
            'from': settings.FROM_EMAIL,
            'to': settings.ADMIN_EMAIL,
            'subject': f'New Lead: {lead.name} — Score {lead.score}/100',
            'html': f'''
                <h2>🏠 New Lead Captured</h2>
                <p><strong>Name:</strong> {lead.name}</p>
                <p><strong>Phone:</strong> {lead.phone}</p>
                <p><strong>Email:</strong> {lead.email or "Not provided"}</p>
                <p><strong>Budget:</strong> {lead.budget or "Not specified"}</p>
                <p><strong>Location:</strong> {lead.location or "Not specified"}</p>
                <p><strong>Property Type:</strong> {lead.property_type or "Not specified"}</p>
                <p><strong>Timeline:</strong> {lead.timeline or "Not specified"}</p>
                <p><strong>Source:</strong> {lead.source}</p>
                <hr>
                <p><strong>Score:</strong> {lead.score}/100</p>
                <p><strong>Priority:</strong> {label}</p>
            '''
        })
    except Exception as e:
        print(f'Email notification failed: {e}')
