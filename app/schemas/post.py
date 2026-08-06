from pydantic import BaseModel, Field
from datetime import datetime


class PostBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)
    excerpt: str | None = Field(None, max_length=500)
    tags: list[str] = []
    is_published: bool = False


class PostCreate(PostBase):
    pass


class PostUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    content: str | None = Field(None, min_length=1)
    excerpt: str | None = Field(None, max_length=500)
    tags: list[str] | None = None
    is_published: bool | None = None


class PostResponse(PostBase):
    id: str = Field(..., alias="_id")
    author_id: str
    author_username: str | None = None
    created_at: datetime
    updated_at: datetime
    views: int = 0

    model_config = {
        "populate_by_name": True,
        "json_schema_extra": {
            "example": {
                "_id": "507f1f77bcf86cd799439011",
                "title": "My First Blog Post",
                "content": "This is the content of my first blog post...",
                "excerpt": "A brief summary of the post",
                "tags": ["python", "fastapi", "mongodb"],
                "is_published": True,
                "author_id": "507f1f77bcf86cd799439012",
                "author_username": "johndoe",
                "views": 42,
                "created_at": "2024-01-01T00:00:00Z",
                "updated_at": "2024-01-01T00:00:00Z",
            }
        },
    }
