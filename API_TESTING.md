# API Testing Guide

## 🚀 Quick Start

Your FastAPI Blog API is running at: **http://127.0.0.1:8000**

- **Swagger UI (Interactive)**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## 📝 API Endpoints

### Health Check
```bash
GET http://127.0.0.1:8000/
GET http://127.0.0.1:8000/health
```

### Authentication

#### Register a New User
```bash
POST http://127.0.0.1:8000/api/v1/auth/register
Content-Type: application/json

{
  "email": "john@example.com",
  "username": "johndoe",
  "full_name": "John Doe",
  "password": "password123"
}
```

#### Login
```bash
POST http://127.0.0.1:8000/api/v1/auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "password123"
}

# Response:
{
  "access_token": "eyJhbGc...",
  "refresh_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

#### Refresh Token
```bash
POST http://127.0.0.1:8000/api/v1/auth/refresh?refresh_token=YOUR_REFRESH_TOKEN
```

### Users

#### Get Current User
```bash
GET http://127.0.0.1:8000/api/v1/users/me
Authorization: Bearer YOUR_ACCESS_TOKEN
```

#### Update Current User
```bash
PUT http://127.0.0.1:8000/api/v1/users/me
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "full_name": "John Updated Doe"
}
```

#### Get User by ID
```bash
GET http://127.0.0.1:8000/api/v1/users/{user_id}
```

### Blog Posts

#### Create a Post (Protected)
```bash
POST http://127.0.0.1:8000/api/v1/posts/
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "title": "My First Blog Post",
  "content": "This is the content of my first blog post using FastAPI and MongoDB!",
  "excerpt": "A brief summary",
  "tags": ["python", "fastapi", "mongodb"],
  "is_published": true
}
```

#### Get All Posts
```bash
GET http://127.0.0.1:8000/api/v1/posts/?skip=0&limit=10&published_only=true
```

#### Get Single Post
```bash
GET http://127.0.0.1:8000/api/v1/posts/{post_id}
```

#### Update Post (Protected - Author Only)
```bash
PUT http://127.0.0.1:8000/api/v1/posts/{post_id}
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "title": "Updated Title",
  "is_published": true
}
```

#### Delete Post (Protected - Author Only)
```bash
DELETE http://127.0.0.1:8000/api/v1/posts/{post_id}
Authorization: Bearer YOUR_ACCESS_TOKEN
```

#### Search Posts
```bash
GET http://127.0.0.1:8000/api/v1/posts/search/?q=python&skip=0&limit=10
```

## 🧪 Testing with Swagger UI

1. Open http://127.0.0.1:8000/docs
2. Click on any endpoint to expand it
3. Click "Try it out"
4. Fill in the parameters
5. Click "Execute"

### To Test Protected Endpoints:
1. First, register a user using `/api/v1/auth/register`
2. Login using `/api/v1/auth/login` to get your access token
3. Click the "Authorize" button at the top right
4. Enter: `Bearer YOUR_ACCESS_TOKEN`
5. Click "Authorize"
6. Now you can test protected endpoints!

## 📊 Example Workflow

```bash
# 1. Register
POST /api/v1/auth/register
{
  "email": "test@example.com",
  "username": "testuser",
  "password": "test123456"
}

# 2. Login (save the access_token)
POST /api/v1/auth/login
{
  "email": "test@example.com",
  "password": "test123456"
}

# 3. Create a post (use the token)
POST /api/v1/posts/
Authorization: Bearer eyJhbGc...
{
  "title": "Learning FastAPI",
  "content": "FastAPI is amazing!",
  "is_published": true
}

# 4. Get all posts
GET /api/v1/posts/

# 5. Get my profile
GET /api/v1/users/me
Authorization: Bearer eyJhbGc...
```

## 🔧 MongoDB Connection

Make sure MongoDB is running on `mongodb://localhost:27017`

If using MongoDB Atlas, update your `.env` file:
```env
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
```

## 🎯 Features Implemented

✅ User Registration & Login
✅ JWT Authentication (Access + Refresh tokens)
✅ Password Hashing (bcrypt)
✅ Protected Routes
✅ Blog Post CRUD
✅ Pagination
✅ Search Functionality
✅ Author-only Edit/Delete
✅ Auto-generated Swagger Documentation
✅ MongoDB Integration
✅ CORS Configuration
✅ Environment-based Settings
