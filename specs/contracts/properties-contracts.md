# Properties API Contracts

**Version:** 1.0.0  
**Base URL:** `/api`  
**Authentication:** None (public endpoints)

---

## GET /properties

**Purpose:** Get a paginated list of available properties with optional filters.

### Request

**Endpoint:** `GET /api/properties`

**Query Parameters:**
```
city: string (optional) - Filter by city name
max_price: float (optional) - Maximum price in crore
bedrooms: integer (optional) - Number of bedrooms
property_type: string (optional) - 'apartment', 'house', 'villa', 'plot'
skip: integer (optional, default: 0) - Pagination offset
limit: integer (optional, default: 20, max: 100) - Results per page
```

**Example:**
```
GET /api/properties?city=Karachi&max_price=2.5&bedrooms=3&skip=0&limit=20
```

---

### Response

**Success (200 OK):**
```json
[
  {
    "id": 1,
    "title": "Luxury 3 Bed Apartment in DHA Phase 6",
    "description": "Spacious apartment with modern amenities",
    "price_crore": 2.5,
    "price_display": "2.5 Crore",
    "bedrooms": 3,
    "bathrooms": 3,
    "area_sqft": 1800,
    "area_marla": 4.0,
    "city_area": "DHA Phase 6",
    "city": "Karachi",
    "property_type": "apartment",
    "purpose": "sale",
    "status": "available",
    "is_featured": true,
    "is_verified": true,
    "images": ["https://example.com/img1.jpg", "https://example.com/img2.jpg"],
    "amenities": ["pool", "gym", "parking"],
    "latitude": 24.8607,
    "longitude": 67.0011,
    "created_at": "2026-05-07T00:00:00Z"
  }
]
```

**Empty Result:**
```json
[]
```

---

## GET /properties/{id}

**Purpose:** Get detailed information about a single property.

### Request

**Endpoint:** `GET /api/properties/{id}`

**Path Parameters:**
```
id: integer (required) - Property ID
```

**Example:**
```
GET /api/properties/123
```

---

### Response

**Success (200 OK):**
```json
{
  "id": 123,
  "title": "Luxury 3 Bed Apartment in DHA Phase 6",
  "description": "Spacious apartment with modern amenities. Located in the heart of DHA Phase 6, close to schools, hospitals, and shopping centers.",
  "price_crore": 2.5,
  "price_display": "2.5 Crore",
  "bedrooms": 3,
  "bathrooms": 3,
  "area_sqft": 1800,
  "area_marla": 4.0,
  "city_area": "DHA Phase 6",
  "city": "Karachi",
  "property_type": "apartment",
  "purpose": "sale",
  "status": "available",
  "is_featured": true,
  "is_verified": true,
  "images": [
    "https://example.com/img1.jpg",
    "https://example.com/img2.jpg",
    "https://example.com/img3.jpg"
  ],
  "amenities": ["pool", "gym", "parking", "security", "elevator"],
  "latitude": 24.8607,
  "longitude": 67.0011,
  "created_at": "2026-05-07T00:00:00Z"
}
```

**Not Found (404):**
```json
{
  "detail": "Property 123 not found"
}
```

---

## Frontend Integration

### JavaScript Example

```javascript
// Get properties list
async function getProperties(filters = {}) {
  const params = new URLSearchParams();
  
  if (filters.city) params.append('city', filters.city);
  if (filters.max_price) params.append('max_price', filters.max_price);
  if (filters.bedrooms) params.append('bedrooms', filters.bedrooms);
  if (filters.property_type) params.append('property_type', filters.property_type);
  if (filters.skip) params.append('skip', filters.skip);
  if (filters.limit) params.append('limit', filters.limit);

  const response = await fetch(`/api/properties?${params}`);
  return await response.json();
}

// Get single property
async function getProperty(id) {
  const response = await fetch(`/api/properties/${id}`);
  if (!response.ok) {
    throw new Error(`Property ${id} not found`);
  }
  return await response.json();
}
```

### React Example

```typescript
import { useState, useEffect } from 'react';

interface Property {
  id: number;
  title: string;
  price_display: string;
  bedrooms: number;
  bathrooms: number;
  area_sqft: number;
  city_area: string;
  images: string[];
  // ... other fields
}

function PropertyList() {
  const [properties, setProperties] = useState<Property[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchProperties() {
      const response = await fetch('/api/properties?limit=20');
      const data = await response.json();
      setProperties(data);
      setLoading(false);
    }
    fetchProperties();
  }, []);

  if (loading) return <div>Loading...</div>;

  return (
    <div className="grid grid-cols-3 gap-4">
      {properties.map(property => (
        <PropertyCard key={property.id} property={property} />
      ))}
    </div>
  );
}
```

---

## Testing

### cURL Examples

**Get all properties:**
```bash
curl http://localhost:8000/api/properties
```

**Get properties with filters:**
```bash
curl "http://localhost:8000/api/properties?city=Karachi&max_price=3&bedrooms=3"
```

**Get single property:**
```bash
curl http://localhost:8000/api/properties/123
```

---

## Performance

**Expected Response Time:**
- List endpoint: < 1 second (p95)
- Detail endpoint: < 500ms (p95)

**Pagination:**
- Default limit: 20
- Maximum limit: 100
- Use skip/limit for pagination

---

**Last Updated:** 2026-05-07  
**Owner:** Backend Team (Hamza)  
**Consumers:** Frontend Team (Friend 2), Agents Team (Friend 1)
