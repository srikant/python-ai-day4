import asyncio
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "ai_scans"
COLL_NAME = "scan"

async def insert_scan(collection, scan_data):
    result = await collection.insert_one(scan_data)
    print(f"Inserted {result.inserted_id} document")
    return result.inserted_id

async def bulk_insert_scans(collection, docs):
    result = await collection.insert_many(docs)
    print(f"Inserted {len(result.inserted_ids)} documents")
    return result.inserted_ids

async def main():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLL_NAME]
    
    scan_doc = {
        "scan_id": "scan_001",
        "timestamp": "2025-04-07T10:00:00Z",
        "status": "pending",
        "findings": []        
    }
    scan_id = await insert_scan(collection, scan_doc)
    
    scan_list = [
        {
            "scan_id": "scan_002",
            "status": "running"
        },
        {
            "scan_id": "scan_003",
            "status": "completed",
            "score": 98        
            
        }
    ]

    ids = await bulk_insert_scans(collection, scan_list)
    

    client.close()

asyncio.run(main())
