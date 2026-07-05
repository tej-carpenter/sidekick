import pytest
from httpx import AsyncClient

pytestmark = pytest.mark.asyncio

async def test_signup(async_client: AsyncClient):
    response = await async_client.post(
        "/api/v1/auth/signup",
        json={
            "email": "newuser@nitt.edu",
            "password": "strongpassword123",
            "name": "New User"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

async def test_signup_invalid_domain(async_client: AsyncClient):
    response = await async_client.post(
        "/api/v1/auth/signup",
        json={
            "email": "hacker@evil.com",
            "password": "strongpassword123",
            "name": "Evil User"
        }
    )
    assert response.status_code == 400
    assert "Invalid college email domain" in response.json()["detail"]

async def test_login(async_client: AsyncClient, test_user):
    response = await async_client.post(
        "/api/v1/auth/login",
        data={
            "username": "test@nitt.edu",
            "password": "testpass123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
