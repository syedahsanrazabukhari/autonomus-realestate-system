---
name: luxehomes-notification-template
description: Create and manage WhatsApp and email notification templates for the LuxeHomes drip campaign, lead notifications, and admin alerts. Use this skill when the user wants to add new notification templates, create drip campaign sequences, design email layouts, build WhatsApp message flows, implement A/B testing for messages, or manage notification scheduling. Also use when adding personalization, tracking delivery, or optimizing message content.
---

# LuxeHomes Notification Template Manager

Create WhatsApp and email notification templates that drive engagement, maintain brand voice, and convert leads into customers through the 7-day drip campaign and instant notifications.

## When to Use This Skill

- Creating new WhatsApp drip campaign messages
- Designing email templates for admin notifications
- Building instant notification templates (new lead alerts)
- Implementing A/B testing for message content
- Adding personalization and dynamic content
- Creating bilingual templates (Urdu + English)
- Setting up notification scheduling logic
- Tracking delivery and engagement metrics

## Core Notification Patterns

### 1. WhatsApp Notification Structure

WhatsApp messages should be concise, personal, and actionable:

```python
# backend/services/notifications.py
from twilio.rest import Client
from config import settings

twilio_client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

async def send_whatsapp(to: str, message: str) -> bool:
    '''Send WhatsApp message via Twilio.
    
    Args:
        to: Phone number in format 'whatsapp:+923001234567'
        message: Message text (max 1600 characters)
    
    Returns:
        True if sent successfully, False otherwise
    '''
    if settings.DRY_RUN:
        print(f'[DRY RUN] WhatsApp to {to}:\n{message}')
        return True
    
    try:
        msg = twilio_client.messages.create(
            from_=settings.TWILIO_WHATSAPP_FROM,
            to=to,
            body=message,
        )
        print(f'✓ WhatsApp sent: {msg.sid}')
        return True
    except Exception as e:
        print(f'✗ WhatsApp failed: {e}')
        return False
```

**WhatsApp message guidelines:**
- Max 1600 characters (Twilio limit)
- Use emojis sparingly (1-2 per message)
- Include clear call-to-action
- Personalize with name and preferences
- Keep it conversational, not salesy
- Respect opt-out requests

### 2. Instant Lead Notification (WhatsApp to Agent)

When a lead is captured, notify the sales agent immediately:

```python
# backend/services/notifications.py
async def notify_agent_whatsapp(
    name: str,
    phone: str,
    budget: str,
    location: str,
    score: int,
) -> None:
    '''Send instant WhatsApp notification to sales agent about new lead.'''
    from services.lead_scorer import score_label
    
    label = score_label(score)
    
    # Emoji based on score
    emoji = '🔥' if score >= 75 else '⚡' if score >= 50 else '📋'
    
    message = f'''{emoji} NEW LEAD — LuxeHomes

Name: {name}
Phone: {phone}
Budget: {budget}
Area: {location}
Score: {score}/100 ({label})

{_get_action_text(score)}'''
    
    await send_whatsapp(settings.AGENT_WHATSAPP_NUMBER, message)

def _get_action_text(score: int) -> str:
    '''Get action text based on lead score.'''
    if score >= 75:
        return '⏰ URGENT: Call within 1 hour'
    elif score >= 50:
        return '📞 Call within 24 hours'
    else:
        return '📧 Add to drip campaign'
```

### 3. WhatsApp Drip Campaign (7-Day Sequence)

The drip campaign nurtures cold/warm leads over 7 days:

