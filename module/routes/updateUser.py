# module/routes/updateUser.py

from fastapi import APIRouter, HTTPException, status, Depends
from module.schema.schemas import UserUpdate, ResponseModel
from datetime import datetime, timezone
from .readUser import users  # <-- FIX 1: Menggunakan list users yang sama
from ..auth import get_current_user_info # <-- FIX 2: Import dependency otorisasi

router = APIRouter()
# 'users = []' sudah dihapus dari sini

@router.put("/users/{user_id}", response_model=ResponseModel, status_code=status.HTTP_200_OK)
def update_user(user_id: str, user_update: UserUpdate, current_user: dict = Depends(get_current_user_info)):
    """
    Update data user berdasarkan user_id.
    Hanya bisa diakses oleh admin.
    """
    # FIX 2: Cek apakah role dari header adalah 'admin'
    if current_user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to perform this action"
        )
    
    for idx, existing_user in enumerate(users):
        if existing_user.id == user_id:
            # Validasi duplikasi username (Logika Anda sudah bagus)
            if user_update.username and any(
                u.username == user_update.username and u.id != user_id for u in users
            ):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username already exists"
                )

            # Validasi duplikasi email (Logika Anda sudah bagus)
            if user_update.email and any(
                u.email == user_update.email and u.id != user_id for u in users
            ):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already exists"
                )

            # Update user
            update_data = user_update.dict(exclude_unset=True)
            updated_user = existing_user.copy(update=update_data)
            updated_user.updated_at = datetime.now(timezone.utc)
            users[idx] = updated_user

            return ResponseModel(
                success=True,
                message="User successfully updated",
                data=updated_user
            )

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )