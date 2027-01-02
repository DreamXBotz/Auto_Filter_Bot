import os
import re
import base64
import logging
import random
import asyncio
import string
import sys
from .pmfilter import auto_filter 
from Script import script
from datetime import datetime, timedelta
from database.refer import referdb
from database.config_db import mdb
from pyrogram.types import LinkPreviewOptions, InlineKeyboardButton, InlineKeyboardMarkup, Message, ReplyKeyboardMarkup, CopyTextButton
from pyrogram import Client, filters, enums, StopPropagation
from pyrogram.errors import FloodWait, MediaEmpty, UserNotParticipant, ChannelInvalid, PeerIdInvalid, UserIsBlocked, InputUserDeactivated
from database.ia_filterdb import Media, Media2, get_file_details, unpack_new_file_id, get_bad_files, save_file
from database.users_chats_db import db
from info import (
    LOG_CHANNEL, IMDB_TEMPLATE, IS_VERIFY, TUTORIAL, TUTORIAL_2, TUTORIAL_3, EMOJI_MODE, REACTIONS,
    VERIFY_IMG, TWO_VERIFY_GAP, UPDATE_CHNL_LNK, PICS, PICS_URL, ADMINS, SUBSCRIPTION, OWNER_LNK , 
    OWNER_UPI_ID, QR_CODE, AUTH_CHANNELS, AUTH_REQ_CHANNELS, FSUB_PICS, THREE_VERIFY_GAP, CUSTOM_FILE_CAPTION,
    COVERX, PROTECT_CONTENT, DELETE_TIME, PREMIUM_STREAM_MODE, STREAM_MODE, SUPPORT_CHAT_ID, REQST_CHANNEL,
    LOG_CHANNEL, SHORTENER_API, SHORTENER_API2, SHORTENER_API3, SHORTENER_WEBSITE, SHORTENER_WEBSITE2, SHORTENER_WEBSITE3,
    TZ
)
from utils import get_settings, save_group_settings, is_subscribed, is_req_subscribed, get_size, get_shortlink, is_check_admin, temp, get_readable_time, get_time, generate_settings_text, clean_filename, get_random_mix_id

logger = logging.getLogger(__name__)

BATCH_FILES = {}
REQUEST_INVITE_LINK_CACHE: dict[int, str] = {}