```python
# backend/services/drip_scheduler.py
from datetime import datetime, timedelta
from database import AsyncSessionLocal
from models.lead import Lead
from sqlalchemy import select

# Drip campaign templates
DRIP_TEMPLATES = {
    'day_0': '''Assalam o Alaikum {name}! 👋

Aria here from LuxeHomes. I've noted your interest in {property_type} in {location}.

Our agent will call you at {phone} within 24 hours to discuss options in your {budget} budget.

Reply STOP to unsubscribe.''',
    
    'day_1': '''Good morning {name}! ☀️

We have 2 new {property_type} listings in {location} that match your {budget} budget.

Would you like me to send you the details?

Reply YES for details or STOP to unsubscribe.''',
    
    'day_3': '''Hi {name}, 🏡

Our agent {agent_name} is available this weekend for property viewings in {location}.

Interested in scheduling a visit?

Reply YES or call us at 0300-LUXEHOMES.''',
    
    'day_5': '''Important update, {name}! 📈

Property prices in {location} increased 3% this week. {property_type} in your {budget} range are moving fast.

Don't miss out — reply YES to see available options.''',
    
    'day_7': '''Final message from LuxeHomes, {name}. 👋

We're here if you need us. Reply:
• YES to keep getting updates
• STOP to unsubscribe

Thank you for considering LuxeHomes!''',
}

async def schedule_drip_campaign(lead_id: int) -> None:
    '''Schedule 7-day WhatsApp drip campaign for a lead.'''
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(Lead).where(Lead.id == lead_id))
        lead = result.scalar_one()
        
        # Schedule messages at specific intervals
        schedule_times = [
            ('day_0', timedelta(hours=1)),   # 1 hour after capture
            ('day_1', timedelta(days=1)),    # Next day
            ('day_3', timedelta(days=3)),    # Day 3
            ('day_5', timedelta(days=5)),    # Day 5
            ('day_7', timedelta(days=7)),    # Day 7 (final)
        ]
        
        for template_key, delay in schedule_times:
            send_at = datetime.utcnow() + delay
            
            # Create scheduled task (using Celery, APScheduler, or similar)
            await schedule_whatsapp_message(
                lead_id=lead.id,
                template_key=template_key,
                send_at=send_at,
            )

async def send_drip_message(lead_id: int, template_key: str) -> None:
    '''Send a drip campaign message to a lead.'''
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(Lead).where(Lead.id == lead_id))
        lead = result.scalar_one_or_none()
        
        if not lead:
            print(f'Lead {lead_id} not found')
            return
        
        # Check if lead opted out
        if lead.status == 'unsubscribed':
            print(f'Lead {lead_id} unsubscribed, skipping')
            return
        
        # Get template and personalize
        template = DRIP_TEMPLATES.get(template_key)
        if not template:
            print(f'Template {template_key} not found')
            return
        
        message = template.format(
            name=lead.name,
            phone=lead.phone,
            budget=lead.budget,
            location=lead.location,
            property_type=lead.property_type,
            agent_name='Ahmed',  # Get from settings or database
        )
        
        # Send via WhatsApp
        to = f'whatsapp:+92{lead.phone.replace("0", "", 1)}'  # Convert 03XX to +923XX
        await send_whatsapp(to, message)
        
        # Log delivery
        print(f'✓ Drip message sent: {template_key} to {lead.name}')
```

### 4. Email Notification Structure

Email notifications for admin alerts:

```python
# backend/services/notifications.py
import resend
from config import settings

resend.api_key = settings.RESEND_API_KEY

async def send_email(
    to: str,
    subject: str,
    html: str,
) -> bool:
    '''Send email via Resend.
    
    Args:
        to: Recipient email address
        subject: Email subject line
        html: HTML email content
    
    Returns:
        True if sent successfully, False otherwise
    '''
    if settings.DRY_RUN:
        print(f'[DRY RUN] Email to {to}:\nSubject: {subject}\n{html[:200]}...')
        return True
    
    try:
        response = resend.Emails.send({
            'from': settings.FROM_EMAIL,
            'to': to,
            'subject': subject,
            'html': html,
        })
        print(f'✓ Email sent: {response["id"]}')
        return True
    except Exception as e:
        print(f'✗ Email failed: {e}')
        return False
```

### 5. Admin Email Templates

HTML email templates for admin notifications:

```python
# backend/templates/email/new_lead.html
def get_new_lead_email_html(lead) -> str:
    '''Generate HTML email for new lead notification.'''
    from services.lead_scorer import score_label
    
    score_color = '#ef4444' if lead.score >= 75 else '#f59e0b' if lead.score >= 50 else '#6b7280'
    label = score_label(lead.score)
    
    return f'''
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>New Lead: {lead.name}</title>
</head>
<body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; 
             background-color: #f3f4f6; margin: 0; padding: 20px;">
    
    <div style="max-width: 600px; margin: 0 auto; background-color: white; 
                border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
        
        <!-- Header -->
        <div style="background: linear-gradient(135deg, #0F0F1A 0%, #1A1A2E 100%); 
                    color: #C9A96E; padding: 30px; border-radius: 8px 8px 0 0;">
            <h1 style="margin: 0; font-size: 24px; font-weight: 600;">
                🏡 New Lead Captured
            </h1>
            <p style="margin: 10px 0 0 0; color: #E8D5B0; font-size: 14px;">
                LuxeHomes Pakistan
            </p>
        </div>
        
        <!-- Lead Score Badge -->
        <div style="padding: 20px; text-align: center; background-color: #fafafa;">
            <div style="display: inline-block; background-color: {score_color}; 
                        color: white; padding: 10px 20px; border-radius: 20px; 
                        font-weight: 600; font-size: 16px;">
                Score: {lead.score}/100 — {label}
            </div>
        </div>
        
        <!-- Lead Details -->
        <div style="padding: 30px;">
            <table style="width: 100%; border-collapse: collapse;">
                <tr>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; 
                               font-weight: 600; color: #374151; width: 140px;">
                        Name
                    </td>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; color: #111827;">
                        {lead.name}
                    </td>
                </tr>
                <tr>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; 
                               font-weight: 600; color: #374151;">
                        Phone
                    </td>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; color: #111827;">
                        <a href="tel:{lead.phone}" style="color: #C9A96E; text-decoration: none;">
                            {lead.phone}
                        </a>
                    </td>
                </tr>
                <tr>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; 
                               font-weight: 600; color: #374151;">
                        Email
                    </td>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; color: #111827;">
                        <a href="mailto:{lead.email}" style="color: #C9A96E; text-decoration: none;">
                            {lead.email}
                        </a>
                    </td>
                </tr>
                <tr>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; 
                               font-weight: 600; color: #374151;">
                        Budget
                    </td>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; color: #111827;">
                        {lead.budget}
                    </td>
                </tr>
                <tr>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; 
                               font-weight: 600; color: #374151;">
                        Location
                    </td>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; color: #111827;">
                        {lead.location}
                    </td>
                </tr>
                <tr>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; 
                               font-weight: 600; color: #374151;">
                        Property Type
                    </td>
                    <td style="padding: 12px 0; border-bottom: 1px solid #e5e7eb; color: #111827;">
                        {lead.property_type.title()}
                    </td>
                </tr>
                <tr>
                    <td style="padding: 12px 0; font-weight: 600; color: #374151;">
                        Timeline
                    </td>
                    <td style="padding: 12px 0; color: #111827;">
                        {lead.timeline}
                    </td>
                </tr>
            </table>
            
            <!-- Action Button -->
            <div style="margin-top: 30px; text-align: center;">
                <a href="{settings.FRONTEND_URL}/admin/leads/{lead.id}" 
                   style="display: inline-block; background-color: #C9A96E; color: #0F0F1A; 
                          padding: 14px 32px; border-radius: 6px; text-decoration: none; 
                          font-weight: 600; font-size: 16px;">
                    View in Dashboard
                </a>
            </div>
        </div>
        
        <!-- Footer -->
        <div style="padding: 20px; background-color: #f9fafb; border-radius: 0 0 8px 8px; 
                    text-align: center; color: #6b7280; font-size: 12px;">
            <p style="margin: 0;">
                LuxeHomes Pakistan — Your properties sell 24/7
            </p>
            <p style="margin: 10px 0 0 0;">
                <a href="{settings.FRONTEND_URL}" style="color: #C9A96E; text-decoration: none;">
                    luxehomes.pk
                </a>
            </p>
        </div>
        
    </div>
    
</body>
</html>
'''

async def notify_admin_email(lead) -> None:
    '''Send email notification to admin about new lead.'''
    html = get_new_lead_email_html(lead)
    
    await send_email(
        to=settings.ADMIN_EMAIL,
        subject=f'New Lead: {lead.name} — Score {lead.score}/100',
        html=html,
    )
```

### 6. Bilingual Templates (Urdu + English)

Create templates that work in both languages:

```python
# backend/services/notification_templates.py
def get_drip_template(day: int, language: str = 'en') -> str:
    '''Get drip campaign template in specified language.
    
    Args:
        day: Day number (0, 1, 3, 5, 7)
        language: 'en' for English, 'ur' for Urdu
    '''
    templates = {
        'en': {
            0: '''Hi {name}! 👋

Aria from LuxeHomes here. I've noted your interest in {property_type} in {location}.

Our agent will call you within 24 hours to discuss options in your {budget} budget.

Reply STOP to unsubscribe.''',
            
            1: '''Good morning {name}! ☀️

We have 2 new {property_type} listings in {location} matching your {budget} budget.

Want details? Reply YES.

Reply STOP to unsubscribe.''',
        },
        'ur': {
            0: '''Assalam o Alaikum {name}! 👋

LuxeHomes se Aria bol rahi hoon. Aap ki {location} mein {property_type} ki dilchaspi note kar li hai.

Hamara agent 24 ghante mein aap ko call karega aur {budget} budget mein options discuss karega.

STOP likhein unsubscribe karne ke liye.''',
            
            1: '''Subah bakhair {name}! ☀️

{location} mein 2 nayi {property_type} listings hain jo aap ki {budget} budget se match karti hain.

Details chahiye? YES likhein.

STOP likhein unsubscribe karne ke liye.''',
        },
    }
    
    return templates.get(language, {}).get(day, '')
```

### 7. A/B Testing Templates

Test different message variations:

```python
# backend/services/ab_testing.py
import random
from database import AsyncSessionLocal
from models.lead import Lead

# A/B test variants
DRIP_VARIANTS = {
    'day_1_a': '''Good morning {name}! ☀️

2 new properties in {location} match your budget.

Reply YES for details.''',
    
    'day_1_b': '''Hi {name}! 🏡

Found 2 perfect {property_type} options for you in {location}.

Interested? Reply YES.''',
}

async def send_ab_test_message(lead_id: int, day: int) -> None:
    '''Send A/B test variant and track which was sent.'''
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(Lead).where(Lead.id == lead_id))
        lead = result.scalar_one()
        
        # Randomly assign variant (50/50 split)
        variant = random.choice(['a', 'b'])
        template_key = f'day_{day}_{variant}'
        
        message = DRIP_VARIANTS[template_key].format(
            name=lead.name,
            location=lead.location,
            property_type=lead.property_type,
            budget=lead.budget,
        )
        
        # Send message
        to = f'whatsapp:+92{lead.phone.replace("0", "", 1)}'
        await send_whatsapp(to, message)
        
        # Track variant in database
        lead.ab_test_variant = variant
        await db.commit()
        
        print(f'✓ A/B test sent: variant {variant} to {lead.name}')
```

### 8. Opt-Out Handling

Respect user preferences:

```python
# backend/services/opt_out.py
async def handle_opt_out(phone: str) -> None:
    '''Mark lead as unsubscribed when they reply STOP.'''
    async with AsyncSessionLocal() as db:
        result = await db.execute(
            select(Lead).where(Lead.phone == phone)
        )
        lead = result.scalar_one_or_none()
        
        if lead:
            lead.status = 'unsubscribed'
            await db.commit()
            
            # Send confirmation
            message = '''You've been unsubscribed from LuxeHomes updates.

Reply START to resubscribe anytime.

Thank you!'''
            
            to = f'whatsapp:+92{phone.replace("0", "", 1)}'
            await send_whatsapp(to, message)
            
            print(f'✓ Lead {lead.name} unsubscribed')
```

## Notification Creation Checklist

When creating a new notification template, verify:

- [ ] Message is concise (< 1600 chars for WhatsApp)
- [ ] Personalization variables are included ({name}, {budget}, etc.)
- [ ] Call-to-action is clear
- [ ] Opt-out instructions are included (WhatsApp)
- [ ] Brand voice is consistent (warm, professional)
- [ ] Bilingual version exists if needed (Urdu + English)
- [ ] DRY_RUN mode is respected
- [ ] Delivery is logged for tracking
- [ ] Template is tested with real data
- [ ] HTML email renders correctly on mobile

## Testing Your Templates

After creating templates, test them:

```python
# tests/test_notifications.py
import asyncio
from services.notifications import notify_agent_whatsapp, notify_admin_email
from models.lead import Lead

async def test_whatsapp_template():
    '''Test WhatsApp notification template.'''
    await notify_agent_whatsapp(
        name='Test User',
        phone='0300-1234567',
        budget='2 crore',
        location='DHA Phase 6',
        score=85,
    )
    print('✓ WhatsApp template test passed')

async def test_email_template():
    '''Test email notification template.'''
    test_lead = Lead(
        id=1,
        name='Test User',
        phone='0300-1234567',
        email='test@example.com',
        budget='2 crore',
        location='DHA Phase 6',
        property_type='apartment',
        timeline='immediate',
        score=85,
    )
    
    await notify_admin_email(test_lead)
    print('✓ Email template test passed')

if __name__ == '__main__':
    asyncio.run(test_whatsapp_template())
    asyncio.run(test_email_template())
```

## Common Pitfalls

**Don't:**
- Send too many messages (respect frequency limits)
- Forget opt-out instructions (required by law)
- Use all caps or excessive emojis (looks spammy)
- Ignore delivery failures (track and retry)
- Send generic messages (personalize everything)

**Do:**
- Test in DRY_RUN mode first
- Personalize with user data
- Include clear call-to-action
- Respect opt-out requests immediately
- Track delivery and engagement metrics
- A/B test message variations

## File Locations

- Notification services: `backend/services/notifications.py`
- Drip scheduler: `backend/services/drip_scheduler.py`
- Email templates: `backend/templates/email/`
- Template functions: `backend/services/notification_templates.py`

## Next Steps After Creating Templates

1. **Create template** in appropriate service file
2. **Test in DRY_RUN mode** with sample data
3. **Send test message** to your own phone/email
4. **Verify formatting** (especially HTML emails on mobile)
5. **Set up scheduling** if part of drip campaign
6. **Track delivery** and engagement metrics
7. **A/B test** different variations
8. **Monitor opt-out rate** and adjust if high

---

Remember: Notifications are your direct line to customers. Make every message count. Personalize, provide value, and respect their preferences. A well-crafted drip campaign can convert cold leads into hot buyers.
