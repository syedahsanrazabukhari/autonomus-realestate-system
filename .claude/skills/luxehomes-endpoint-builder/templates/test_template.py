# Template: Test File for FastAPI Endpoints
# Usage: Copy this template when creating tests for a new router
# Replace: {{resource_name}}, {{ResourceName}}

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

# ============================================================================
# FIXTURES
# ============================================================================

@pytest.fixture
async def sample_{{resource_name}}(db: AsyncSession):
    '''Create a sample {{resource_name}} for testing.'''
    from models.{{resource_name}} import {{ResourceName}}

    item = {{ResourceName}}(
        name='Test {{ResourceName}}',
        email='test@luxehomes.pk',
        description='Test description',
        is_active=True
    )
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@pytest.fixture
async def admin_token():
    '''Get JWT token for admin user.'''
    # TODO: Implement admin login and return token
    return 'test-admin-token'


# ============================================================================
# PUBLIC ENDPOINT TESTS
# ============================================================================

@pytest.mark.asyncio
async def test_list_{{resource_name}}s(client: AsyncClient, sample_{{resource_name}}):
    '''Test GET /{{resource_name}}s - List all {{resource_name}}s.'''
    response = await client.get('/api/{{resource_name}}s')

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]['name'] == 'Test {{ResourceName}}'


@pytest.mark.asyncio
async def test_list_{{resource_name}}s_with_pagination(client: AsyncClient, sample_{{resource_name}}):
    '''Test GET /{{resource_name}}s with pagination parameters.'''
    response = await client.get('/api/{{resource_name}}s?skip=0&limit=10')

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) <= 10


@pytest.mark.asyncio
async def test_get_{{resource_name}}_by_id(client: AsyncClient, sample_{{resource_name}}):
    '''Test GET /{{resource_name}}s/{id} - Get single {{resource_name}}.'''
    response = await client.get(f'/api/{{resource_name}}s/{sample_{{resource_name}}.id}')

    assert response.status_code == 200
    data = response.json()
    assert data['id'] == sample_{{resource_name}}.id
    assert data['name'] == sample_{{resource_name}}.name
    assert data['email'] == sample_{{resource_name}}.email


@pytest.mark.asyncio
async def test_get_{{resource_name}}_not_found(client: AsyncClient):
    '''Test GET /{{resource_name}}s/{id} - 404 for non-existent {{resource_name}}.'''
    response = await client.get('/api/{{resource_name}}s/99999')

    assert response.status_code == 404
    data = response.json()
    assert 'not found' in data['detail'].lower()


# ============================================================================
# PROTECTED ENDPOINT TESTS (Admin Only)
# ============================================================================

@pytest.mark.asyncio
async def test_create_{{resource_name}}_without_auth(client: AsyncClient):
    '''Test POST /admin/{{resource_name}}s - 401 without authentication.'''
    response = await client.post('/api/admin/{{resource_name}}s', json={
        'name': 'New {{ResourceName}}',
        'email': 'new@luxehomes.pk'
    })

    assert response.status_code == 401


@pytest.mark.asyncio
async def test_create_{{resource_name}}_with_auth(client: AsyncClient, admin_token):
    '''Test POST /admin/{{resource_name}}s - Create new {{resource_name}}.'''
    response = await client.post(
        '/api/admin/{{resource_name}}s',
        json={
            'name': 'New {{ResourceName}}',
            'email': 'new@luxehomes.pk',
            'description': 'New description',
            'is_active': True
        },
        headers={'Authorization': f'Bearer {admin_token}'}
    )

    assert response.status_code == 201
    data = response.json()
    assert data['name'] == 'New {{ResourceName}}'
    assert data['email'] == 'new@luxehomes.pk'
    assert 'id' in data
    assert 'created_at' in data


@pytest.mark.asyncio
async def test_create_{{resource_name}}_validation_error(client: AsyncClient, admin_token):
    '''Test POST /admin/{{resource_name}}s - 422 for invalid data.'''
    response = await client.post(
        '/api/admin/{{resource_name}}s',
        json={
            'name': '',  # Invalid: empty name
            'email': 'invalid-email'  # Invalid: not an email
        },
        headers={'Authorization': f'Bearer {admin_token}'}
    )

    assert response.status_code == 422


@pytest.mark.asyncio
async def test_update_{{resource_name}}(client: AsyncClient, sample_{{resource_name}}, admin_token):
    '''Test PATCH /admin/{{resource_name}}s/{id} - Update {{resource_name}}.'''
    response = await client.patch(
        f'/api/admin/{{resource_name}}s/{sample_{{resource_name}}.id}',
        json={
            'name': 'Updated Name',
            'is_active': False
        },
        headers={'Authorization': f'Bearer {admin_token}'}
    )

    assert response.status_code == 200
    data = response.json()
    assert data['name'] == 'Updated Name'
    assert data['is_active'] is False


@pytest.mark.asyncio
async def test_update_{{resource_name}}_not_found(client: AsyncClient, admin_token):
    '''Test PATCH /admin/{{resource_name}}s/{id} - 404 for non-existent {{resource_name}}.'''
    response = await client.patch(
        '/api/admin/{{resource_name}}s/99999',
        json={'name': 'Updated Name'},
        headers={'Authorization': f'Bearer {admin_token}'}
    )

    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_{{resource_name}}(client: AsyncClient, sample_{{resource_name}}, admin_token):
    '''Test DELETE /admin/{{resource_name}}s/{id} - Delete {{resource_name}}.'''
    response = await client.delete(
        f'/api/admin/{{resource_name}}s/{sample_{{resource_name}}.id}',
        headers={'Authorization': f'Bearer {admin_token}'}
    )

    assert response.status_code == 204

    # Verify deletion
    get_response = await client.get(f'/api/{{resource_name}}s/{sample_{{resource_name}}.id}')
    assert get_response.status_code == 404


@pytest.mark.asyncio
async def test_delete_{{resource_name}}_not_found(client: AsyncClient, admin_token):
    '''Test DELETE /admin/{{resource_name}}s/{id} - 404 for non-existent {{resource_name}}.'''
    response = await client.delete(
        '/api/admin/{{resource_name}}s/99999',
        headers={'Authorization': f'Bearer {admin_token}'}
    )

    assert response.status_code == 404


# ============================================================================
# EDGE CASE TESTS
# ============================================================================

@pytest.mark.asyncio
async def test_list_{{resource_name}}s_empty_database(client: AsyncClient):
    '''Test GET /{{resource_name}}s - Empty list when no {{resource_name}}s exist.'''
    # Assuming clean database
    response = await client.get('/api/{{resource_name}}s')

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_list_{{resource_name}}s_max_limit(client: AsyncClient):
    '''Test GET /{{resource_name}}s - Limit is capped at 100.'''
    response = await client.get('/api/{{resource_name}}s?limit=1000')

    assert response.status_code == 200
    data = response.json()
    assert len(data) <= 100


# ============================================================================
# CONFTEST.PY SETUP (Add to your conftest.py)
# ============================================================================

# @pytest.fixture
# async def client():
#     '''Create async HTTP client for testing.'''
#     from main import app
#     async with AsyncClient(app=app, base_url='http://test') as client:
#         yield client
#
# @pytest.fixture
# async def db():
#     '''Create async database session for testing.'''
#     from database import AsyncSessionLocal
#     async with AsyncSessionLocal() as session:
#         yield session
