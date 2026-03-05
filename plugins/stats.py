import os
import time
import psutil
from datetime import datetime, timedelta

from pyrogram import Client, filters
from motor.motor_asyncio import AsyncIOMotorClient


# ---------------- CONFIG ---------------- #

ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))
MONGO_URI = os.environ.get("MONGO_URI")

mongo = AsyncIOMotorClient(MONGO_URI)
db = mongo["banallbot"]

users_col = db["users"]
groups_col = db["groups"]

START_TIME = time.time()


# ---------------- STATS COMMAND ---------------- #

@Client.on_message(filters.command("stats") & filters.private)
async def stats(client, message):

    if message.from_user.id != ADMIN_ID:
        return

    start = time.time()

    # total users
    total_users = await users_col.count_documents({})

    # groups
    total_groups = await groups_col.count_documents({})

    # active users 24h
    yesterday = datetime.utcnow() - timedelta(hours=24)
    active_users = await users_col.count_documents(
        {"last_active": {"$gte": yesterday}}
    )

    # new users today
    today = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    new_users = await users_col.count_documents(
        {"joined": {"$gte": today}}
    )

    # ping
    ping = round((time.time() - start) * 1000)

    # uptime
    uptime_seconds = int(time.time() - START_TIME)
    uptime = str(timedelta(seconds=uptime_seconds))

    # cpu
    cpu = psutil.cpu_percent()

    # ram
    ram = psutil.virtual_memory()
    ram_used = round(ram.used / 1024 / 1024)
    ram_total = round(ram.total / 1024 / 1024)

    text = f"""
📊 **BOT STATISTICS**

👤 Total Users : `{total_users}`
🔥 Active 24h : `{active_users}`
🆕 New Today : `{new_users}`
👥 Groups : `{total_groups}`

⚡ Ping : `{ping} ms`
⏳ Uptime : `{uptime}`

🧠 CPU Usage : `{cpu}%`
💾 RAM Usage : `{ram_used}MB / {ram_total}MB`

🗄 Database : `Connected`
"""

    await message.reply_text(text)
