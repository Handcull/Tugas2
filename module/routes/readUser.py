# module/routes/readUser.py

from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from module.schema.schemas import UserResponse, ResponseModel
from ..auth import get_current_user_info # <-- Import dependency otorisasi

router = APIRouter()
users: List[UserResponse] = []  # <-- BENAR, baris ini tetap di sini.

# -------------------------------
# READ ALL USERS (ADMIN ONLY)
# -------------------------------
@router.get("/users/", response_model=ResponseModel, status_code=status.HTTP_200_OK)
def read_users(current_user: dict = Depends(get_current_user_info)):
    """
    Mengembalikan semua user yang ada.
    Hanya bisa diakses oleh admin.
    """
    if current_user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to view all users"
        )

    return ResponseModel(
        success=True,
        message=f"Total {len(users)} user(s) found",
        data=users
    )

# -------------------------------
# READ SINGLE USER (ADMIN or SELF)
# -------------------------------
@router.get("/users/{user_id}", response_model=ResponseModel, status_code=status.HTTP_200_OK)
def read_user(user_id: str, current_user: dict = Depends(get_current_user_info)):
    """
    Mengembalikan data user berdasarkan user_id.
    Admin bisa melihat siapa saja, staff hanya bisa melihat data sendiri.
    """
    # Cek otorisasi terlebih dahulu
    is_admin = current_user.get("role") == "admin"
    is_viewing_self = current_user.get("user_id") == user_id
    
    if not (is_admin or is_viewing_self):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to view this profile"
        )
    
    # Setelah otorisasi lolos, baru cari user
    for user in users:
        if user.id == user_id:
            return ResponseModel(
                success=True,
                message="User found",
                data=user
            )
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )