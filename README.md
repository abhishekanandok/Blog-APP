
# FastAPI Blog Backend

## 🎯 Project Overview
A production-ready blog backend API built with **FastAPI** and **MongoDB Atlas**, featuring JWT authentication, CRUD operations for blog posts, and comprehensive API documentation.

**Tech Stack:**
- **FastAPI** - Modern Python web framework
- **MongoDB Atlas** - Cloud NoSQL database
- **Motor** - Async MongoDB driver
- **Python 3.14** - Latest Python version
- **uv** - Fast Python package manager
- **JWT** - Token-based authentication
- **PBKDF2-SHA256** - Secure password hashing

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- MongoDB Atlas account (free tier) OR local MongoDB
- Git

### 1. Install uv (Python Package Manager)

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Clone the Repository
```bash
git clone <your-repo-url>
cd "Blog APP"
```

### 3. Install Dependencies
```bash
uv sync
```

This will:
- Create a virtual environment in `.venv`
- Install all dependencies from `pyproject.toml`
- Generate `uv.lock` for reproducible builds

### 4. Configure Environment Variables

Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

Edit `.env` and update these values:

```env
# MongoDB Atlas Connection (replace with your credentials)
MONGODB_URL=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
DATABASE_NAME=blog_db

# Security (generate a secure key for production)
SECRET_KEY=your-secret-key-change-this-in-production

# CORS (add your frontend URL)
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8080
```

**To get MongoDB Atlas URL:**
1. Sign up at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas/register)
2. Create a free cluster
3. Get connection string from "Connect" → "Connect your application"
4. Replace `<password>` with your database user password

### 5. Run the Development Server

**Option 1: Using uv (Recommended)**
```bash
uv run uvicorn app.main:app --reload --reload-dir app --host 0.0.0.0 --port 8000
```

**Option 2: Using FastAPI CLI**
```bash
uv run fastapi dev app/main.py
```

The server will start at:
- **API**: http://127.0.0.1:8000
- **Swagger Docs**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## 📁 Project Structure

```
Blog APP/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/
│   │       │   ├── auth.py      # Authentication endpoints
│   │       │   ├── users.py     # User management
│   │       │   └── posts.py     # Blog CRUD operations
│   │       └── router.py        # API router aggregation
│   ├── core/
│   │   ├── config.py            # Settings management
│   │   ├── security.py          # JWT & password hashing
│   │   ├── dependencies.py      # FastAPI dependencies
│   │   └── exceptions.py        # Custom exceptions
│   ├── middleware/
│   │   ├── logging.py           # Request logging
│   │   └── error_handler.py     # Global error handling
│   ├── schemas/
│   │   ├── user.py              # User Pydantic models
│   │   ├── post.py              # Post Pydantic models
│   │   └── token.py             # Token models
│   ├── database.py              # MongoDB connection
│   └── main.py                  # FastAPI app entry point
├── .env                         # Environment variables (not in git)
├── .env.example                 # Environment template
├── .gitignore                   # Git ignore rules
├── pyproject.toml               # Project dependencies
└── README.md                    # This file
```

## 🔑 API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get JWT tokens
- `POST /api/v1/auth/refresh` - Refresh access token

### Users
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update current user profile

### Posts
- `GET /api/v1/posts/` - List all posts (with pagination)
- `GET /api/v1/posts/{id}` - Get single post
- `POST /api/v1/posts/` - Create new post (auth required)
- `PUT /api/v1/posts/{id}` - Update post (author only)
- `DELETE /api/v1/posts/{id}` - Delete post (author only)
- `GET /api/v1/posts/search/?q=query` - Search posts

## 🧪 Testing the API

### Using Swagger UI (Recommended)
1. Open http://127.0.0.1:8000/docs
2. Click "Try it out" on any endpoint
3. Fill in the parameters
4. Click "Execute"

### Using curl

**Register a user:**
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "testuser",
    "password": "password123"
  }'
```

**Login:**
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

**Create a post (with JWT token):**
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/posts/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "title": "My First Post",
    "content": "This is the content of my first blog post!",
    "tags": ["python", "fastapi"],
    "is_published": true
  }'
```

## 🛠️ Development

### Add New Dependencies
```bash
uv add package-name
```

