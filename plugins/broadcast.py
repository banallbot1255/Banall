import os
import asyncio
import time
from pyrogram import Client, filters
from pyrogram.errors import FloodWait, UserIsBlocked, InputUserDeactivated, PeerIdInvalid
from database import get_users

ADMIN_ID = int(os.environ.get("ADMIN_ID"))

broadcast_sessions = {}


# START BROADCAST COMMAND
@Client.on_message(filters.command("broadcast"))
async def start_broadcast(client, message):

    if message.from_user.id != ADMIN_ID:
        return

    broadcast_sessions[message.from_user.id] = True

    await message.reply_text(
        "Send the message you want to broadcast.\n\nType /cancel to stop."
    )


# CANCEL COMMAND
@Client.on_message(filters.command("cancel"))
async def cancel_broadcast(client, message):

    if message.from_user.id != ADMIN_ID:
        return

    broadcast_sessions.pop(message.from_user.id, None)

    await message.reply_text("Broadcast cancelled.")


# RECEIVE MESSAGE
@Client.on_message(filters.private)
async def handle_broadcast_message(client, message):

    if message.from_user.id not in broadcast_sessions:
        return

    broadcast_sessions.pop(message.from_user.id)

    users = await get_users()

    total = len(users)

    sent = 0
    failed = 0
    blocked = 0
    deleted = 0

    status = await message.reply_text(
        f"Broadcast started...\nTotal users: {total}"
    )

    start_time = time.time()

    for user in users:

        try:

            await message.copy(chat_id=user)

            sent += 1

        except FloodWait as e:

            await asyncio.sleep(e.value)

            await message.copy(chat_id=user)

            sent += 1

        except UserIsBlocked:

            blocked += 1

        except InputUserDeactivated:

            deleted += 1

        except PeerIdInvalid:

            failed += 1

        except:

            failed += 1

        if (sent + failed) % 50 == 0:

            await status.edit(
                f"Broadcast running...\n\n"
                f"Total: {total}\n"
                f"Sent: {sent}\n"
                f"Failed: {failed}\n"
                f"Blocked: {blocked}"
            )

    end_time = int(time.time() - start_time)

    await status.edit(
        f"Broadcast completed\n\n"
        f"Total users: {total}\n"
        f"Sent: {sent}\n"
        f"Failed: {failed}\n"
        f"Blocked: {blocked}\n"
        f"Deleted: {deleted}\n\n"
        f"Time taken: {end_time} seconds"
    )
