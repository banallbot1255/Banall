import os
from pyrogram import Client, filters
from database import get_users

ADMIN_ID = int(os.environ.get("ADMIN_ID"))


@Client.on_message(filters.command("stats"))
async def stats(client, message):

    if message.from_user.id != ADMIN_ID:
        return

    users = await get_users()

    await message.reply_text(
        f"📊 Bot Stats\n\n👤 Total Users: {len(users)}"
    )