### Update Dependencies
```bash
uv sync --upgrade
```

### Run with Auto-reload (Development)
```bash
uv run uvicorn app.main:app --reload --reload-dir app
```

**Note:** Use `--reload-dir app` to avoid watching `.venv` folder, which prevents unnecessary reloads.

## 🐛 Troubleshooting

### Windows Security Blocking Python DLLs
If you get "Part of this app has been blocked" notification:
- Open Windows Security → Virus & threat protection → Protection history
- Find the blocked file and click "Allow"
- Or use the built-in `hashlib` implementation (already configured)

### MongoDB Connection Issues
- Verify your MongoDB Atlas IP whitelist includes your current IP
- Check that the connection string has `?retryWrites=true&w=majority` at the end
- Ensure your database user has read/write permissions

### Port Already in Use
```bash
# Windows: Find and kill process on port 8000
Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess | Stop-Process -Force
```

## 📚 Additional Documentation

- [API Testing Guide](./API_TESTING.md) - Detailed API testing examples
- [MongoDB Setup](./MONGODB_SETUP.md) - MongoDB installation and configuration

## 🔒 Security Notes

- **Never commit `.env`** file to version control
- Change `SECRET_KEY` in production (use `openssl rand -hex 32`)
- Use strong passwords for MongoDB users
- Enable MongoDB Atlas IP whitelist in production
- Use HTTPS in production
- Implement rate limiting for production

## 📄 License

This project is for educational purposes.

```
blog-api/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Application entry point
│   ├── config.py               # Configuration management
│   ├── database.py             # MongoDB connection
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── endpoints/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── auth.py
│   │   │   │   ├── posts.py
│   │   │   │   ├── users.py
│   │   │   │   └── comments.py
│   │   │   └── router.py
│   │
│   ├── models/                 # MongoDB models (ODM)
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── post.py
│   │   └── comment.py
│   │
│   ├── schemas/                # Pydantic schemas (validation)
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── post.py
│   │   ├── comment.py
│   │   └── token.py
│   │
│   ├── services/               # Business logic
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── post_service.py
│   │   └── user_service.py
│   │
│   ├── core/                   # Core utilities
│   │   ├── __init__.py
│   │   ├── security.py         # JWT, password hashing
│   │   ├── dependencies.py     # Dependency injection
│   │   └── exceptions.py       # Custom exceptions
│   │
│   └── middleware/
│       ├── __init__.py
│       ├── error_handler.py
│       └── logging.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_posts.py
│
├── .env.example
├── .env
├── .gitignore
├── pyproject.toml              # Project dependencies (like package.json)
├── uv.lock                     # Lock file (like package-lock.json)
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## 🔧 Technology Stack

### Core
- **FastAPI** - Modern, fast web framework (like Express but with auto-validation)
- **Motor** - Async MongoDB driver (like Mongoose)
- **Pydantic** - Data validation (built into FastAPI)
- **Python 3.10+** - Latest Python features

### Authentication & Security
- **python-jose** - JWT token handling
- **passlib** - Password hashing
- **python-multipart** - File uploads

### Development
- **uvicorn** - ASGI server (like nodemon)
- **pytest** - Testing framework
- **black** - Code formatter
- **flake8** - Linter

### Optional
- **redis** - Caching
- **celery** - Background tasks
- **sentry-sdk** - Error tracking

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- MongoDB (local or Atlas)
- uv (recommended by FastAPI)

### Installation Steps

1. **Install uv** (if not already installed)
```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux/Mac
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. **Initialize Project with uv**
```bash
# Create project (--bare for no sample files)
uv init blog-api --bare
cd blog-api

# Add FastAPI with all standard dependencies (uvicorn, pydantic, etc.)
uv add "fastapi[standard]"
```

3. **Add Additional Dependencies**
```bash
# MongoDB async driver
uv add motor

# Settings management
uv add pydantic-settings

# JWT and security
uv add "python-jose[cryptography]" "passlib[bcrypt]"

# File uploads
uv add python-multipart

# Development dependencies
uv add --dev pytest pytest-asyncio httpx
```

4. **Create Project Structure**
```bash
# Create app directory and subdirectories
mkdir -p app/api/v1/endpoints app/models app/schemas app/services app/core app/middleware tests

# Create __init__.py files
touch app/__init__.py app/api/__init__.py app/api/v1/__init__.py
```

