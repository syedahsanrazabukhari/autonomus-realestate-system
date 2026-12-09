# Admin API Contracts

**Version:** 1.0.0  
**Base URL:** `/api/admin`  
**Authentication:** JWT Bearer token (required for all endpoints)

---

## GET /admin/leads

**Purpose:** Get all leads with optional filters and pagination.

### Request

**Endpoint:** `GET /api/admin/leads`

**Headers:**
```
Authorization: Bearer {access_token}
```

**Query Parameters:**
```
status: string (optional) - Filter by status ('new', 'contacted', 'closed_won', 'closed_lost', 'unsubscribed')
min_score: integer (optional) - Minimum lead score (0-100)
skip: integer (optional, default: 0) - Pagination offset
limit: integer (optional, default: 50, max: 100) - Results per page
```

**Example:**
```
GET /api/admin/leads?status=new&min_score=75&skip=0&limit=50
```

---

### Response

**Success (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Ahmed Khan",
    "email": "ahmed@example.com",
    "phone": "0300-1234567",
    "budget": "2 crore",
    "location": "DHA Phase 6",
    "property_type": "apartment",
    "timeline": "immediate",
    "source": "chatbot",
    "status": "new",
    "score": 85,
    "notes": null,
    "session_id": "abc-123",
    "created_at": "2026-05-07T10:30:00Z",
    "updated_at": "2026-05-07T10:30:00Z"
  }
]
```

**Unauthorized (401):**
```json
{
  "detail": "Could not validate credentials"
}
```

---

## PATCH /admin/leads/{id}

**Purpose:** Update lead status or notes.

### Request

**Endpoint:** `PATCH /api/admin/leads/{id}`

**Headers:**
```
Authorization: Bearer {access_token}
Content-Type: application/json
```

**Path Parameters:**
```
id: integer (required) - Lead ID
```

**Body:**
```json
{
  "status": "string (optional)",
  "notes": "string (optional)"
}
```

**Example:**
```json
{
  "status": "contacted",
  "notes": "Called customer, scheduled viewing for Saturday"
}
```

---

### Response

**Success (200 OK):**
```json
{
  "id": 1,
  "name": "Ahmed Khan",
  "email": "ahmed@example.com",
  "phone": "0300-1234567",
  "budget": "2 crore",
  "location": "DHA Phase 6",
  "property_type": "apartment",
  "timeline": "immediate",
  "source": "chatbot",
  "status": "contacted",
  "score": 85,
  "notes": "Called customer, scheduled viewing for Saturday",
  "session_id": "abc-123",
  "created_at": "2026-05-07T10:30:00Z",
  "updated_at": "2026-05-07T11:00:00Z"
}
```

**Not Found (404):**
```json
{
  "detail": "Lead 999 not found"
}
```

---

## GET /admin/analytics

**Purpose:** Get dashboard analytics and statistics.

### Request

**Endpoint:** `GET /api/admin/analytics`

**Headers:**
```
Authorization: Bearer {access_token}
```

---

### Response

**Success (200 OK):**
```json
{
  "total_leads": 150,
  "new_leads": 45,
  "contacted": 80,
  "closed": 25,
  "avg_score": 62.5
}
```

---

## POST /admin/leads/{id}/approve

**Purpose:** Approve a viewing request (Human-in-the-Loop).

### Request

**Endpoint:** `POST /api/admin/leads/{id}/approve`

**Headers:**
```
Authorization: Bearer {access_token}
```

**Path Parameters:**
```
id: integer (required) - Lead ID
```

---

### Response

**Success (200 OK):**
```json
{
  "message": "Viewing approved",
  "lead_id": 1
}
```

**Not Found (404):**
```json
{
  "detail": "Lead 999 not found"
}
```

---

## GET /admin/pending-approvals

**Purpose:** Get all pending viewing requests that need approval.

### Request

**Endpoint:** `GET /admin/pending-approvals`

**Headers:**
```
Authorization: Bearer {access_token}
```

---

### Response

**Success (200 OK):**
```json
[
  {
    "id": 1,
    "lead_name": "Ahmed Khan",
    "lead_phone": "0300-1234567",
    "property_title": "Luxury Apartment in DHA",
    "preferred_date": "Saturday afternoon",
    "status": "pending",
    "created_at": "2026-05-07T10:30:00Z"
  }
]
```

---

## Frontend Integration

### React Example with Auth

```typescript
import { useAuth } from './AuthContext';

interface Lead {
  id: number;
  name: string;
  email: string;
  phone: string;
  budget: string;
  location: string;
  status: string;
  score: number;
  created_at: string;
}

function LeadsList() {
  const { token } = useAuth();
  const [leads, setLeads] = useState<Lead[]>([]);

  useEffect(() => {
    async function fetchLeads() {
      const response = await fetch('/api/admin/leads', {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      });

      if (!response.ok) {
        throw new Error('Failed to fetch leads');
      }

      const data = await response.json();
      setLeads(data);
    }

    fetchLeads();
  }, [token]);

  return (
    <div>
      {leads.map(lead => (
        <LeadCard key={lead.id} lead={lead} />
      ))}
    </div>
  );
}

// Update lead status
async function updateLeadStatus(leadId: number, status: string, token: string) {
  const response = await fetch(`/api/admin/leads/${leadId}`, {
    method: 'PATCH',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ status }),
  });

  if (!response.ok) {
    throw new Error('Failed to update lead');
  }

  return await response.json();
}
```

---

## Testing

### cURL Examples

**Get all leads:**
```bash
TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

curl http://localhost:8000/api/admin/leads \
  -H "Authorization: Bearer $TOKEN"
```

**Get hot leads (score >= 75):**
```bash
curl "http://localhost:8000/api/admin/leads?min_score=75" \
  -H "Authorization: Bearer $TOKEN"
```

**Update lead status:**
```bash
curl -X PATCH http://localhost:8000/api/admin/leads/1 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "contacted",
    "notes": "Called customer"
  }'
```

**Get analytics:**
```bash
curl http://localhost:8000/api/admin/analytics \
  -H "Authorization: Bearer $TOKEN"
```

---

## Performance

**Expected Response Time:**
- List endpoint: < 2 seconds (p95)
- Update endpoint: < 1 second (p95)
- Analytics endpoint: < 2 seconds (p95)

---

## Security

**Authorization:**
- All endpoints require valid JWT token
- Token must not be expired
- Admin user must be active

**Rate Limiting:**
- Same as other endpoints (20 req/min per session)

---

**Last Updated:** 2026-05-07  
**Owner:** Backend Team (Hamza)  
**Consumers:** Frontend Team (Friend 2)
