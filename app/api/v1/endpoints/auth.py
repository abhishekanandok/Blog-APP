import logging
from fastapi import APIRouter, Depends, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime, timezone
from app.database import get_database
from app.schemas.user import UserCreate, UserResponse
from app.schemas.token import Token, LoginRequest
from app.core.security import (
    get_password_hash,
    verify_password,
    create_access_token,
    create_refresh_token,
)
from app.core.exceptions import BadRequestException, UnauthorizedException, ConflictException
from bson import ObjectId

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    print("\n" + "="*50)
    print("🚀 REGISTER ENDPOINT CALLED!")
    print(f"Email: {user_data.email}")
    print(f"Username: {user_data.username}")
    print("="*50 + "\n")
    
    try:
        logger.info(f"📝 Register attempt for email: {user_data.email}")
        
        existing_user = await db.users.find_one({"email": user_data.email})
        if existing_user:
            logger.warning(f"⚠️  Email already registered: {user_data.email}")
            raise ConflictException(detail="Email already registered")
        
        existing_username = await db.users.find_one({"username": user_data.username})
        if existing_username:
            logger.warning(f"⚠️  Username already taken: {user_data.username}")
            raise ConflictException(detail="Username already taken")
        
        user_id = str(ObjectId())
        now = datetime.now(timezone.utc)
        
        user_dict = {
            "_id": user_id,
            "email": user_data.email,
            "username": user_data.username,
            "full_name": user_data.full_name,
            "hashed_password": get_password_hash(user_data.password),
            "is_active": True,
            "is_superuser": False,
            "created_at": now,
            "updated_at": now,
        }
        
        logger.info(f"💾 Inserting user into database: {user_data.username}")
        await db.users.insert_one(user_dict)
        
        logger.info(f"✅ User registered successfully: {user_data.username}")
        return UserResponse(**user_dict)
        
    except Exception as e:
        logger.error(f"❌ Registration error: {type(e).__name__}: {str(e)}", exc_info=True)
        raise


@router.post("/login", response_model=Token)
async def login(
    login_data: LoginRequest,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    user = await db.users.find_one({"email": login_data.email})
    
    if not user or not verify_password(login_data.password, user["hashed_password"]):
        raise UnauthorizedException(detail="Incorrect email or password")
    
    if not user.get("is_active", True):
        raise UnauthorizedException(detail="Inactive user")
    
    access_token = create_access_token(data={"sub": user["_id"]})
    refresh_token = create_refresh_token(data={"sub": user["_id"]})
    
    return Token(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
    )


@router.post("/refresh", response_model=Token)
async def refresh_token(
    refresh_token: str,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    from app.core.security import decode_token
    
    payload = decode_token(refresh_token)
    if payload is None:
        raise UnauthorizedException(detail="Invalid refresh token")
    
    user_id = payload.get("sub")
    if not user_id:
        raise UnauthorizedException(detail="Invalid token payload")
    
    user = await db.users.find_one({"_id": user_id})
    if not user:
        raise UnauthorizedException(detail="User not found")
    
    new_access_token = create_access_token(data={"sub": user_id})
    new_refresh_token = create_refresh_token(data={"sub": user_id})
    
    return Token(
        access_token=new_access_token,
        refresh_token=new_refresh_token,
        token_type="bearer",
    )