5. **Environment Configuration**
```bash
cp .env.example .env
# Edit .env with your configuration
```

6. **Run Development Server**
```bash
# FastAPI CLI (recommended - auto-reload enabled)
fastapi dev app/main.py

# Or with uvicorn directly
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

7. **Access API Documentation**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

**Note:** `uv` automatically creates:
- `.venv/` - Virtual environment (auto-activated with `uv run`)
- `pyproject.toml` - Dependencies (like `package.json`)
- `uv.lock` - Lock file (like `package-lock.json`)

## 📝 Key Concepts for Express.js Developers

| Express.js | FastAPI | Notes |
|------------|---------|-------|
| `app.get()` | `@app.get()` | Decorator-based routing |
| `req.body` | Function parameter with type | Auto-validated |
| `res.json()` | `return {}` | Auto-serialized |
| Middleware | Dependencies | More powerful DI system |
| `async/await` | `async/await` | Native async support |
| Mongoose schemas | Pydantic models | Type-safe validation |
| `try/catch` | `try/except` | Python syntax |
| `package.json` | `pyproject.toml` | Dependencies file |
| `package-lock.json` | `uv.lock` | Lock file |
| `npm install` | `uv add` | Add dependency |
| `npm run dev` | `fastapi dev` | Run dev server |
| `process.env` | `os.getenv()` or Pydantic Settings | Environment vars |
| JWT middleware | Depends() | Dependency injection |
| `app.use()` | Middleware classes | Different pattern |

## 🔐 Environment Variables

```env
# Application
APP_NAME=Blog API
APP_VERSION=1.0.0
DEBUG=True
ENVIRONMENT=development

# Server
HOST=0.0.0.0
PORT=8000

# Database
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=blog_db

# Security
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8080

# Optional
REDIS_URL=redis://localhost:6379
SENTRY_DSN=
```

## 📚 API Endpoints (Planned)

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user
- `POST /api/v1/auth/refresh` - Refresh token
- `POST /api/v1/auth/logout` - Logout user
- `GET /api/v1/auth/me` - Get current user

### Posts
- `GET /api/v1/posts` - List all posts (paginated)
- `GET /api/v1/posts/{id}` - Get single post
- `POST /api/v1/posts` - Create post (protected)
- `PUT /api/v1/posts/{id}` - Update post (protected)
- `DELETE /api/v1/posts/{id}` - Delete post (protected)
- `GET /api/v1/posts/search?q=query` - Search posts

### Comments
- `GET /api/v1/posts/{id}/comments` - Get post comments
- `POST /api/v1/posts/{id}/comments` - Add comment (protected)
- `DELETE /api/v1/comments/{id}` - Delete comment (protected)

### Users
- `GET /api/v1/users/{id}` - Get user profile
- `PUT /api/v1/users/{id}` - Update user (protected)
- `GET /api/v1/users/{id}/posts` - Get user's posts

## 🧪 Testing

```bash
# Run all tests with uv
uv run pytest

# Run with coverage
uv run pytest --cov=app tests/

# Run specific test file
uv run pytest tests/test_auth.py -v
```

## 🐳 Docker Deployment

```bash
# Build image
docker build -t blog-api .

# Run with docker-compose
docker-compose up -d
```

## 📖 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Motor Documentation](https://motor.readthedocs.io/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Python Async/Await](https://docs.python.org/3/library/asyncio.html)

## 🎓 Development Tips

1. **Use Type Hints** - FastAPI leverages Python's type system
2. **Async Everything** - Use async/await for I/O operations
3. **Dependency Injection** - FastAPI's DI is more powerful than Express middleware
4. **Auto Documentation** - Swagger docs are generated automatically
5. **Pydantic Models** - Use for validation, not just schemas
6. **Error Handling** - Use HTTPException for API errors

## 📝 Next Steps

1. Set up the project structure
2. Configure environment and dependencies
3. Establish MongoDB connection
4. Build authentication system
5. Implement blog CRUD operations
6. Add advanced features
7. Write tests
8. Deploy to production

---

**Ready to start building?** Let's begin with Phase 1! 🚀
