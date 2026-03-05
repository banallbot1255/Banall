import os
from pyrogram import Client, filters
from database import get_users

ADMIN_ID = int(os.environ.get("ADMIN_ID"))


@Client.on_message(filters.command("broadcast") & filters.reply)
async def broadcast(client, message):

    if message.from_user.id != ADMIN_ID:
        return

    users = await get_users()

    msg = message.reply_to_message

    sent = 0
    failed = 0

    for user in users:

        try:

            await msg.copy(user)

            sent += 1

        except:

            failed += 1

    await message.reply_text(
        f"📢 Broadcast Complete\n\n✅ Sent: {sent}\n❌ Failed: {failed}"
    )
