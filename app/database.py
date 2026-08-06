import logging
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.config import settings

logger = logging.getLogger(__name__)

class Database:
    client: AsyncIOMotorClient = None
    db: AsyncIOMotorDatabase = None

database = Database()


async def connect_to_mongo():
    try:
        logger.info(f"🔌 Connecting to MongoDB at {settings.MONGODB_URL}")
        database.client = AsyncIOMotorClient(
            settings.MONGODB_URL,
            serverSelectionTimeoutMS=5000,
        )
        database.db = database.client[settings.DATABASE_NAME]
        
        # Test the connection
        await database.client.admin.command('ping')
        logger.info(f"✅ Connected to MongoDB: {settings.DATABASE_NAME}")
        
        # List collections to verify
        collections = await database.db.list_collection_names()
        logger.info(f"📚 Available collections: {collections if collections else 'None (new database)'}")
        
    except Exception as e:
        logger.error(f"❌ Failed to connect to MongoDB: {str(e)}")
        logger.error(f"   Make sure MongoDB is running at {settings.MONGODB_URL}")
        raise


async def close_mongo_connection():
    if database.client:
        database.client.close()
        logger.info("❌ Closed MongoDB connection")


def get_database() -> AsyncIOMotorDatabase:
    print("🔍 get_database() called")
    if database.db is None:
        print("❌ Database is None!")
        raise RuntimeError("Database not initialized. Call connect_to_mongo first.")
    print("✅ Returning database")
    return database.db
