import os
import logging
import asyncio
from database import add_user
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, InputMediaPhoto

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

API_ID = int(os.environ.get("API_ID", 123456))
API_HASH = os.environ.get("API_HASH", "YOUR_API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN")
MONGO_URI = os.environ.get("MONGO_URI", "")
ADMIN_ID = int(os.environ.get("ADMIN_ID", ""))

# force channel id or username
FORCE_CHANNEL = os.environ.get("FORCE_CHANNEL", "-1003368424033")

BOT_USERNAME = "TGBANALLROBOT"

app = Client(
    "banallbot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    plugins=dict(root="plugins")
)

START_PIC = "https://i.ibb.co/pvTqRmgy/file-83.jpg"
SUPPORT_LINK = "https://t.me/TGBOTSNETWORKCHATS"
UPDATE_LINK = "https://t.me/TGBOTSNETWORK"
OWNER_LINK = "https://t.me/C4DX1"
START_STICKER = "CAACAgUAAxkBAAIxQGmpYW07hDvJvobY9wABfPQmGxdThgACig8AAjAJ8VQNeZEokePSmB4E"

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


# ---------------- INVITE LINK GENERATOR ----------------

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
        INVITE_LINK = await client.export_chat_invite_link(FORCE_CHANNEL)

        return INVITE_LINK

    except Exception as e:

        logging.error(f"Invite link error: {e}")
        return "https://t.me"


# ---------------- START ----------------

@app.on_message(filters.command("start"))
async def start(client, message: Message):
    await add_user(message.from_user.id)
    user_id = message.from_user.id

    joined = await check_join(client, user_id)

    if not joined:

        invite_link = await get_invite_link(client)

        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔔Jᴏɪɴ Cʜᴀɴɴᴇʟ", url=invite_link)],
            [InlineKeyboardButton("✅Tʀʏ Aɢᴀɪɴ", callback_data="tryagain")]
        ])

        await message.reply_text(
            "⚠️ Bot use karne ke liye pehle channel join karo.",
            reply_markup=buttons
        )
        return

    user = message.from_user.mention

    # send animated sticker
    sticker = await message.reply_sticker(START_STICKER)
    await asyncio.sleep(2)
    await sticker.delete()

    text = f"""
👋 Hᴇʟʟᴏ {user}!

Wᴇʟᴄᴏᴍᴇ ᴛᴏ <a href="{BOT_USERNAME}">BᴀɴAʟʟ Bᴏᴛ 🚀</a>

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Tʜɪs ʙᴏᴛ ɪs sᴘᴇᴄɪᴀʟʟʏ ᴄʀᴇᴀᴛᴇᴅ ᴛᴏ ʙᴀɴ ᴀʟʟ ᴍᴇᴍʙᴇʀs ғʀᴏᴍ ᴀ ɢʀᴏᴜᴘ ǫᴜɪᴄᴋʟʏ ᴀɴᴅ ᴇғғɪᴄɪᴇɴᴛʟʏ.

┏━━━━━━━━━━━━━━━━━━━┓
⚡ Sᴜᴘᴇʀ ғᴀsᴛ ᴇxᴇᴄᴜᴛɪᴏɴ 
🛡 Pᴏᴡᴇʀғᴜʟ ʙᴀɴɴɪɴɢ sʏsᴛᴇᴍ 
┗━━━━━━━━━━━━━━━━━━━┛
Iғ ʏᴏᴜ ᴡᴀɴᴛ ᴛᴏ ᴋɴᴏᴡ ʜᴏᴡ ᴛᴏ ᴜsᴇ ᴛʜᴇ ʙᴏᴛ ɪɴ ʏᴏᴜʀ ɢʀᴏᴜᴘ, ᴄʟɪᴄᴋ ᴛʜᴇ Hᴇʟᴘ ʙᴜᴛᴛᴏɴ ʙᴇʟᴏᴡ.

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Mᴀᴋᴇ sᴜʀᴇ ᴛᴏ ʀᴇᴀᴅ ᴛʜᴇ ɪɴsᴛʀᴜᴄᴛɪᴏɴs ᴄᴀʀᴇғᴜʟʟʏ ʙᴇғᴏʀᴇ ᴜsɪɴɢ ᴛʜᴇ ʙᴏᴛ.
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "➕Aᴅᴅ Mᴇ Tᴏ Yᴏᴜʀ Gʀᴏᴜᴘ",
                url=f"https://t.me/{BOT_USERNAME}?startgroup=true"
            )
        ],
        [
            InlineKeyboardButton("⚡️Hᴇʟᴘ", callback_data="help"),
            InlineKeyboardButton("🔥Aʙᴏᴜᴛ", callback_data="about")
        ],
        [
            InlineKeyboardButton("⚡️Oᴡɴᴇʀ⚡️", url=OWNER_LINK)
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
        
# send animated sticker
        sticker = await client.send_sticker(
            chat_id=query.message.chat.id,
            sticker=START_STICKER
        )

        await asyncio.sleep(2)
        await sticker.delete()
        
        user = query.from_user.mention

        text = f"""
Hey {user} 👋

Welcome to Banall Bot.

