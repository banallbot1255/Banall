import os
import logging
from pyrogram import Client, filters, idle
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from pyrogram.errors import ChatAdminRequired

logging.basicConfig(level=logging.INFO)

API_ID = int(os.environ.get("API_ID", 123456))
API_HASH = os.environ.get("API_HASH", "YOUR_API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN")

app = Client("banallbot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

START_PIC = "https://i.ibb.co/xKqDYCKS/file-28.jpg"
SUPPORT_LINK = "https://t.me/your_support_group"
UPDATE_LINK = "https://t.me/your_update_channel"
OWNER_LINK = "https://t.me/C4DX1"


# -------------------- START --------------------

@app.on_message(filters.command("start") & filters.private)
async def start(client, message: Message):

    user = message.from_user.mention

    text = f"""
Hey {user} 👋

Welcome to Banall Bot.

Add me in a group and type /banall
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("Help", callback_data="help"),
            InlineKeyboardButton("About", callback_data="about")
        ],
        [
            InlineKeyboardButton("Owner", url=OWNER_LINK)
        ]
    ])

    await message.reply_photo(
        photo=START_PIC,
        caption=text,
        reply_markup=buttons
    )


# -------------------- BANALL COMMAND --------------------

@app.on_message(filters.command("banall") & filters.group)
async def ban_all(client, message: Message):

    chat_id = message.chat.id
    user_id = message.from_user.id

    member = await client.get_chat_member(chat_id, user_id)

    # admin permission check
    if member.status not in ["administrator", "creator"]:
        await message.reply_text("❌ Only admins can use this command.")
        return

    if member.status == "administrator" and not member.privileges.can_restrict_members:
        await message.reply_text("❌ You need Ban Users permission.")
        return

    msg = await message.reply_text("⚡ BanAll Started...")

    banned = 0

    async for member in client.get_chat_members(chat_id):

        try:
            # admins skip
            if member.status in ["administrator", "creator"]:
                continue

            await client.ban_chat_member(chat_id, member.user.id)

            banned += 1

        except ChatAdminRequired:
            await message.reply_text("❌ Bot needs Ban Users permission.")
            return

        except Exception:
            pass

    await msg.edit_text(f"✅ BanAll Completed\n\nTotal Banned: {banned}")


# -------------------- HELP --------------------

@app.on_callback_query(filters.regex("help"))
async def help_callback(client, query):

    text = """
Commands:

/banall - Ban all members from group
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("Back", callback_data="back")
        ]
    ])

    await query.message.edit_text(text, reply_markup=buttons)


# -------------------- ABOUT --------------------

@app.on_callback_query(filters.regex("about"))
async def about_callback(client, query):

    about_text = f"""
‣ 📝 𝐌𝐘 𝐃𝐄𝐓𝐀𝐈𝐋𝐒

• Name : Banall Bot
• Developer : {OWNER_LINK}
• Library : Pyrogram
• Language : Python 3
• Server : Heroku
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("Support", url=SUPPORT_LINK),
            InlineKeyboardButton("Update", url=UPDATE_LINK)
        ],
        [
            InlineKeyboardButton("Cancel", callback_data="cancel"),
            InlineKeyboardButton("Back", callback_data="back")
        ]
    ])

    await query.message.edit_text(
        about_text,
        reply_markup=buttons,
        disable_web_page_preview=True
    )


# -------------------- BACK --------------------

@app.on_callback_query(filters.regex("back"))
async def back_callback(client, query):

    user = query.from_user.mention

    text = f"""
Hey {user} 👋

Welcome back to Banall Bot.
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("Help", callback_data="help"),
            InlineKeyboardButton("About", callback_data="about")
        ],
        [
            InlineKeyboardButton("Owner", url=OWNER_LINK)
        ]
    ])

    await query.message.edit_caption(
        caption=text,
        reply_markup=buttons
    )


# -------------------- CANCEL --------------------

@app.on_callback_query(filters.regex("cancel"))
async def cancel_callback(client, query):
    await query.message.delete()


# -------------------- RUN --------------------

app.start()
print("Banall Bot Started")
idle()
