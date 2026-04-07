import asyncio
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "ai_scans"
COLL_NAME = "scan"

async def find_scan_by_id(collection, scan_id):
    doc = await collection.find_one({"scan_id": scan_id})
    if doc:
        print(f"Found scan {scan_id}: {doc}")
    else:
        print(f"Scan {scan_id} not found")
    return doc

async def find_scans_by_status(collection, status):
    cursor = collection.find({"status": status})
    async for doc in cursor:
        print(doc)

async def find_with_operators(collection):
    cursor1 = collection.find({"findings.severity": "high"})
    from datetime import datetime
    cursor2 = collection.find({"timestamp": {"$gte": "2025-04-01T00:00:00Z"}})
    cursor3 = collection.find({"status": {"$in": ["pending", "running"]}})
    cursor4 = collection.find({"findings": {"$exists": True, "$ne": []}})
    cursor5 = collection.find({"$text": {"$search": "vulnerability"}})
    
async def main():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLL_NAME]
    
    await find_scan_by_id(collection, "scan_001")

    await find_scans_by_status(collection, "pending")
    
    await find_with_operators(collection)
    client.close()

asyncio.run(main())