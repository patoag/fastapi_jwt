import pytest
from httpx import AsyncClient

pytestmark = pytest.mark.asyncio


async def test_register(client: AsyncClient):
    response = await client.post(
        "/api/auth/register",
        json={
            "email": "new@example.com",
            "password": "StrongPass123",
            "full_name": "New User",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "new@example.com"
    assert data["full_name"] == "New User"
    assert "hashed_password" not in data


async def test_register_duplicate_email(client: AsyncClient):
    payload = {
        "email": "dup@example.com",
        "password": "StrongPass123",
        "full_name": "User",
    }
    await client.post("/api/auth/register", json=payload)
    response = await client.post("/api/auth/register", json=payload)
    assert response.status_code == 409


async def test_login(client: AsyncClient):
    await client.post(
        "/api/auth/register",
        json={
            "email": "login@example.com",
            "password": "StrongPass123",
            "full_name": "Login User",
        },
    )
    response = await client.post(
        "/api/auth/login",
        json={"email": "login@example.com", "password": "StrongPass123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


async def test_login_wrong_password(client: AsyncClient):
    await client.post(
        "/api/auth/register",
        json={
            "email": "wrong@example.com",
            "password": "StrongPass123",
            "full_name": "User",
        },
    )
    response = await client.post(
        "/api/auth/login",
        json={"email": "wrong@example.com", "password": "WrongPass"},
    )
    assert response.status_code == 401


async def test_refresh_token(client: AsyncClient):
    await client.post(
        "/api/auth/register",
        json={
            "email": "refresh@example.com",
            "password": "StrongPass123",
            "full_name": "Refresh User",
        },
    )
    login_response = await client.post(
        "/api/auth/login",
        json={"email": "refresh@example.com", "password": "StrongPass123"},
    )
    refresh_token = login_response.json()["refresh_token"]

    response = await client.post(
        "/api/auth/refresh",
        json={"refresh_token": refresh_token},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


async def test_refresh_with_invalid_token(client: AsyncClient):
    response = await client.post(
        "/api/auth/refresh",
        json={"refresh_token": "invalid-token"},
    )
    assert response.status_code == 401
