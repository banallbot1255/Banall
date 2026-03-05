from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URI = os.environ.get("MONGO_URI")

mongo = AsyncIOMotorClient(MONGO_URI)

db = mongo["banallbot"]

users_col = db["users"]
