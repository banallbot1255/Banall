import os
from pyrogram import Client, filters
from pyrogram.errors import UserIsBlocked, InputUserDeactivated, PeerIdInvalid
from database import get_users

ADMIN_ID = int(os.environ.get("ADMIN_ID"))


@Client.on_message(filters.command("stats") & filters.private)
async def stats(client, message):

    if message.from_user.id != ADMIN_ID:
        return

    users = await get_users()

    total = len(users)

    blocked = 0
    deleted = 0
    active = 0

    status = await message.reply_text("Checking users...")

    for user in users:

        try:

            await client.send_chat_action(user, "typing")

            active += 1

        except UserIsBlocked:

            blocked += 1

        except InputUserDeactivated:

            deleted += 1

        except PeerIdInvalid:

            deleted += 1

        except:

            pass

    await status.edit_text(
        f"📊 Bot Statistics\n\n"
        f"👥 Total Users: {total}\n"
        f"✅ Active Users: {active}\n"
        f"🚫 Blocked Users: {blocked}\n"
        f"❌ Deleted Accounts: {deleted}"
    )
