# MongoDB Setup Guide

## ❌ Current Issue
Your FastAPI backend is trying to connect to MongoDB but MongoDB is not installed or not running.

## 🔧 Solution Options

### Option 1: Install MongoDB Locally (Recommended for Learning)

#### Windows Installation:
1. **Download MongoDB Community Server**
   - Visit: https://www.mongodb.com/try/download/community
   - Select Windows version
   - Download and run the installer

2. **Install MongoDB**
   - Run the installer
   - Choose "Complete" installation
   - Install as a Windows Service (recommended)
   - Install MongoDB Compass (GUI tool - optional but helpful)

3. **Verify Installation**
   ```powershell
   mongod --version
   ```

4. **Start MongoDB Service**
   ```powershell
   # MongoDB should auto-start as a service
   # If not, start it manually:
   net start MongoDB
   ```

5. **Test Connection**
   ```powershell
   mongosh
   # Should connect to mongodb://localhost:27017
   ```

### Option 2: Use MongoDB Atlas (Cloud - Free Tier)

1. **Create Free Account**
   - Visit: https://www.mongodb.com/cloud/atlas/register
   - Sign up for free

2. **Create Cluster**
   - Choose FREE tier (M0)
   - Select a region close to you
   - Click "Create Cluster"

3. **Setup Database Access**
   - Go to "Database Access"
   - Add new database user
   - Save username and password

4. **Setup Network Access**
   - Go to "Network Access"
   - Add IP Address
   - Choose "Allow access from anywhere" (for development)

5. **Get Connection String**
   - Click "Connect" on your cluster
   - Choose "Connect your application"
   - Copy the connection string
   - Replace `<password>` with your actual password

6. **Update .env file**
   ```env
   MONGODB_URL=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   DATABASE_NAME=blog_db
   ```

### Option 3: Use Docker (Quick Setup)

```powershell
# Install Docker Desktop first from https://www.docker.com/products/docker-desktop

# Run MongoDB in Docker
docker run -d -p 27017:27017 --name mongodb mongo:latest

# Verify it's running
docker ps
```

## ✅ After MongoDB is Running

1. **Restart your FastAPI server**
   ```powershell
   $env:Path = "C:\Users\anand\.local\bin;$env:Path"
   uv run fastapi dev app/main.py
   ```

2. **You should see:**
   ```
   🔌 Connecting to MongoDB at mongodb://localhost:27017
   ✅ Connected to MongoDB: blog_db
   📚 Available collections: None (new database)
   ```

3. **Test the API**
   - Open http://localhost:3000
   - Try to register a user
   - Should work now!

## 🐛 Troubleshooting

### MongoDB not starting?
```powershell
# Check if MongoDB service is running
Get-Service MongoDB

# Start the service
net start MongoDB
```

### Connection timeout?
- Make sure MongoDB is running on port 27017
- Check firewall settings
- Verify MONGODB_URL in .env file

### Still having issues?
- Check MongoDB logs: `C:\Program Files\MongoDB\Server\7.0\log\mongod.log`
- Try connecting with MongoDB Compass to verify MongoDB is running
- Make sure no other service is using port 27017

## 📝 Recommended: MongoDB Compass

MongoDB Compass is a GUI tool to view your database:
- Download: https://www.mongodb.com/try/download/compass
- Connect to: `mongodb://localhost:27017`
- You can see your `blog_db` database and collections (users, posts)
