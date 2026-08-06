from fastapi import APIRouter, Depends, Query, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime, timezone
from app.database import get_database
from app.schemas.post import PostCreate, PostUpdate, PostResponse
from app.core.dependencies import get_current_active_user
from app.core.exceptions import NotFoundException, ForbiddenException
from bson import ObjectId

router = APIRouter()


@router.post("/", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def create_post(
    post_data: PostCreate,
    current_user: dict = Depends(get_current_active_user),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    post_id = str(ObjectId())
    now = datetime.now(timezone.utc)
    
    post_dict = {
        "_id": post_id,
        **post_data.model_dump(),
        "author_id": current_user["_id"],
        "author_username": current_user["username"],
        "views": 0,
        "created_at": now,
        "updated_at": now,
    }
    
    await db.posts.insert_one(post_dict)
    
    return PostResponse(**post_dict)


@router.get("/", response_model=list[PostResponse])
async def get_posts(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    published_only: bool = Query(True),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    query = {"is_published": True} if published_only else {}
    
    cursor = db.posts.find(query).sort("created_at", -1).skip(skip).limit(limit)
    posts = await cursor.to_list(length=limit)
    
    return [PostResponse(**post) for post in posts]


@router.get("/{post_id}", response_model=PostResponse)
async def get_post(
    post_id: str,
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    post = await db.posts.find_one({"_id": post_id})
    if not post:
        raise NotFoundException(detail="Post not found")
    
    await db.posts.update_one(
        {"_id": post_id},
        {"$inc": {"views": 1}}
    )
    post["views"] = post.get("views", 0) + 1
    
    return PostResponse(**post)


@router.put("/{post_id}", response_model=PostResponse)
async def update_post(
    post_id: str,
    post_update: PostUpdate,
    current_user: dict = Depends(get_current_active_user),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    post = await db.posts.find_one({"_id": post_id})
    if not post:
        raise NotFoundException(detail="Post not found")
    
    if post["author_id"] != current_user["_id"] and not current_user.get("is_superuser"):
        raise ForbiddenException(detail="Not authorized to update this post")
    
    update_data = post_update.model_dump(exclude_unset=True)
    if not update_data:
        return PostResponse(**post)
    
    update_data["updated_at"] = datetime.now(timezone.utc)
    
    await db.posts.update_one(
        {"_id": post_id},
        {"$set": update_data}
    )
    
    updated_post = await db.posts.find_one({"_id": post_id})
    return PostResponse(**updated_post)


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(
    post_id: str,
    current_user: dict = Depends(get_current_active_user),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    post = await db.posts.find_one({"_id": post_id})
    if not post:
        raise NotFoundException(detail="Post not found")
    
    if post["author_id"] != current_user["_id"] and not current_user.get("is_superuser"):
        raise ForbiddenException(detail="Not authorized to delete this post")
    
    await db.posts.delete_one({"_id": post_id})
    return None


@router.get("/search/", response_model=list[PostResponse])
async def search_posts(
    q: str = Query(..., min_length=1),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: AsyncIOMotorDatabase = Depends(get_database),
):
    query = {
        "is_published": True,
        "$or": [
            {"title": {"$regex": q, "$options": "i"}},
            {"content": {"$regex": q, "$options": "i"}},
            {"tags": {"$regex": q, "$options": "i"}},
        ]
    }
    
    cursor = db.posts.find(query).sort("created_at", -1).skip(skip).limit(limit)
    posts = await cursor.to_list(length=limit)
    
    return [PostResponse(**post) for post in posts]
