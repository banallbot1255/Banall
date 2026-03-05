import os
import logging
import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, InputMediaPhoto

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

API_ID = int(os.environ.get("API_ID", 123456))
API_HASH = os.environ.get("API_HASH", "YOUR_API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN")
ADMINS = list(map(int, os.environ.get("ADMINS", "7504344381").split()))

# force channel id or username
FORCE_CHANNEL = os.environ.get("FORCE_CHANNEL", "-1003855094263")

BOT_USERNAME = "TGBANALLROBOT"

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

INVITE_LINK = None
USERS = set()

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
    USERS.add(message.from_user.id)
    user_id = message.from_user.id

    joined = await check_join(client, user_id)

    if not joined:

        invite_link = await get_invite_link(client)

        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔔 Join Channel", url=invite_link)],
            [InlineKeyboardButton("✅ Try Again", callback_data="tryagain")]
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
            [InlineKeyboardButton("🔔 Join Channel", url=invite)],
            [InlineKeyboardButton("✅ Try Again", callback_data="tryagain")]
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

#----------------- Stats ---------------

@app.on_message(filters.command("stats"))
async def stats(client, message: Message):

    if message.from_user.id not in ADMINS:
        return

    total = len(USERS)

    await message.reply_text(
        f"📊 Bot Statistics\n\n👤 Total Users: {total}"
    )

#--------------- Broadcast ------------

@app.on_message(filters.command("broadcast") & filters.reply)
async def broadcast(client, message: Message):

    if message.from_user.id not in ADMINS:
        return

    msg = message.reply_to_message

    success = 0
    failed = 0

    for user in USERS:

        try:
            await msg.copy(user)
            success += 1

        except:
            failed += 1

    await message.reply_text(
        f"📢 Broadcast Completed\n\n✅ Sent: {success}\n❌ Failed: {failed}"
    )
    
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



# ---------------- ABOUT ----------------

@app.on_callback_query(filters.regex("about"))
async def about_callback(client, query):

    about_text = f"""
‣ 📝 𝐌𝐘 𝐃𝐄𝐓𝐀𝐈𝐋𝐒

• Mʏ Nᴀᴍᴇ : <a href="https://t.me/TGBANALLROBOT">Tɢ Bᴀɴᴀʟʟ Bᴏᴛ⚡️</a>
• Dᴇᴠᴇʟᴏᴘᴇʀ : <a href="{OWNER_LINK}">Cᴏᴅᴇ X🔥</a>
• Lɪʙʀᴀʀʏ : <a href="https://docs.pyrogram.org/">Pʏʀᴏɢʀᴀᴍ⚡️</a>
• Lᴀɴɢᴜᴀɢᴇ : <a href="https://www.python.org/">Pʏᴛʜᴏɴ 𝟹⚡️</a>
• Bᴏᴛ Sᴇʀᴠᴇʀ : <a href="https://heroku.com/">Hᴇʀᴏᴋᴜ⚡️</a>
• Bᴜɪʟᴅ Sᴛᴀᴛᴜs : ᴠ𝟸 [Uʟᴛʀᴀ Fᴀsᴛ]⚡️
"""

    buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("Support", url=SUPPORT_LINK),
            InlineKeyboardButton("Update", url=UPDATE_LINK)
        ],
        [
            InlineKeyboardButton("Cancel", callback_data="cancel"),
            InlineKeyboardButton("Back", callback_data="start")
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





