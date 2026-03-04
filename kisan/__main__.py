import os
import logging
from os import getenv
from pyrogram import Client, filters, idle
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from pyrogram.errors import ChatAdminRequired


API_ID = int(os.environ.get("API_ID", 123456))
API_HASH = os.environ.get("API_HASH", "YOUR_API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN")

app = Client("banallbot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

START_PIC = "https://i.ibb.co/xKqDYCKS/file-28.jpg"
SUPPORT_LINK = "https://t.me/your_support_group"
UPDATE_LINK = "https://t.me/your_update_channel"
OWNER_LINK = "https://t.me/C4DX1"


# -------------------- START --------------------

@app.on_message(filters.command("start"))
async def start(client, message):
    user = message.from_user.mention

    text = f"""
Hey {user} 👋

Welcome to Banall Bot.

Click the buttons below to explore.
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
async def ban_all(client, message):

    chat_id = message.chat.id
    user_id = message.from_user.id

    # check if user is admin with ban permission
    member = await client.get_chat_member(chat_id, user_id)

    if member.status not in ["administrator", "creator"]:
        await message.reply_text("❌ Only admins can use this command.")
        return

    if member.status == "administrator" and not member.privileges.can_restrict_members:
        await message.reply_text("❌ You need 'Ban Users' permission.")
        return

    await message.reply_text("⚡ BanAll Started...")

    banned = 0

    async for member in client.get_chat_members(chat_id):

        try:
            # skip bots
            if member.user.is_bot:
                continue

            # skip admins
            if member.status in ["administrator", "creator"]:
                continue

            await client.ban_chat_member(chat_id, member.user.id)

            banned += 1

        except:
            pass

    await message.reply_text(f"✅ BanAll Completed\n\nTotal Banned: {banned}")
# -------------------- HELP --------------------

@app.on_callback_query(filters.regex("help"))
async def help_callback(client, query):

    help_text = """
Here you can manage ban features and bot controls.

Use this bot carefully and responsibly.
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("Back", callback_data="back")
        ]
    ])

    await query.message.edit_text(
        help_text,
        reply_markup=buttons
    )


# -------------------- ABOUT --------------------

@app.on_callback_query(filters.regex("about"))
async def about_callback(client, query):

    about_text = f"""
‣ 📝 𝐌𝐘 𝐃𝐄𝐓𝐀𝐈𝐋𝐒

• Mʏ Nᴀᴍᴇ : <a href="https://t.me/BanallBot">Banall Bot</a>
• Mʏ Bᴇsᴛ Fʀɪᴇɴᴅ : <a href="{OWNER_LINK}">This Sweetie ❤️</a>
• Dᴇᴠᴇʟᴏᴘᴇʀ : <a href="{OWNER_LINK}">@MyselfNeon</a>
• Lɪʙʀᴀʀʏ : <a href="https://docs.pyrogram.org/">Pyrogram</a>
• Lᴀɴɢᴜᴀɢᴇ : <a href="https://www.python.org/">Python 3</a>
• Bᴏᴛ Sᴇʀᴠᴇʀ : <a href="https://heroku.com/">Heroku</a>
• Bᴜɪʟᴅ Sᴛᴀᴛᴜs : v2.7 [Stable]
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

app.run()




