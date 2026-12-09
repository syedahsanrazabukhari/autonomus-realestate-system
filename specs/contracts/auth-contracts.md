# Authentication API Contracts

**Version:** 1.0.0  
**Base URL:** `/api/auth`  
**Authentication:** JWT Bearer token (except login/register)

---

## POST /auth/login

**Purpose:** Authenticate admin user and receive JWT token.

### Request

**Endpoint:** `POST /api/auth/login`

**Headers:**
```
Content-Type: application/json
```

**Body:**
```json
{
  "email": "string (required, email format)",
  "password": "string (required)"
}
```

**Example:**
```json
{
  "email": "admin@luxehomes.pk",
  "password": "secure_password_123"
}
```

---

### Response

**Success (200 OK):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 3600,
  "admin": {
    "id": 1,
    "email": "admin@luxehomes.pk",
    "name": "Admin User",
    "role": "admin"
  }
}
```

**Unauthorized (401):**
```json
{
  "detail": "Incorrect email or password"
}
```

**Forbidden (403):**
```json
{
  "detail": "Admin account is inactive"
}
```

---

## POST /auth/register

**Purpose:** Register a new admin user (should be protected in production).

### Request

**Endpoint:** `POST /api/auth/register`

**Headers:**
```
Content-Type: application/json
```

**Body:**
```json
{
  "email": "string (required, email format)",
  "password": "string (required, min 8 chars)",
  "name": "string (required)",
  "role": "string (optional, default: 'admin')"
}
```

**Example:**
```json
{
  "email": "newadmin@luxehomes.pk",
  "password": "secure_password_123",
  "name": "New Admin",
  "role": "admin"
}
```

---

### Response

**Success (201 Created):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 3600,
  "admin": {
    "id": 2,
    "email": "newadmin@luxehomes.pk",
    "name": "New Admin",
    "role": "admin"
  }
}
```

**Bad Request (400):**
```json
{
  "detail": "Email already registered"
}
```

**Validation Error (422):**
```json
{
  "detail": [
    {
      "loc": ["body", "password"],
      "msg": "ensure this value has at least 8 characters",
      "type": "value_error.any_str.min_length"
    }
  ]
}
```

---

## GET /auth/me

**Purpose:** Get current authenticated admin user information.

### Request

**Endpoint:** `GET /api/auth/me`

**Headers:**
```
Authorization: Bearer {access_token}
```

