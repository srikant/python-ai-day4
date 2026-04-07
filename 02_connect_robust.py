import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

#  uri = "mongodb+srv://<username>:<password>@<cluster-url>/<dbname>?retryWrites=true&w=majority"
    
async def get_collection():
    try:
        client = AsyncIOMotorClient("mongodb://localhost:27017", serverSelectionTimeoutMS=3000)
        db = client.ai_scans
        scans_collection = db.scan
        await client.admin.command("ping")
        return client, scans_collection
    except (ConnectionFailure, ServerSelectionTimeoutError) as e:
        print(f"Failed to connect to MongoDB: {e}")
        raise

async def main():
    try:
        client, scans_collection = await get_collection()
        print("Successfully connected to MongoDB!")
        client.close()
    except Exception as e:
        print(f"An error occurred: {e}")

asyncio.run(main())