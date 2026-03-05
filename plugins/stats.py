import os
from pyrogram import Client, filters
from database import total_users

ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))


@Client.on_message(filters.command("stats") & filters.private)
async def stats(client, message):

    if message.from_user.id != ADMIN_ID:
        return

    users = await total_users()

    text = f"""
📊 Bot Statistics

👤 Total Users : {users}
"""

    await message.reply_text(text)
