import pytest
from httpx import AsyncClient

pytestmark = pytest.mark.asyncio


async def test_get_me(auth_client: AsyncClient):
    response = await auth_client.get("/api/users/me")
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["full_name"] == "Test User"


async def test_get_me_unauthorized(client: AsyncClient):
    response = await client.get("/api/users/me")
    assert response.status_code == 403


async def test_update_me(auth_client: AsyncClient):
    response = await auth_client.patch(
        "/api/users/me",
        json={"full_name": "Updated Name"},
    )
    assert response.status_code == 200
    assert response.json()["full_name"] == "Updated Name"


async def test_update_email_conflict(auth_client: AsyncClient, client: AsyncClient):
    await client.post(
        "/api/auth/register",
        json={
            "email": "other@example.com",
            "password": "StrongPass123",
            "full_name": "Other",
        },
    )
    response = await auth_client.patch(
        "/api/users/me",
        json={"email": "other@example.com"},
    )
    assert response.status_code == 409


async def test_change_password(auth_client: AsyncClient):
    response = await auth_client.put(
        "/api/users/me/password",
        json={
            "current_password": "TestPass123",
            "new_password": "NewPass456",
        },
    )
    assert response.status_code == 204


async def test_change_password_wrong_current(auth_client: AsyncClient):
    response = await auth_client.put(
        "/api/users/me/password",
        json={
            "current_password": "WrongPassword",
            "new_password": "NewPass456",
        },
    )
    assert response.status_code == 400
