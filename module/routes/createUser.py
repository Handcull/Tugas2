from fastapi import APIRouter, HTTPException, status
from typing import List
from module.schema.schemas import UserCreate, UserResponse, ResponseModel
from datetime import datetime, timezone
import uuid
from .readUser import users

router = APIRouter()



@router.post("/users/", response_model=ResponseModel, status_code=201)
def create_user(user: UserCreate):
    """
    Create a new user.
    Accessible by anyone.
    """

    # Cek apakah username sudah ada
    if any(u.username == user.username for u in users):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )

    # Cek apakah email sudah ada
    if any(u.email == user.email for u in users):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    # Buat user baru
    new_user = UserResponse(
        id=str(uuid.uuid4()),
        username=user.username,
        email=user.email,
        role=user.role,
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc)
    )

    # Simpan user ke list
    users.append(new_user)

    # Return response sesuai ResponseModel
    return ResponseModel(
        success=True,
        message="New user successfully created",
        data=new_user
    )