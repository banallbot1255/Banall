from pyrogram import Client, filters
from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URI = os.environ.get("MONGO_URI")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))

mongo = AsyncIOMotorClient(MONGO_URI)
db = mongo["banallbot"]
users = db["users"]


@Client.on_message(filters.command("stats") & filters.private)
async def stats(client, message):

    if message.from_user.id != ADMIN_ID:
        return

    total = await users.count_documents({})

    await message.reply_text(
        f"📊 Total Users: {total}"
    )
