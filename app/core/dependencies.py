from typing import Annotated
from fastapi import Depends, Header
from app.core.security import decode_token
from app.core.exceptions import UnauthorizedException
from app.database import get_database
from motor.motor_asyncio import AsyncIOMotorDatabase


async def get_current_user(
    authorization: Annotated[str | None, Header()] = None,
    db: AsyncIOMotorDatabase = Depends(get_database),
) -> dict:
    if not authorization or not authorization.startswith("Bearer "):
        raise UnauthorizedException(detail="Missing or invalid authorization header")
    
    token = authorization.replace("Bearer ", "")
    payload = decode_token(token)
    
    if payload is None:
        raise UnauthorizedException(detail="Invalid or expired token")
    
    user_id: str = payload.get("sub")
    if user_id is None:
        raise UnauthorizedException(detail="Invalid token payload")
    
    user = await db.users.find_one({"_id": user_id})
    if user is None:
        raise UnauthorizedException(detail="User not found")
    
    return user


async def get_current_active_user(
    current_user: dict = Depends(get_current_user),
) -> dict:
    if not current_user.get("is_active", True):
        raise UnauthorizedException(detail="Inactive user")
    return current_user