Click the buttons below to explore.
"""

        buttons = InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "➕Aᴅᴅ Mᴇ Tᴏ Yᴏᴜʀ Gʀᴏᴜᴘ",
                    url=f"https://t.me/{BOT_USERNAME}?startgroup=true"
                )
            ],
            [
                InlineKeyboardButton("⚡️Hᴇʟᴘ", callback_data="help"),
                InlineKeyboardButton("🔥Aʙᴏᴜᴛ", callback_data="about")
            ],
            [
                InlineKeyboardButton("⚡️Oᴡɴᴇʀ⚡️", url=OWNER_LINK)
            ]
        ])

        # old message delete
        await query.message.delete()

        # send fresh photo message
        await client.send_photo(
            chat_id=query.message.chat.id,
            photo=START_PIC,
            caption=text,
            reply_markup=buttons
        )

    else:

        invite = await get_invite_link(client)

        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔔Jᴏɪɴ Cʜᴀɴɴᴇʟ", url=invite)],
            [InlineKeyboardButton("✅Tʀʏ Aɢᴀɪɴ", callback_data="tryagain")]
        ])

        await query.message.edit_text(
            "❌ Pehle channel join karo.",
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

# ---------------- HELP ----------------

@app.on_callback_query(filters.regex("^help$"))
async def help_callback(client, query):

    text = """
ʜᴇʏ, ᴛʜɪs ɪs ᴀ sɪᴍᴘʟᴇ ʙᴀɴ ᴀʟʟ ʙᴏᴛ ᴡʜɪᴄʜ ɪs ʙᴀsᴇᴅ ᴏɴ ᴘʏʀᴏɢʀᴀᴍ ʟɪʙᴇʀᴀʀʏ ᴛᴏ ʙᴀɴ ᴏʀ ᴅᴇsᴛʀᴏʏ ᴀʟʟ ᴛʜᴇ ᴍᴇᴍʙᴇʀs ғʀᴏᴍ ᴀ ɢʀᴏᴜᴘ ᴡɪᴛʜ ɪɴ ᴀ ғᴇᴡ  sᴇᴄᴏɴᴅs!

ᴛᴏ ᴄʜᴇᴄᴋ ᴍʏ ᴀʙɪʟɪᴛʏ ɢɪʙ me ғᴜʟʟ ᴘᴏᴡᴇʀs

ᴛʏᴘᴇ /ʙᴀɴᴀʟʟ ᴛᴏ ꜱᴇᴇ ᴍᴀɢɪᴄ ɪɴ ɢʀᴏᴜᴘ.
"""

    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️Bᴀᴄᴋ", callback_data="start")]
    ])

    await query.message.edit_text(text, reply_markup=buttons)



# ---------------- ABOUT ----------------

@app.on_callback_query(filters.regex("about"))
async def about_callback(client, query):

    about_text = f"""
‣ 📝 𝐌𝐘 𝐃𝐄𝐓𝐀𝐈𝐋𝐒
╔════════════════════════╗
┃┏━━━━━━━━━━━━━━━━━
┃┣• Mʏ Nᴀᴍᴇ : <a href="https://t.me/{BOT_USERNAME}">Tɢ Bᴀɴᴀʟʟ Bᴏᴛ⚡️</a>
┃┣• Dᴇᴠᴇʟᴏᴘᴇʀ : <a href="{OWNER_LINK}">Cᴏᴅᴇ X🔥</a>
┃┣• Lɪʙʀᴀʀʏ : <a href="https://docs.pyrogram.org/">Pʏʀᴏɢʀᴀᴍ⚡️</a>
┃┣• Lᴀɴɢᴜᴀɢᴇ : <a href="https://www.python.org/">Pʏᴛʜᴏɴ 𝟹⚡️</a>
┃┣• Bᴏᴛ Sᴇʀᴠᴇʀ : <a href="https://heroku.com/">Hᴇʀᴏᴋᴜ⚡️</a>
┃┣• Bᴜɪʟᴅ Sᴛᴀᴛᴜs : ᴠ𝟸 [Uʟᴛʀᴀ Fᴀsᴛ]⚡️
┃┗━━━━━━━━━━━━━━━━━
╚════════════════════════╝
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("⚡️Sᴜᴘᴘᴏʀᴛ Gʀᴏᴜᴘ", url=SUPPORT_LINK),
            InlineKeyboardButton("🔥Uᴘᴅᴀᴛᴇ Cʜᴀɴɴᴇʟ", url=UPDATE_LINK)
        ],
        [
            InlineKeyboardButton("❌Cᴀɴᴄᴇʟ", callback_data="cancel"),
            InlineKeyboardButton("⬅️Bᴀᴄᴋ", callback_data="start")
        ]
    ])

    await query.message.edit_text(
        about_text,
        reply_markup=buttons,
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
                "➕Aᴅᴅ Mᴇ Tᴏ Yᴏᴜʀ Gʀᴏᴜᴘ",
                url=f"https://t.me/{BOT_USERNAME}?startgroup=true"
            )
        ],
        [
            InlineKeyboardButton("⚡️Hᴇʟᴘ", callback_data="help"),
            InlineKeyboardButton("🔥Aʙᴏᴜᴛ", callback_data="about")
        ],
        [
            InlineKeyboardButton("⚡️Oᴡɴᴇʀ⚡️", url=OWNER_LINK)
        ]
    ])

    try:

        await query.message.edit_media(
            media=InputMediaPhoto(
                START_PIC,
                caption=text
            ),
            reply_markup=buttons
        )

    except:

        await query.message.edit_text(
            text,
            reply_markup=buttons
        )

# ---------------- CANCEL ----------------

@app.on_callback_query(filters.regex("^cancel$"))
async def cancel(client, query):
    await query.message.delete()
    
# ---------------- RUN ----------------

app.run()























