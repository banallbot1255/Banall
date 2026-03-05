from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URI = os.environ.get("MONGO_URI")

mongo = AsyncIOMotorClient(MONGO_URI)

db = mongo["banallbot"]

users_col = db["users"]




async def add_user(user_id):

    user = await users_col.find_one({"_id": user_id})

    if not user:

        await users_col.insert_one({
            "_id": user_id
        })


async def get_users():

    users = []

    async for user in users_collection.find():

        users.append(user["_id"])

    return users
