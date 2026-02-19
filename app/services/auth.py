from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password, verify_password
from app.models.user import User
from app.services.user import get_user_by_email


async def authenticate_user(
    db: AsyncSession, email: str, password: str
) -> User | None:
    user = await get_user_by_email(db, email)
    if not user or not verify_password(password, user.hashed_password):
        return None
    if not user.is_active:
        return None
    return user


async def register_user(
    db: AsyncSession, email: str, password: str, full_name: str
) -> User:
    from app.services.user import create_user

    hashed = hash_password(password)
    return await create_user(db, email=email, hashed_password=hashed, full_name=full_name)
