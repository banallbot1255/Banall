import os
import logging
import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, InputMediaPhoto

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

API_ID = int(os.environ.get("API_ID", 123456))
API_HASH = os.environ.get("API_HASH", "YOUR_API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN")

FORCE_CHANNEL = os.environ.get("FORCE_CHANNEL", "-1003586220120")

BOT_USERNAME = "TGBANALLROBOT"

app = Client(
    "banallbot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

START_PIC = "https://i.ibb.co/xKqDYCKS/file-28.jpg"
OWNER_LINK = "https://t.me/C4DX1"

# invite link cache
INVITE_LINK = None


# ---------------- FORCE JOIN CHECK ----------------

async def check_join(client, user_id):

    try:
        member = await client.get_chat_member(FORCE_CHANNEL, user_id)

        if member.status not in ["left", "kicked"]:
            return True

    except Exception as e:
        logging.error(f"Join check error: {e}")

    return False

# ---------------- GET PRIVATE INVITE LINK ----------------

async def get_invite_link(client):

    global INVITE_LINK

    try:

        if INVITE_LINK:
            return INVITE_LINK

        chat = await client.get_chat(FORCE_CHANNEL)

        # public channel
        if chat.username:
            INVITE_LINK = f"https://t.me/{chat.username}"
            return INVITE_LINK

        # private channel
        if chat.invite_link:
            INVITE_LINK = chat.invite_link
            return INVITE_LINK

        INVITE_LINK = await client.export_chat_invite_link(FORCE_CHANNEL)

        return INVITE_LINK

    except Exception as e:

        logging.error(f"Invite link error: {e}")
        return "https://t.me"

# ---------------- START ----------------

@app.on_message(filters.command("start"))
async def start(client, message: Message):

    user_id = message.from_user.id

    joined = await check_join(client, user_id)

    if not joined:

        invite_link = await get_invite_link(client)

        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("Join Channel", url=invite_link)],
            [InlineKeyboardButton("Try Again", callback_data="tryagain")]
        ])

        await message.reply_text(
            "⚠️ Bot use karne ke liye pehle channel join karo.",
            reply_markup=buttons
        )
        return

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


# ---------------- TRY AGAIN ----------------

@app.on_callback_query(filters.regex("tryagain"))
async def try_again(client, query):

    user_id = query.from_user.id

    joined = await check_join(client, user_id)

    if joined:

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

        await query.message.edit_media(
            media=InputMediaPhoto(
                START_PIC,
                caption=text
            ),
            reply_markup=buttons
        )

    else:

        invite = await get_invite_link(client)

        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("Join Channel", url=invite)],
            [InlineKeyboardButton("Try Again", callback_data="tryagain")]
        ])

        await query.message.edit_text(
            "❌ Pehle channel join karo.",
            reply_markup=buttons
        )

# ---------------- BANALL ----------------

@app.on_message(filters.command("banall") & filters.group)
async def banall(client, message: Message):

    chat_id = message.chat.id
    tasks = []

    async for member in client.get_chat_members(chat_id):

        try:

            if member.status in ["administrator", "creator"]:
                continue

            tasks.append(
                client.ban_chat_member(chat_id, member.user.id)
            )

        except:
            pass

    await asyncio.gather(*tasks, return_exceptions=True)


# ---------------- HELP ----------------

@app.on_callback_query(filters.regex("^help$"))
async def help_callback(client, query):

    text = """
ʜᴇʏ, ᴛʜɪs ɪs ᴀ sɪᴍᴘʟᴇ ʙᴀɴ ᴀʟʟ ʙᴏᴛ.

ᴛʏᴘᴇ /ʙᴀɴᴀʟʟ ᴛᴏ ᴜꜱᴇ ᴛʜᴇ ʙᴏᴛ.
"""

    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("Back", callback_data="start")]
    ])

    await query.message.edit_text(text, reply_markup=buttons)


# ---------------- RUN ----------------

app.run()