@Client.on_message(filters.command("start") & filters.incoming)
async def start(client, message):
    try:
        if EMOJI_MODE:
            try:
                asyncio.create_task(message.react(emoji=random.choice(REACTIONS), big=True))
            except Exception:
                asyncio.create_task(message.react(emoji="⚡️"))
                pass
        m = message
        if len(m.command) == 2 and m.command[1].startswith(('notcopy', 'sendall')):
            _, userid, verify_id, file_id = m.command[1].split("_", 3)
            user_id = int(userid)
            grp_id = temp.VERIFICATIONS.get(user_id, 0)
            settings = await get_settings(grp_id)         
            verify_id_info = await db.get_verify_id_info(user_id, verify_id)
            if not verify_id_info or verify_id_info["verified"]:
                return await message.reply(script.LINK_EXPIRED_TXT)  

            if await db.user_verified(user_id):
                key = "third_time_verified"
            else:
                key = "second_time_verified" if await db.is_user_verified(user_id) else "last_verified"
            current_time = datetime.now(tz=TZ)
            await db.update_notcopy_user(user_id, {key:current_time})
            await db.update_verify_id_info(user_id, verify_id, {"verified":True})
            if key == "third_time_verified": 
                num = 3 
            else: 
                num =  2 if key == "second_time_verified" else 1 
            if key == "third_time_verified": 
                msg = script.THIRDT_VERIFY_COMPLETE_TEXT
            else:
                msg = script.SECOND_VERIFY_COMPLETE_TEXT if key == "second_time_verified" else script.VERIFY_COMPLETE_TEXT
            if message.command[1].startswith('sendall'):
                verifiedfiles = f"https://telegram.me/{temp.U_NAME}?start=allfiles_{grp_id}_{file_id}"
            else:
                verifiedfiles = f"https://telegram.me/{temp.U_NAME}?start=file_{grp_id}_{file_id}"
            await client.send_message(settings['log'], script.VERIFIED_LOG_TEXT.format(m.from_user.mention, user_id, datetime.now(TZ).strftime('%d %B %Y'), num))
            btn = [[
                InlineKeyboardButton("✅ ᴄʟɪᴄᴋ ʜᴇʀᴇ ᴛᴏ ɢᴇᴛ ꜰɪʟᴇ ✅", url=verifiedfiles),
            ]]
            reply_markup = InlineKeyboardMarkup(btn)
            dlt=await m.reply_photo(
                photo=(VERIFY_IMG),
                caption=msg.format(message.from_user.mention, get_readable_time(TWO_VERIFY_GAP)),
                reply_markup=reply_markup,
                parse_mode=enums.ParseMode.HTML
            )

            await asyncio.sleep(300)
            await dlt.delete()
            return         
        if message.chat.type in [enums.ChatType.GROUP, enums.ChatType.SUPERGROUP]:
            buttons = [[
                        InlineKeyboardButton('❤️ ᴀᴅᴅ ᴍᴇ ᴛᴏ ʏᴏᴜʀ ɢʀᴏᴜᴘ ❤️', url=f'http://t.me/{temp.U_NAME}?startgroup=true')
                    ],[
                        InlineKeyboardButton('🍁 Update Channel 🍁', url=UPDATE_CHNL_LNK)
                      ]]
            reply_markup = InlineKeyboardMarkup(buttons)
            await message.reply(script.GSTART_TXT.format(message.from_user.mention if message.from_user else message.chat.title, temp.U_NAME, temp.B_NAME), reply_markup=reply_markup, link_preview_options=LinkPreviewOptions(is_disabled=True))

            await asyncio.sleep(2) 
            if not await db.get_chat(message.chat.id):
                total=await client.get_chat_members_count(message.chat.id)
                await client.send_message(LOG_CHANNEL, script.LOG_TEXT_G.format(message.chat.title, message.chat.id, total, "Unknown"))       
                await db.add_chat(message.chat.id, message.chat.title)
            return 
        if not await db.is_user_exist(message.from_user.id):
            await db.add_user(message.from_user.id, message.from_user.first_name)
            await client.send_message(LOG_CHANNEL, script.LOG_TEXT_P.format(message.from_user.id, message.from_user.mention))
        if len(message.command) != 2:
            buttons = [[
                        InlineKeyboardButton('🔰 ᴀᴅᴅ ᴍᴇ ᴛᴏ ʏᴏᴜʀ ɢʀᴏᴜᴘ 🔰', url=f'http://t.me/{temp.U_NAME}?startgroup=true')
                    ],[
                        InlineKeyboardButton(' ʜᴇʟᴘ 📢', callback_data='help'),
                        InlineKeyboardButton(' ᴀʙᴏᴜᴛ 📖', callback_data='about')
                    ],[
                        InlineKeyboardButton('ᴛᴏᴘ sᴇᴀʀᴄʜɪɴɢ ⭐', callback_data="topsearch"),
                        InlineKeyboardButton('ᴜᴘɢʀᴀᴅᴇ 🎟', callback_data="premium_info"),
                    ]]
            reply_markup = InlineKeyboardMarkup(buttons)
            current_time = datetime.now(TZ)
            curr_time = current_time.hour        
            if curr_time < 12:
                gtxt = "ɢᴏᴏᴅ ᴍᴏʀɴɪɴɢ 🌞" 
            elif curr_time < 17:
                gtxt = "ɢᴏᴏᴅ ᴀғᴛᴇʀɴᴏᴏɴ 🌓" 
            elif curr_time < 21:
                gtxt = "ɢᴏᴏᴅ ᴇᴠᴇɴɪɴɢ 🌘"
            else:
                gtxt = "ɢᴏᴏᴅ ɴɪɢʜᴛ 🌑"
            if len(PICS) == 1:
                PIC = PICS[0]
            else:
                try:      
                    PIC = f"{random.choice(PICS_URL)}?r={get_random_mix_id()}"
                except Exception:
                    PIC = random.choice(PICS)
            try:
                await message.reply_photo(
                    photo=PIC,
                    caption=script.START_TXT.format(message.from_user.mention, gtxt, temp.U_NAME, temp.B_NAME),
                    reply_markup=reply_markup,
                    parse_mode=enums.ParseMode.HTML
                )
            except Exception:
                await message.reply_text(
                    text=script.START_TXT.format(message.from_user.mention, gtxt, temp.U_NAME, temp.B_NAME),
                    reply_markup=reply_markup,
                    parse_mode=enums.ParseMode.HTML
                )
            return

        if len(message.command) == 2 and message.command[1] in ["subscribe", "error", "okay", "help"]:
            buttons = [[
                        InlineKeyboardButton('🔰 ᴀᴅᴅ ᴍᴇ ᴛᴏ ʏᴏᴜʀ ɢʀᴏᴜᴘ 🔰', url=f'http://t.me/{temp.U_NAME}?startgroup=true')
                    ],[
                        InlineKeyboardButton(' ʜᴇʟᴘ 📢', callback_data='help'),
                        InlineKeyboardButton(' ᴀʙᴏᴜᴛ 📖', callback_data='about')
                    ],[
                        InlineKeyboardButton('ᴛᴏᴘ sᴇᴀʀᴄʜɪɴɢ ⭐', callback_data="topsearch"),
                        InlineKeyboardButton('ᴜᴘɢʀᴀᴅᴇ 🎟', callback_data="premium_info"),
                    ]]
            reply_markup = InlineKeyboardMarkup(buttons)
            current_time = datetime.now(TZ)
            curr_time = current_time.hour        
            if curr_time < 12:
                gtxt = "ɢᴏᴏᴅ ᴍᴏʀɴɪɴɢ 🌞" 
            elif curr_time < 17:
                gtxt = "ɢᴏᴏᴅ ᴀғᴛᴇʀɴᴏᴏɴ 🌓" 
            elif curr_time < 21:
                gtxt = "ɢᴏᴏᴅ ᴇᴠᴇɴɪɴɢ 🌘"
            else:
                gtxt = "ɢᴏᴏᴅ ɴɪɢʜᴛ 🌑"
            if len(PICS) == 1:
                PIC = PICS[0]
            else:
                try:
                    PIC = f"{random.choice(PICS_URL)}?r={get_random_mix_id()}"
                except Exception:
                    PIC = random.choice(PICS)
            try:
                await message.reply_photo(
                    photo=PIC,
                    caption=script.START_TXT.format(message.from_user.mention, gtxt, temp.U_NAME, temp.B_NAME),
                    reply_markup=reply_markup,
                    parse_mode=enums.ParseMode.HTML
                )
            except Exception:
                await message.reply_text(
                    text=script.START_TXT.format(message.from_user.mention, gtxt, temp.U_NAME, temp.B_NAME),
                    reply_markup=reply_markup,
                    parse_mode=enums.ParseMode.HTML
                )
            return
        if message.command[1].startswith("reff_"):
            try:
                user_id = int(message.command[1].split("_")[1])
            except ValueError:
                await message.reply_text("<b>‼️ ɪɴᴠᴀʟɪᴅ ʀᴇꜰᴇʀ!</b>")
                return
            if user_id == message.from_user.id:
                await message.reply_text(script.REFER_SELF_ALRT)
                return
            if referdb.is_user_in_list(message.from_user.id):
                await message.reply_text(script.REFER_ALREADY_ALRT)
                return
            if await db.is_user_exist(message.from_user.id): 
                await message.reply_text(script.REFER_ALREADY_JOINED_ALRT)
                return 
            try:
                uss = await client.get_users(user_id)
            except Exception:
                return 	    
            referdb.add_user(message.from_user.id)
            fromuse = referdb.get_refer_points(user_id) + 10
            if fromuse == 100:
                referdb.add_refer_points(user_id, 0) 
                await message.reply_text(script.REFER_INVITED_ALRT.format(uss.mention))		    
                await client.send_message(chat_id=user_id, text=script.REFER_CONGRATS_ALRT.format(message.from_user.mention)) 	
                seconds = 2592000
                if seconds > 0:
                    expiry_time = datetime.now() + timedelta(seconds=seconds)
                    user_data = {"id": user_id, "expiry_time": expiry_time}  # Using "id" instead of "user_id"  
                    await db.update_user(user_data)  # Use the update_user method to update or insert user data		    
                    await client.send_message(
                        chat_id=user_id,
                        text=f"<b>Hᴇʏ {uss.mention}\n\nYᴏᴜ ɢᴏᴛ 1 ᴍᴏɴᴛʜ ᴘʀᴇᴍɪᴜᴍ sᴜʙsᴄʀɪᴘᴛɪᴏɴ ʙʏ ɪɴᴠɪᴛɪɴɢ 10 ᴜsᴇʀs ❗</b>",
                        link_preview_options=LinkPreviewOptions(is_disabled=True)              
                    )
                for admin in ADMINS:
                    await client.send_message(chat_id=admin, text=f"Sᴜᴄᴄᴇss ғᴜʟʟʏ ᴛᴀsᴋ ᴄᴏᴍᴘʟᴇᴛᴇᴅ ʙʏ ᴛʜɪs ᴜsᴇʀ:\n\nuser Nᴀᴍᴇ: {uss.mention}\n\nUsᴇʀ ɪᴅ: {uss.id}!")	
            else:
                referdb.add_refer_points(user_id, fromuse)
                await message.reply_text(script.REFER_INVITED_ALRT.format(uss.mention))
                await client.send_message(user_id, script.REFER_CONGRATS_ALRT.format(message.from_user.mention))
            return

        if len(message.command) == 2 and message.command[1] in ["premium"]:
            buttons = [[
                        InlineKeyboardButton('📲 ꜱᴇɴᴅ ᴘᴀʏᴍᴇɴᴛ ꜱᴄʀᴇᴇɴꜱʜᴏᴛ', url=OWNER_LNK)
                      ],[
                        InlineKeyboardButton('UPI ID Copy Karein ??', copy_text=CopyTextButton(text=OWNER_UPI_ID), style=enums.ButtonStyle.PRIMARY)
                      ],[
                        InlineKeyboardButton('❌ ᴄʟᴏꜱᴇ ❌', callback_data='close_data', style=enums.ButtonStyle.DANGER)
                      ]]
            reply_markup = InlineKeyboardMarkup(buttons)
            await message.reply_photo(
                photo=(SUBSCRIPTION),
                caption=script.PREPLANS_TXT.format(message.from_user.mention, OWNER_UPI_ID, QR_CODE),
                reply_markup=reply_markup,
                parse_mode=enums.ParseMode.HTML
            )
            return  

        if len(message.command) == 2 and message.command[1].startswith('getfile'):
            movies = message.command[1].split("-", 1)[1] 
            movie = movies.replace('-',' ')
            message.text = movie 
            await auto_filter(client, message)
            raise StopPropagation

        data = message.command[1]
        try:
            _, grp_id, file_id = data.split("_", 2)
            grp_id = int(grp_id)
        except Exception:
            grp_id = 0
            file_id = data

        decoded_file_id = file_id
        if not data.startswith("allfiles"):
            try:
                raw = base64.urlsafe_b64decode(file_id + "=" * (-len(file_id) % 4))
                sep = raw.find(b"_")
                if sep != -1:
                    decoded_file_id = raw[sep + 1:].decode("latin1")
            except Exception:
                pass

        file_details_task = asyncio.create_task(get_file_details(decoded_file_id))
        if not await db.has_premium_access(message.from_user.id): 
            try:
                btn = []
                chat = grp_id
                settings      = await get_settings(chat)
                fsub_channels = list(dict.fromkeys((settings.get('fsub', []) if settings else [])+ AUTH_CHANNELS)) 

                if fsub_channels and AUTH_REQ_CHANNELS:
                    res1, res2 = await asyncio.gather(
                        is_subscribed(client, message.from_user.id, fsub_channels),
                        is_req_subscribed(client, message.from_user.id, AUTH_REQ_CHANNELS)
                    )
                    btn += res1 + res2
                elif fsub_channels:
                    btn += await is_subscribed(client, message.from_user.id, fsub_channels)
                elif AUTH_REQ_CHANNELS:
                    btn += await is_req_subscribed(client, message.from_user.id, AUTH_REQ_CHANNELS)
                if btn:
                    if len(message.command) > 1 and "_" in message.command[1]:
                        kk, file_id = message.command[1].split("_", 1)
                        btn.append([
                            InlineKeyboardButton("♻️ ᴛʀʏ ᴀɢᴀɪɴ ♻️", callback_data=f"checksub#{kk}#{file_id}")
                        ])
                    reply_markup = InlineKeyboardMarkup(btn)
                    photo = random.choice(FSUB_PICS) if FSUB_PICS else "https://graph.org/file/7478ff3eac37f4329c3d8.jpg"
                    caption = script.FORCESUB_TXT.format(message.from_user.mention)
                    await message.reply_photo(
                        photo=photo,
                        caption=caption,
                        reply_markup=reply_markup,
                        parse_mode=enums.ParseMode.HTML
                    )
                    return

            except Exception as e:
                logger.error(f"❗️ Force Sub Error:\n\n{repr(e)}")

        user_id = m.from_user.id
        if not await db.has_premium_access(user_id):
            try:
                grp_id = int(grp_id)
                settings = await get_settings(grp_id)
                if settings.get("is_verify", IS_VERIFY):
                    user_verified, is_second_shortener, is_third_shortener = await asyncio.gather(
                        db.is_user_verified(user_id),
                        db.use_second_shortener(user_id, settings.get('verify_time', TWO_VERIFY_GAP)),
                        db.use_third_shortener(user_id, settings.get('third_verify_time', THREE_VERIFY_GAP))
                    )
                    if not user_verified or is_second_shortener or is_third_shortener:
                        verify_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=7))
                        await db.create_verify_id(user_id, verify_id)
                        temp.VERIFICATIONS[user_id] = grp_id
                        if message.command[1].startswith('allfiles'):
                            verify = await get_shortlink(f"https://telegram.me/{temp.U_NAME}?start=sendall_{user_id}_{verify_id}_{file_id}", grp_id, is_second_shortener, is_third_shortener)
                        else:
                            verify = await get_shortlink(f"https://telegram.me/{temp.U_NAME}?start=notcopy_{user_id}_{verify_id}_{file_id}", grp_id, is_second_shortener, is_third_shortener)
                        if is_third_shortener:
                            howtodownload = settings.get('tutorial_3', TUTORIAL_3)
                        else:
                            howtodownload = settings.get('tutorial_2', TUTORIAL_2) if is_second_shortener else settings.get('tutorial', TUTORIAL)
                        buttons = [[
                            InlineKeyboardButton(text="♻️ ᴄʟɪᴄᴋ ʜᴇʀᴇ ᴛᴏ ᴠᴇʀɪꜰʏ ♻️", url=verify)
                        ],[
                            InlineKeyboardButton(text="⁉️ ʜᴏᴡ ᴛᴏ ᴠᴇʀɪꜰʏ ⁉️", url=howtodownload)
                        ]]
                        reply_markup=InlineKeyboardMarkup(buttons)
                        if await db.user_verified(user_id): 
                            msg = script.THIRDT_VERIFICATION_TEXT
                        else:            
                            msg = script.SECOND_VERIFICATION_TEXT if is_second_shortener else script.VERIFICATION_TEXT
                        n=await m.reply_text(
                            text=msg.format(message.from_user.mention),
                            protect_content = True,
                            reply_markup=reply_markup,
                            parse_mode=enums.ParseMode.HTML
                        )
                        await asyncio.sleep(300) 
                        await n.delete()
                        await m.delete()
                        return
            except Exception as e:
                logger.error("Error In Verification: %s", e)
                pass

        files_ = await file_details_task
        if data.startswith("allfiles"):
            try:
                files = temp.GETALL.get(file_id)
                if not files:
                    return await message.reply('<b><i>ɴᴏ ꜱᴜᴄʜ ꜰɪʟᴇ ᴇxɪꜱᴛꜱ !</b></i>')
                send_allfiles = []
                cover = None
                for file in files:
                    file_id = file.file_id
                    files_ = await get_file_details(file_id)
                    files1 = files_[0]
                    title = clean_filename(files1.file_name)
                    cover = files1.cover
                    size = get_size(files1.file_size)
                    f_caption = files1.caption
                    settings = await get_settings(int(grp_id))
                    DREAMX_CAPTION = settings.get('caption', CUSTOM_FILE_CAPTION)
                    if DREAMX_CAPTION:
                        try:
                            f_caption=DREAMX_CAPTION.format(file_name= '' if title is None else title, file_size='' if size is None else size, file_caption='' if f_caption is None else f_caption)
                        except Exception as e :
                    if DREAMX_CAPTION:
                        try:
                            f_caption = DREAMX_CAPTION.format(
                                file_name='' if title is None else title,
                                file_size='' if size is None else size,
                                file_caption='' if f_caption is None else f_caption
                            )
                        except Exception as e:
                            logger.warning("Failed to format caption: %s", e)
                            f_caption = clean_filename(files1.file_name)
