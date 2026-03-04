import os
import logging
import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

API_ID = int(os.environ.get("API_ID", 123456))
API_HASH = os.environ.get("API_HASH", "YOUR_API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN")

BOT_USERNAME = "YourBotUsername"

app = Client(
    "banallbot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

START_PIC = "https://i.ibb.co/xKqDYCKS/file-28.jpg"
SUPPORT_LINK = "https://t.me/your_support_group"
UPDATE_LINK = "https://t.me/your_update_channel"
OWNER_LINK = "https://t.me/C4DX1"


# ---------------- START ----------------

@app.on_message(filters.command("start"))
async def start(client, message: Message):

    user = message.from_user.mention

    text = f"""
Hey {user} 👋

Welcome to Banall Bot.

Click the buttons below to explore.
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "➕ Add Me To Your Group",
                url=f"https://t.me/{BOT_USERNAME}?startgroup=true"
            )
        ],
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


# ---------------- ULTRA FAST BANALL ----------------

@app.on_message(filters.command("banall") & filters.group)
async def banall(client, message: Message):

    chat_id = message.chat.id
    tasks = []

    async for member in client.get_chat_members(chat_id):

        try:

            if member.status in ["administrator", "creator"]:
                continue

            task = client.ban_chat_member(chat_id, member.user.id)
            tasks.append(task)

        except:
            pass

    await asyncio.gather(*tasks, return_exceptions=True)


# ---------------- UNBANALL ----------------

@app.on_message(filters.command("unbanall") & filters.group)
async def unbanall(client, message: Message):

    chat_id = message.chat.id
    count = 0

    async for banned in client.get_chat_members(chat_id, filter="kicked"):

        try:
            await client.unban_chat_member(chat_id, banned.user.id)
            count += 1

        except:
            pass

    await message.reply_text(f"✅ UnbanAll Completed\n\nTotal Unbanned: {count}")


# ---------------- HELP ----------------

@app.on_callback_query(filters.regex("^help$"))
async def help_callback(client, query):

    text = """
This bot can destroy groups instantly.

Commands:

/banall
/unbanall
"""

    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("Back", callback_data="start")]
    ])

    await query.message.edit_caption(
        caption=text,
        reply_markup=buttons
    )


# ---------------- ABOUT ----------------

@app.on_callback_query(filters.regex("^about$"))
async def about_callback(client, query):

    about_text = f"""
‣ 📝 <b>MY DETAILS</b>

• My Name : <a href="https://t.me/BanallBot">Banall Bot</a>
• My Best Friend : <a href="{OWNER_LINK}">This Sweetie ❤️</a>
• Developer : <a href="{OWNER_LINK}">@MyselfNeon</a>
• Library : <a href="https://docs.pyrogram.org/">Pyrogram</a>
• Language : <a href="https://www.python.org/">Python 3</a>
• Bot Server : <a href="https://heroku.com/">Heroku</a>
• Build Status : v2.7 [Stable]
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("Support", url=SUPPORT_LINK),
            InlineKeyboardButton("Update", url=UPDATE_LINK)
        ],
        [
            InlineKeyboardButton("Back", callback_data="start")
        ]
    ])

    await query.message.edit_caption(
        caption=about_text,
        reply_markup=buttons,
        parse_mode="html",
        disable_web_page_preview=True
    )


# ---------------- BACK ----------------

@app.on_callback_query(filters.regex("^start$"))
async def back(client, query):

    user = query.from_user.mention

    text = f"""
Hey {user} 👋

Welcome to Banall Bot.

Click the buttons below to explore.
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "➕ Add Me To Your Group",
                url=f"https://t.me/{BOT_USERNAME}?startgroup=true"
            )
        ],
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


# ---------------- CANCEL ----------------

@app.on_callback_query(filters.regex("^cancel$"))
async def cancel(client, query):
    await query.message.delete()


# ---------------- RUN ----------------

app.run()

