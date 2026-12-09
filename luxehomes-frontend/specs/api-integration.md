# API Integration

## Base URL
NEXT_PUBLIC_API_URL

## HTTP Client
Axios

## Public APIs
GET /api/properties
GET /api/properties/:id
POST /api/chat

## Admin APIs
GET /api/admin/leads
PATCH /api/admin/leads/:id
GET /api/admin/analytics

## WebSocket
/ws/voice/:session_id

## Error Handling
- toast notifications
- retry strategy
- graceful fallback