**Example:**
```
GET /api/auth/me
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

### Response

**Success (200 OK):**
```json
{
  "id": 1,
  "email": "admin@luxehomes.pk",
  "name": "Admin User",
  "role": "admin",
  "is_active": true,
  "created_at": "2026-01-01T00:00:00Z",
  "last_login": "2026-05-07T10:30:00Z"
}
```

**Unauthorized (401):**
```json
{
  "detail": "Could not validate credentials"
}
```

---

## POST /auth/change-password

**Purpose:** Change password for current authenticated admin.

### Request

**Endpoint:** `POST /api/auth/change-password`

**Headers:**
```
Authorization: Bearer {access_token}
Content-Type: application/json
```

**Body:**
```json
{
  "current_password": "string (required)",
  "new_password": "string (required, min 8 chars)"
}
```

**Example:**
```json
{
  "current_password": "old_password_123",
  "new_password": "new_secure_password_456"
}
```

---

### Response

**Success (200 OK):**
```json
{
  "message": "Password changed successfully"
}
```

**Bad Request (400):**
```json
{
  "detail": "Current password is incorrect"
}
```

```json
{
  "detail": "New password must be different from current password"
}
```

```json
{
  "detail": "New password must be at least 8 characters"
}
```

**Unauthorized (401):**
```json
{
  "detail": "Could not validate credentials"
}
```

---

## POST /auth/logout

**Purpose:** Logout (client-side token deletion, server doesn't track).

### Request

**Endpoint:** `POST /api/auth/logout`

**Headers:**
```
Authorization: Bearer {access_token}
```

---

### Response

**Success (200 OK):**
```json
{
  "message": "Logged out successfully"
}
```

**Note:** JWT tokens are stateless, so logout is primarily client-side (delete token from storage). This endpoint is provided for consistency.

---

## Frontend Integration

### JavaScript Example

```javascript
// Login
async function login(email, password) {
  const response = await fetch('/api/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  });

  if (!response.ok) {
    throw new Error('Login failed');
  }

  const data = await response.json();
  
  // Store token
  localStorage.setItem('access_token', data.access_token);
  localStorage.setItem('admin', JSON.stringify(data.admin));
  
  return data;
}

// Get current user
async function getCurrentUser() {
  const token = localStorage.getItem('access_token');
  
  const response = await fetch('/api/auth/me', {
    headers: {
      'Authorization': `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    // Token expired or invalid
    localStorage.removeItem('access_token');
    localStorage.removeItem('admin');
    throw new Error('Unauthorized');
  }

  return await response.json();
}

// Logout
function logout() {
  localStorage.removeItem('access_token');
  localStorage.removeItem('admin');
  window.location.href = '/login';
}
```

### React Example with Context

```typescript
import { createContext, useContext, useState, useEffect } from 'react';

interface Admin {
  id: number;
  email: string;
  name: string;
  role: string;
}

interface AuthContextType {
  admin: Admin | null;
  token: string | null;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  isAuthenticated: boolean;
}

const AuthContext = createContext<AuthContextType | null>(null);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [admin, setAdmin] = useState<Admin | null>(null);
  const [token, setToken] = useState<string | null>(null);

  useEffect(() => {
    // Load from localStorage on mount
    const storedToken = localStorage.getItem('access_token');
    const storedAdmin = localStorage.getItem('admin');
    
    if (storedToken && storedAdmin) {
      setToken(storedToken);
      setAdmin(JSON.parse(storedAdmin));
    }
  }, []);

  const login = async (email: string, password: string) => {
    const response = await fetch('/api/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password }),
    });

    if (!response.ok) {
      throw new Error('Login failed');
    }

    const data = await response.json();
    
    setToken(data.access_token);
    setAdmin(data.admin);
    
    localStorage.setItem('access_token', data.access_token);
    localStorage.setItem('admin', JSON.stringify(data.admin));
  };

  const logout = () => {
    setToken(null);
    setAdmin(null);
    localStorage.removeItem('access_token');
    localStorage.removeItem('admin');
  };

  return (
    <AuthContext.Provider value={{
      admin,
      token,
      login,
      logout,
      isAuthenticated: !!token,
    }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
}
```

### Protected Route Example

```typescript
import { Navigate } from 'react-router-dom';
import { useAuth } from './AuthContext';

function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { isAuthenticated } = useAuth();

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return <>{children}</>;
}

// Usage
<Route path="/admin" element={
  <ProtectedRoute>
    <AdminDashboard />
  </ProtectedRoute>
} />
```

---

## Testing

### cURL Examples

**Login:**
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@luxehomes.pk",
    "password": "admin123"
  }'
```

**Get current user:**
```bash
TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

curl http://localhost:8000/api/auth/me \
  -H "Authorization: Bearer $TOKEN"
```

**Change password:**
```bash
curl -X POST http://localhost:8000/api/auth/change-password \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "current_password": "old_password",
    "new_password": "new_password"
  }'
```

---

## Security

### JWT Token

**Format:** Bearer token in Authorization header

**Expiration:** 60 minutes

**Payload:**
```json
{
  "sub": 1,  // Admin user ID
  "exp": 1683456789  // Expiration timestamp
}
```

**Algorithm:** HS256 (HMAC with SHA-256)

### Password Requirements

- Minimum 8 characters
- Hashed with bcrypt (cost factor 12)
- Never stored in plaintext
- Never returned in API responses

### Token Storage

**Frontend:**
- Store in localStorage or secure cookie
- Include in Authorization header for protected requests
- Delete on logout

**Backend:**
- Stateless (no server-side session storage)
- Validated on every protected request
- Cannot be revoked (until expiration)

---

## Error Handling

### Common Errors

**401 Unauthorized:**
- Invalid credentials
- Token expired
- Token invalid
- No token provided

**403 Forbidden:**
- Account inactive
- Insufficient permissions

**400 Bad Request:**
- Email already registered
- Password too weak
- Current password incorrect

---

**Last Updated:** 2026-05-07  
**Owner:** Backend Team (Hamza)  
**Consumers:** Frontend Team (Friend 2)
