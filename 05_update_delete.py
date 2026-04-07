import asyncio
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "ai_scans"
COLL_NAME = "scan"

async def update_scan_status(collection, scan_id, new_status):
    result = await collection.update_one({"scan_id": scan_id}, {"$set": {"status": new_status}})
    print(f"Matched {result.matched_count} document")
    print(f"Updated {result.modified_count} document")
    return result.modified_count > 0

async def add_finding(collection, scan_id, finding):
    await collection.update_one({"scan_id": scan_id}, {"$push": {"findings": finding}})
    print(f"Added finding to scan {scan_id}")

async def delete_scan_by_id(collection, scan_id):
    result = await collection.delete_one({"scan_id": scan_id})
    print(f"Deleted {result.deleted_count} document")
    return result.deleted_count > 0

async def delete_old_scans(collection, status):
    result = await collection.delete_many({"status": status})
    print(f"Deleted {result.deleted_count} documents")
    

async def main():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLL_NAME]
    
    await update_scan_status(collection, "scan_001", "completed")
    await add_finding(collection, "scan_001", {"type": "new_issue", "severity": "low"})
    
    await delete_scan_by_id(collection, "scan_002")
    
    client.close()

asyncio.run(main())