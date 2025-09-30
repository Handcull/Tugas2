# module/routes/deleteUser.py

from fastapi import APIRouter, HTTPException, status, Depends
from module.schema.schemas import ResponseModel
from .readUser import users  # <-- FIX 1: Menggunakan list users yang sama
from ..auth import get_current_user_info # <-- FIX 2: Import dependency otorisasi

router = APIRouter()
# 'users = []' sudah dihapus dari sini

@router.delete("/users/{user_id}", response_model=ResponseModel, status_code=status.HTTP_200_OK)
def delete_user(user_id: str, current_user: dict = Depends(get_current_user_info)):
    """
    Delete a user by user_id.
    Only accessible by admins.
    """
    # FIX 2: Cek apakah role dari header adalah 'admin'
    if current_user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to perform this action"
        )
    
    for index, user in enumerate(users):
        if user.id == user_id:
            deleted_user = users.pop(index)
            return ResponseModel(
                success=True,
                message=f"User with id {user_id} deleted successfully",
                data=deleted_user
            )

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )