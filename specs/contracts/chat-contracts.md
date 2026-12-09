# Chat API Contracts

**Version:** 1.0.0  
**Base URL:** `/api`  
**Authentication:** None (public endpoint)

---

## POST /chat

**Purpose:** Send a message to the AI chatbot and receive a response.

### Request

**Endpoint:** `POST /api/chat`

**Headers:**
```
Content-Type: application/json
```

**Body:**
```json
{
  "message": "string (required, 1-2000 chars)",
  "session_id": "string (required, UUID format)",
  "referrer": "string (optional, URL)",
  "viewed_ids": "array<integer> (optional, property IDs)"
}
```

**Example:**
```json
{
  "message": "I want to buy a house in DHA",
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "referrer": "/properties/123",
  "viewed_ids": [123, 456, 789]
}
```

**Validation Rules:**
- `message`: Required, min 1 char, max 2000 chars
- `session_id`: Required, must be valid UUID
- `referrer`: Optional, must be valid URL if provided
- `viewed_ids`: Optional, must be array of integers

---

### Response

**Success (200 OK):**
```json
{
  "reply": "string (AI response)",
  "session_id": "string (same as request)",
  "lead_captured": "boolean (optional, true if lead was saved)"
}
```

**Example:**
```json
{
  "reply": "Great! I can help you find a house in DHA. What's your budget?",
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "lead_captured": false
}
```

**Example (Lead Captured):**
```json
{
  "reply": "Thank you Ahmed! Our agent will call you at 0300-1234567 within 24 hours.",
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "lead_captured": true
}
```

---

### Error Responses

**400 Bad Request:**
```json
{
  "detail": "Validation error message"
}
```

**Example:**
```json
{
  "detail": [
    {
      "loc": ["body", "message"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

**429 Too Many Requests:**
```json
{
  "detail": "Rate limit exceeded. Please try again later."
}
```

**500 Internal Server Error:**
```json
{
  "detail": "An error occurred processing your request"
}
```

---

## Conversation Flow Examples

### Example 1: Lead Capture Flow

**Request 1:**
```json
{
  "message": "Hi, I want to buy a house",
  "session_id": "abc-123"
}
```

**Response 1:**
```json
{
  "reply": "Assalam o Alaikum! I'm Aria from LuxeHomes. I'd be happy to help you find a house. What's your budget?",
  "session_id": "abc-123"
}
```

**Request 2:**
```json
{
  "message": "2 crore",
  "session_id": "abc-123"
}
```

**Response 2:**
```json
{
  "reply": "Great! Which area are you interested in?",
  "session_id": "abc-123"
}
```

**Request 3:**
```json
{
  "message": "DHA Phase 6",
  "session_id": "abc-123"
}
```

**Response 3:**
```json
{
  "reply": "Perfect! May I have your name?",
  "session_id": "abc-123"
}
```

**Request 4:**
```json
{
  "message": "Ahmed Khan",
  "session_id": "abc-123"
}
```

**Response 4:**
```json
{
  "reply": "Nice to meet you, Ahmed! What's your phone number?",
  "session_id": "abc-123"
}
```

**Request 5:**
```json
{
  "message": "0300-1234567",
  "session_id": "abc-123"
}
```

**Response 5:**
```json
{
  "reply": "Thank you! And your email address?",
  "session_id": "abc-123"
}
```

**Request 6:**
```json
{
  "message": "ahmed@example.com",
  "session_id": "abc-123"
}
```

**Response 6:**
```json
{
  "reply": "Thank you Ahmed! Our agent will call you at 0300-1234567 within 24 hours to discuss properties in DHA Phase 6 within your 2 crore budget.",
  "session_id": "abc-123",
  "lead_captured": true
}
```

---

### Example 2: Off-Topic Message (Guardrail)

**Request:**
```json
{
  "message": "What is the capital of France?",
  "session_id": "xyz-789"
}
```

**Response:**
```json
{
  "reply": "I specialize in real estate! Ask me about properties, buying, or investing.",
  "session_id": "xyz-789"
}
```

---

### Example 3: Bilingual (Urdu)

**Request:**
```json
{
  "message": "Mujhe ghar chahiye",
  "session_id": "urdu-123"
}
```

**Response:**
```json
{
  "reply": "Assalam o Alaikum! Main Aria hoon LuxeHomes se. Aap ki budget kya hai?",
  "session_id": "urdu-123"
}
```

---

## Integration Notes

### Frontend Integration

**JavaScript Example:**
```javascript
async function sendMessage(message, sessionId) {
  const response = await fetch('http://localhost:8000/api/chat', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      message: message,
      session_id: sessionId,
      referrer: window.location.pathname,
      viewed_ids: getViewedPropertyIds(), // Your function
    }),
  });

  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }

  const data = await response.json();
  return data;
}
```

**React Example:**
```typescript
import { useState } from 'react';

interface ChatResponse {
  reply: string;
  session_id: string;
  lead_captured?: boolean;
}

function ChatWidget() {
  const [sessionId] = useState(() => crypto.randomUUID());
  const [messages, setMessages] = useState<Array<{role: 'user' | 'bot', text: string}>>([]);

  const sendMessage = async (text: string) => {
    // Add user message
    setMessages(prev => [...prev, { role: 'user', text }]);

    // Send to API
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: text,
        session_id: sessionId,
      }),
    });

    const data: ChatResponse = await response.json();

    // Add bot response
    setMessages(prev => [...prev, { role: 'bot', text: data.reply }]);

    // Handle lead captured
    if (data.lead_captured) {
      console.log('Lead captured!');
      // Show success message, confetti, etc.
    }
  };

  return (
    // Your chat UI here
  );
}
```

---

## Testing

### cURL Examples

**Basic message:**
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "I want to buy a house",
    "session_id": "test-123"
  }'
```

**With all optional fields:**
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Show me properties in DHA",
    "session_id": "test-456",
    "referrer": "/properties",
    "viewed_ids": [1, 2, 3]
  }'
```

---

## Performance

**Expected Response Time:**
- p50: < 2 seconds
- p95: < 3 seconds
- p99: < 5 seconds

**Rate Limits:**
- 20 requests per minute per session_id
- 429 status code returned if exceeded

---

## Session Management

**Session ID:**
- Generated by frontend (UUID v4)
- Persists conversation context
- Stored in browser (localStorage or cookie)
- Never expires (conversation can resume anytime)

**Example:**
```javascript
// Generate once per user
let sessionId = localStorage.getItem('chat_session_id');
if (!sessionId) {
  sessionId = crypto.randomUUID();
  localStorage.setItem('chat_session_id', sessionId);
}
```

---

## Security

**Input Validation:**
- Message length limited to 2000 chars
- Session ID must be valid UUID
- Rate limiting enforced

**Output Safety:**
- Guardrails prevent off-topic responses
- No PII from other users exposed
- No internal system information exposed

---

**Last Updated:** 2026-05-07  
**Owner:** Backend Team (Hamza)  
**Consumers:** Frontend Team (Friend 2)
