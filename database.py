from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URI = os.environ.get("MONGO_URI")

mongo = AsyncIOMotorClient(MONGO_URI)

db = mongo["banallbot"]

users_col = db["users"]


# SAVE USER
async def add_user(user_id):

    user_id = int(user_id)

    user = await users_col.find_one({"_id": user_id})

    if not user:

        await users_col.insert_one({
            "_id": user_id
        })


# GET ALL USERS
async def get_users():

    users = []

    async for user in users_col.find():

        try:
            users.append(int(user["_id"]))
        except:
            continue

    return users


# TOTAL USERS (fast stats)
async def total_users():

    count = await users_col.count_documents({})

    return count
