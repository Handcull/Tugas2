# module/auth.py

from fastapi import Header, HTTPException, status
from typing import Optional

def get_current_user_info(
    x_user_id: Optional[str] = Header(None), 
    x_user_role: Optional[str] = Header(None)
):
    if not x_user_id or not x_user_role:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="X-User-ID and X-User-Role headers are required"
        )
    if x_user_role not in ["admin", "staff"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid role"
        )
    return {"user_id": x_user_id, "role": x_user_role}