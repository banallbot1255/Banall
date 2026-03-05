import os
from pyrogram import Client, filters
from database import total_users

ADMIN_ID = int(os.environ.get("ADMIN_ID"))


@Client.on_message(filters.command("stats") & filters.private)
async def stats(client, message):

    if message.from_user.id != ADMIN_ID:
        return

    total = await total_users()

    await message.reply_text(
        f"📊 Bot Statistics\n\n"
        f"👥 Total Users : {total}"
    )
