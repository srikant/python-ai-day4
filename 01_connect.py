import asyncio
import motor.motor_asyncio

async def connect_example():
    client = motor.motor_asyncio.AsyncIOMotorClient("mongodb://localhost:27017")
    db = client.ai_scans
    collection = db.scans
    await client.admin.command("ping")
    print("Connected to MongoDB successfully!")
    return client, collection

async def main():
    client, collection = await connect_example()
    client.close()

asyncio.run(main())