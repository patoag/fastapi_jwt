from fastapi import APIRouter, HTTPException, status

from app.api.deps import DB, CurrentUser
from app.core.security import hash_password, verify_password
from app.schemas.user import PasswordChange, UserResponse, UserUpdate
from app.services.user import get_user_by_email, update_user

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: CurrentUser):
    return current_user


@router.patch("/me", response_model=UserResponse)
async def update_me(data: UserUpdate, current_user: CurrentUser, db: DB):
    if data.email and data.email != current_user.email:
        existing = await get_user_by_email(db, data.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="El email ya está en uso",
            )
    updates = data.model_dump(exclude_unset=True)
    if not updates:
        return current_user
    user = await update_user(db, current_user, **updates)
    return user


@router.put("/me/password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(data: PasswordChange, current_user: CurrentUser, db: DB):
    if not verify_password(data.current_password, current_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Contraseña actual incorrecta",
        )
    await update_user(db, current_user, hashed_password=hash_password(data.new_password))
