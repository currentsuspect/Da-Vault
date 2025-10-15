# Da Vault Media Downloader Bot
# Custom built for private channel media access
# Built with ❤️ for secure media downloading

import os
import shutil
import psutil
import asyncio
import signal
import sys
from time import time
from aiohttp import web

from pyleaves import Leaves
from pyrogram.enums import ParseMode
from pyrogram import Client, filters, idle
from pyrogram.errors import PeerIdInvalid, BadRequest
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

from helpers.utils import (
    processMediaGroup,
    progressArgs,
    send_media
)

from helpers.files import (
    get_download_path,
    fileSizeLimit,
    get_readable_file_size,
    get_readable_time,
    cleanup_download
)

from helpers.msg import (
    getChatMsgID,
    get_file_name,
    get_parsed_msg
)

from config import PyroConf
from logger import LOGGER

# Initialize the Da Vault bot client
bot = Client(
    "da_vault_bot",
    api_id=PyroConf.API_ID,
    api_hash=PyroConf.API_HASH,
    bot_token=PyroConf.BOT_TOKEN,
    workers=1000,
    parse_mode=ParseMode.MARKDOWN,
)

# Client for user session
user = Client("user_session", workers=1000, session_string=PyroConf.SESSION_STRING)

RUNNING_TASKS = set()

def track_task(coro):
    task = asyncio.create_task(coro)
    RUNNING_TASKS.add(task)
    def _remove(_):
        RUNNING_TASKS.discard(task)
    task.add_done_callback(_remove)
    return task

# Health check endpoint for cloud deployment
async def health_check(request):
    """Health check endpoint for cloud platforms"""
    return web.json_response({
        "status": "healthy",
        "bot_running": bot.is_connected if 'bot' in globals() else False,
        "user_running": user.is_connected if 'user' in globals() else False,
        "uptime": get_readable_time(time() - PyroConf.BOT_START_TIME),
        "active_tasks": len([t for t in RUNNING_TASKS if not t.done()])
    })

async def start_web_server():
    """Start web server for health checks"""
    app = web.Application()
    app.router.add_get('/health', health_check)
    app.router.add_get('/', health_check)
    
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.getenv('PORT', 8000))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    LOGGER(__name__).info(f"Health check server started on port {port}")


@bot.on_message(filters.command("start") & filters.private)
async def start(_, message: Message):
    welcome_text = (
        "🔐 **Welcome to Da Vault!**\n\n"
        "Your personal media extraction bot for private channels.\n"
        "I can bypass download restrictions and grab any media from Telegram posts.\n\n"
        "**How to use:**\n"
        "• Send me any Telegram post link\n"
        "• Use `/dl <link>` for direct downloads\n"
        "• Reply to messages with `/dl`\n\n"
        "**Features:**\n"
        "• 🚫 Bypasses download restrictions\n"
        "• 📱 Works with private channels\n"
        "• 🎬 Supports all media types\n"
        "• ⚡ Fast and reliable\n\n"
        "Ready to unlock restricted content? Send me a link! 🔓"
    )

    markup = InlineKeyboardMarkup(
        [[InlineKeyboardButton("🔓 Da Vault", url="https://t.me/da_vault_bot")]]
    )
    await message.reply(welcome_text, reply_markup=markup, disable_web_page_preview=True)


@bot.on_message(filters.command("help") & filters.private)
async def help_command(_, message: Message):
    help_text = (
        "🔐 **Da Vault Help & Commands**\n\n"
        "**🚀 Download Media**\n"
        "• Send any Telegram post link directly\n"
        "• Use `/dl <link>` for specific downloads\n"
        "• Reply to messages with `/dl`\n\n"
        "**📦 Batch Downloads**\n"
        "• `/bdl start_link end_link` for multiple posts\n"
        "• Example: `/bdl https://t.me/channel/100 https://t.me/channel/120`\n"
        "• Downloads all posts from ID 100 to 120\n\n"
        "**⚙️ Management Commands**\n"
        "• `/stats` - View bot performance stats\n"
        "• `/logs` - Download bot logs\n"
        "• `/killall` - Cancel all running downloads\n\n"
        "**🔓 Special Features**\n"
        "• Bypasses download restrictions\n"
        "• Works with private channels\n"
        "• Supports all media types\n"
        "• Fast and reliable downloads\n\n"
        "**Examples:**\n"
        "• `https://t.me/private_channel/123`\n"
        "• `/dl https://t.me/restricted_channel/456`"
    )
    
    markup = InlineKeyboardMarkup(
        [[InlineKeyboardButton("🔓 Da Vault", url="https://t.me/da_vault_bot")]]
    )
    await message.reply(help_text, reply_markup=markup, disable_web_page_preview=True)


async def handle_download(bot: Client, message: Message, post_url: str):
    """Handle media download with comprehensive error handling"""
    progress_message = None
    media_path = None
    
    try:
        # Validate URL format
        if not post_url.startswith("https://t.me/"):
            await message.reply("**❌ Invalid URL format. Please provide a valid Telegram post URL.**")
            return
        
        # Cut off URL at '?' if present
        if "?" in post_url:
            post_url = post_url.split("?", 1)[0]

        # Parse URL and get message
        try:
            chat_id, message_id = getChatMsgID(post_url)
        except ValueError as e:
            await message.reply(f"**❌ Invalid post URL: {str(e)}**")
            return

        # Check if user client is available
        if not user.is_connected:
            await message.reply("**❌ User session not connected. Please restart the bot.**")
            return

        # Get the message
        try:
            chat_message = await user.get_messages(chat_id=chat_id, message_ids=message_id)
        except Exception as e:
            LOGGER(__name__).error(f"Failed to get message: {e}")
            await message.reply("**❌ Could not access the message. Make sure the user client is part of the chat.**")
            return

        if not chat_message:
            await message.reply("**❌ Message not found or deleted.**")
            return

        LOGGER(__name__).info(f"Downloading media from URL: {post_url}")

        # Check file size limits
        if chat_message.document or chat_message.video or chat_message.audio:
            try:
                file_size = (
                    chat_message.document.file_size
                    if chat_message.document
                    else chat_message.video.file_size
                    if chat_message.video
                    else chat_message.audio.file_size
                )

                if not await fileSizeLimit(
                    file_size, message, "download", user.me.is_premium
                ):
                    return
            except Exception as e:
                LOGGER(__name__).warning(f"Could not check file size: {e}")

        # Parse text content
        try:
            parsed_caption = await get_parsed_msg(
                chat_message.caption or "", chat_message.caption_entities
            )
            parsed_text = await get_parsed_msg(
                chat_message.text or "", chat_message.entities
            )
        except Exception as e:
            LOGGER(__name__).warning(f"Could not parse text content: {e}")
            parsed_caption = chat_message.caption or ""
            parsed_text = chat_message.text or ""

        # Handle media groups
        if chat_message.media_group_id:
            try:
                start_time = time()
                progress_message = await message.reply("**📸 Processing media group...**")
                
                if not await processMediaGroup(chat_message, bot, message):
                    await message.reply(
                        "**❌ Could not extract any valid media from the media group.**"
                    )
                    return
                
                # Send completion notification for media groups
                completion_time = get_readable_time(int(time() - start_time))
                success_msg = (
                    f"✅ **Media Group Complete!**\n"
                    f"📸 **Type:** Media Group (Multiple Items)\n"
                    f"⏱️ **Time:** {completion_time}\n"
                    f"🔓 **All content unlocked successfully!**"
                )
                await message.reply(success_msg)
                return
            except Exception as e:
                LOGGER(__name__).error(f"Media group processing failed: {e}")
                await message.reply("**❌ Failed to process media group.**")
                return

        # Handle single media
        elif chat_message.media:
            start_time = time()
            progress_message = await message.reply("**🔓 Unlocking content...**")

            try:
                filename = get_file_name(message_id, chat_message)
                download_path = get_download_path(message.id, filename)

                # Download with timeout
                media_path = await asyncio.wait_for(
                    chat_message.download(
                        file_name=download_path,
                        progress=Leaves.progress_for_pyrogram,
                        progress_args=progressArgs(
                            "🔓 Unlocking Content", progress_message, start_time
                        ),
                    ),
                    timeout=300  # 5 minute timeout
                )

                LOGGER(__name__).info(f"Downloaded media: {media_path}")

                # Determine media type
                media_type = (
                    "photo"
                    if chat_message.photo
                    else "video"
                    if chat_message.video
                    else "audio"
                    if chat_message.audio
                    else "document"
                )
                
                # Send media
                await send_media(
                    bot,
                    message,
                    media_path,
                    media_type,
                    parsed_caption,
                    progress_message,
                    start_time,
                )
                
                # Send completion notification for single downloads
                completion_time = get_readable_time(int(time() - start_time))
                success_msg = (
                    f"✅ **Download Complete!**\n"
                    f"📁 **File:** `{filename}`\n"
                    f"⏱️ **Time:** {completion_time}\n"
                    f"🔓 **Content unlocked successfully!**"
                )
                await message.reply(success_msg)

            except asyncio.TimeoutError:
                await message.reply("**❌ Download timeout. The file might be too large or slow to download.**")
                return
            except Exception as e:
                LOGGER(__name__).error(f"Download failed: {e}")
                await message.reply("**❌ Download failed. Please try again.**")
                return
            finally:
                # Cleanup
                if media_path:
                    cleanup_download(media_path)
                if progress_message:
                    try:
                        await progress_message.delete()
                    except Exception:
                        pass

        # Handle text content
        elif chat_message.text or chat_message.caption:
            try:
                await message.reply(parsed_text or parsed_caption)
            except Exception as e:
                LOGGER(__name__).error(f"Failed to send text: {e}")
                await message.reply("**❌ Failed to send text content.**")
        else:
            await message.reply("**❌ No media or text found in the post URL.**")

    except (PeerIdInvalid, BadRequest, KeyError) as e:
        LOGGER(__name__).error(f"Access denied: {e}")
        await message.reply("**❌ Access denied. Make sure the user client is part of the chat.**")
    except Exception as e:
        LOGGER(__name__).error(f"Unexpected error in handle_download: {e}")
        await message.reply("**❌ An unexpected error occurred. Please try again.**")
    finally:
        # Ensure cleanup
        if media_path and os.path.exists(media_path):
            cleanup_download(media_path)


@bot.on_message(filters.command("dl") & filters.private)
async def download_media(bot: Client, message: Message):
    if len(message.command) < 2:
        await message.reply("**Provide a post URL after the /dl command.**")
        return

    post_url = message.command[1]
    await track_task(handle_download(bot, message, post_url))


async def handle_batch_download(bot: Client, message: Message, post_url: str, progress_callback=None):
    """Handle single download for batch processing - returns media info instead of sending"""
    try:
        # Validate URL format
        if not post_url.startswith("https://t.me/"):
            return None, f"Invalid URL format: {post_url}"
        
        # Cut off URL at '?' if present
        if "?" in post_url:
            post_url = post_url.split("?", 1)[0]

        # Parse URL and get message
        try:
            chat_id, message_id = getChatMsgID(post_url)
        except ValueError as e:
            return None, f"Invalid post URL: {str(e)}"

        # Check if user client is available
        if not user.is_connected:
            return None, "User session not connected"

        # Get the message
        try:
            chat_message = await user.get_messages(chat_id=chat_id, message_ids=message_id)
        except Exception as e:
            return None, f"Could not access message: {e}"

        if not chat_message:
            return None, "Message not found or deleted"

        # Check file size limits
        if chat_message.document or chat_message.video or chat_message.audio:
            try:
                file_size = (
                    chat_message.document.file_size
                    if chat_message.document
                    else chat_message.video.file_size
                    if chat_message.video
                    else chat_message.audio.file_size
                )

                if not await fileSizeLimit(
                    file_size, message, "download", user.me.is_premium
                ):
                    return None, "File size exceeds limit"
            except Exception as e:
                LOGGER(__name__).warning(f"Could not check file size: {e}")

        # Parse text content
        try:
            parsed_caption = await get_parsed_msg(
                chat_message.caption or "", chat_message.caption_entities
            )
            parsed_text = await get_parsed_msg(
                chat_message.text or "", chat_message.entities
            )
        except Exception as e:
            LOGGER(__name__).warning(f"Could not parse text content: {e}")
            parsed_caption = chat_message.caption or ""
            parsed_text = chat_message.text or ""

        # Handle media groups
        if chat_message.media_group_id:
            try:
                media_group_messages = await chat_message.get_media_group()
                valid_media = []
                group_caption = parsed_caption or parsed_text or ""
                
                for msg in media_group_messages:
                    if msg.photo or msg.video or msg.document or msg.audio:
                        valid_media.append({
                            'type': 'media_group_item',
                            'message': msg,
                            'caption': await get_parsed_msg(msg.caption or "", msg.caption_entities)
                        })
                
                if valid_media:
                    return {
                        'type': 'media_group', 
                        'items': valid_media,
                        'group_caption': group_caption
                    }, None
                else:
                    return None, "No valid media in group"
            except Exception as e:
                return None, f"Media group processing failed: {e}"

        # Handle single media
        elif chat_message.media:
            try:
                filename = get_file_name(message_id, chat_message)
                download_path = get_download_path(message.id, filename)

                # Download with timeout
                media_path = await asyncio.wait_for(
                    chat_message.download(
                        file_name=download_path,
                        progress=Leaves.progress_for_pyrogram,
                        progress_args=progress_callback or ("🔓 Downloading", None, time()),
                    ),
                    timeout=300  # 5 minute timeout
                )

                # Determine media type
                media_type = (
                    "photo"
                    if chat_message.photo
                    else "video"
                    if chat_message.video
                    else "audio"
                    if chat_message.audio
                    else "document"
                )
                
                return {
                    'type': 'single_media',
                    'media_path': media_path,
                    'media_type': media_type,
                    'caption': parsed_caption
                }, None

            except asyncio.TimeoutError:
                return None, "Download timeout"
            except Exception as e:
                return None, f"Download failed: {e}"

        # Handle text content
        elif chat_message.text or chat_message.caption:
            return {
                'type': 'text',
                'content': parsed_text or parsed_caption
            }, None
        else:
            return None, "No media or text found"

    except Exception as e:
        LOGGER(__name__).error(f"Error in handle_batch_download: {e}")
        return None, f"Unexpected error: {e}"

@bot.on_message(filters.command("bdl") & filters.private)
async def download_range(bot: Client, message: Message):
    args = message.text.split()

    if len(args) != 3 or not all(arg.startswith("https://t.me/") for arg in args[1:]):
        await message.reply(
            "🚀 **Batch Download Process**\n"
            "`/bdl start_link end_link`\n\n"
            "💡 **Example:**\n"
            "`/bdl https://t.me/mychannel/100 https://t.me/mychannel/120`"
        )
        return

    try:
        start_chat, start_id = getChatMsgID(args[1])
        end_chat,   end_id   = getChatMsgID(args[2])
    except Exception as e:
        return await message.reply(f"**❌ Error parsing links:\n{e}**")

    if start_chat != end_chat:
        return await message.reply("**❌ Both links must be from the same channel.**")
    if start_id > end_id:
        return await message.reply("**❌ Invalid range: start ID cannot exceed end ID.**")

    try:
        await user.get_chat(start_chat)
    except Exception:
        pass

    prefix = args[1].rsplit("/", 1)[0]
    total_posts = end_id - start_id + 1
    
    # Create progress message
    progress_msg = await message.reply(f"📥 **Batch Download Progress**\n`0/{total_posts} posts processed`")

    downloaded = skipped = failed = 0
    collected_media = []
    temp_files = []

    try:
        for i, msg_id in enumerate(range(start_id, end_id + 1), 1):
            url = f"{prefix}/{msg_id}"
            
            # Update progress
            try:
                await progress_msg.edit_text(f"📥 **Batch Download Progress**\n`{i}/{total_posts} posts processed`\n\n✅ Downloaded: {downloaded} | ⏭️ Skipped: {skipped} | ❌ Failed: {failed}")
            except Exception:
                pass  # Continue even if progress update fails
            
            try:
                # Check if message exists
                chat_msg = await user.get_messages(chat_id=start_chat, message_ids=msg_id)
                if not chat_msg:
                    skipped += 1
                    continue

                has_media = bool(chat_msg.media_group_id or chat_msg.media)
                has_text  = bool(chat_msg.text or chat_msg.caption)
                if not (has_media or has_text):
                    skipped += 1
                    continue

                # Download the content
                result, error = await handle_batch_download(bot, message, url)
                
                if result:
                    collected_media.append(result)
                    downloaded += 1
                    
                    # Track temp files for cleanup
                    if result.get('type') == 'single_media' and result.get('media_path'):
                        temp_files.append(result['media_path'])
                else:
                    failed += 1
                    LOGGER(__name__).warning(f"Failed to download {url}: {error}")

            except asyncio.CancelledError:
                await progress_msg.delete()
                return await message.reply(f"**❌ Batch canceled** after processing `{i-1}/{total_posts}` posts.")
            except Exception as e:
                failed += 1
                LOGGER(__name__).error(f"Error at {url}: {e}")

            # Small delay to avoid rate limiting
            await asyncio.sleep(1)

        # Update final progress
        await progress_msg.edit_text(f"📥 **Batch Download Complete!**\n`{total_posts} posts processed`\n\n✅ Downloaded: {downloaded} | ⏭️ Skipped: {skipped} | ❌ Failed: {failed}\n\n📤 **Sending media...**")

        # Send collected media
        if collected_media:
            await send_batch_media(bot, message, collected_media)
            
            # Send completion notification
            completion_msg = (
                "🎉 **BATCH DOWNLOAD COMPLETE!** 🎉\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"📊 **Total Posts Processed:** `{total_posts}`\n"
                f"✅ **Successfully Downloaded:** `{downloaded}` posts\n"
                f"⏭️ **Skipped (No Content):** `{skipped}` posts\n"
                f"❌ **Failed:** `{failed}` posts\n"
                f"📤 **Media Items Sent:** `{len(collected_media)}`\n\n"
                "🔓 **All restricted content has been unlocked!**\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
            )
            await message.reply(completion_msg)
        else:
            # No media was collected
            no_content_msg = (
                "⚠️ **BATCH COMPLETE - NO CONTENT FOUND**\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"📊 **Total Posts Processed:** `{total_posts}`\n"
                f"⏭️ **Skipped (No Content):** `{skipped}` posts\n"
                f"❌ **Failed:** `{failed}` posts\n\n"
                "💡 **No media or text content was found in the specified range.**\n"
                "Try a different range or check if the posts contain content.\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
            )
            await message.reply(no_content_msg)
        
        # Update progress message with final status
        await progress_msg.edit_text(
            "**✅ Batch Process Complete!**\n"
            "━━━━━━━━━━━━━━━━━━━\n"
            f"📥 **Downloaded** : `{downloaded}` post(s)\n"
            f"⏭️ **Skipped**    : `{skipped}` (no content)\n"
            f"❌ **Failed**     : `{failed}` error(s)\n"
            f"📤 **Sent**       : `{len(collected_media)}` media items\n\n"
            "🎉 **Check above for detailed results!**"
        )

    except Exception as e:
        LOGGER(__name__).error(f"Batch download error: {e}")
        await message.reply(f"**❌ Batch download failed: {e}**")
    finally:
        # Cleanup temp files
        for temp_file in temp_files:
            if temp_file and os.path.exists(temp_file):
                cleanup_download(temp_file)

async def send_batch_media(bot: Client, message: Message, collected_media: list):
    """Send collected media in batches with proper organization"""
    try:
        # Group media by type for efficient sending
        media_groups = []
        single_media = []
        text_messages = []
        
        for item in collected_media:
            if item['type'] == 'media_group':
                media_groups.append(item)
            elif item['type'] == 'single_media':
                single_media.append(item)
            elif item['type'] == 'text':
                text_messages.append(item)
        
        LOGGER(__name__).info(f"Sending batch: {len(text_messages)} text, {len(media_groups)} groups, {len(single_media)} single media")
        
        # Send text messages first
        for text_item in text_messages:
            try:
                await message.reply(text_item['content'])
                await asyncio.sleep(0.5)  # Small delay between messages
            except Exception as e:
                LOGGER(__name__).error(f"Failed to send text: {e}")
        
        # Send media groups
        for group_item in media_groups:
            try:
                # Send group caption first if it exists
                if group_item.get('group_caption'):
                    await message.reply(f"📸 **Media Group:**\n{group_item['group_caption']}")
                    await asyncio.sleep(0.5)
                
                # Process the media group
                await process_batch_media_group(bot, message, group_item)
                await asyncio.sleep(1)  # Delay between groups
            except Exception as e:
                LOGGER(__name__).error(f"Failed to send media group: {e}")
        
        # Send single media items
        for media_item in single_media:
            try:
                await send_media(
                    bot,
                    message,
                    media_item['media_path'],
                    media_item['media_type'],
                    media_item['caption'],
                    None,  # No progress message for batch
                    time()
                )
                await asyncio.sleep(0.5)  # Small delay between media
            except Exception as e:
                LOGGER(__name__).error(f"Failed to send single media: {e}")
                
    except Exception as e:
        LOGGER(__name__).error(f"Error sending batch media: {e}")
        await message.reply("**❌ Error sending some media items.**")

async def process_batch_media_group(bot: Client, message: Message, group_item: dict):
    """Process a media group for batch sending"""
    try:
        from pyrogram.types import (
            InputMediaPhoto,
            InputMediaVideo,
            InputMediaDocument,
            InputMediaAudio,
        )
        
        valid_media = []
        temp_paths = []
        
        # Download all media in the group
        for item in group_item['items']:
            msg = item['message']
            if msg.photo or msg.video or msg.document or msg.audio:
                try:
                    filename = get_file_name(msg.id, msg)
                    download_path = get_download_path(message.id, filename)
                    
                    media_path = await msg.download(file_name=download_path)
                    temp_paths.append(media_path)
                    
                    # Create appropriate InputMedia
                    if msg.photo:
                        valid_media.append(InputMediaPhoto(
                            media=media_path,
                            caption=item['caption']
                        ))
                    elif msg.video:
                        valid_media.append(InputMediaVideo(
                            media=media_path,
                            caption=item['caption']
                        ))
                    elif msg.document:
                        valid_media.append(InputMediaDocument(
                            media=media_path,
                            caption=item['caption']
                        ))
                    elif msg.audio:
                        valid_media.append(InputMediaAudio(
                            media=media_path,
                            caption=item['caption']
                        ))
                        
                except Exception as e:
                    LOGGER(__name__).error(f"Failed to download media group item: {e}")
                    continue
        
        # Send the media group
        if valid_media:
            try:
                await bot.send_media_group(chat_id=message.chat.id, media=valid_media)
            except Exception as e:
                LOGGER(__name__).error(f"Failed to send media group, trying individual uploads: {e}")
                # Fallback to individual uploads
                for media in valid_media:
                    try:
                        if isinstance(media, InputMediaPhoto):
                            await bot.send_photo(
                                chat_id=message.chat.id,
                                photo=media.media,
                                caption=media.caption,
                            )
                        elif isinstance(media, InputMediaVideo):
                            await bot.send_video(
                                chat_id=message.chat.id,
                                video=media.media,
                                caption=media.caption,
                            )
                        elif isinstance(media, InputMediaDocument):
                            await bot.send_document(
                                chat_id=message.chat.id,
                                document=media.media,
                                caption=media.caption,
                            )
                        elif isinstance(media, InputMediaAudio):
                            await bot.send_audio(
                                chat_id=message.chat.id,
                                audio=media.media,
                                caption=media.caption,
                            )
                    except Exception as individual_e:
                        LOGGER(__name__).error(f"Failed to send individual media: {individual_e}")
        
        # Cleanup temp files
        for temp_path in temp_paths:
            cleanup_download(temp_path)
            
    except Exception as e:
        LOGGER(__name__).error(f"Error processing media group: {e}")
        # Cleanup on error
        for temp_path in temp_paths:
            cleanup_download(temp_path)


@bot.on_message(filters.private & ~filters.command(["start", "help", "dl", "stats", "logs", "killall"]))
async def handle_any_message(bot: Client, message: Message):
    if message.text and not message.text.startswith("/"):
        await track_task(handle_download(bot, message, message.text))


@bot.on_message(filters.command("stats") & filters.private)
async def stats(_, message: Message):
    currentTime = get_readable_time(time() - PyroConf.BOT_START_TIME)
    total, used, free = shutil.disk_usage(".")
    total = get_readable_file_size(total)
    used = get_readable_file_size(used)
    free = get_readable_file_size(free)
    sent = get_readable_file_size(psutil.net_io_counters().bytes_sent)
    recv = get_readable_file_size(psutil.net_io_counters().bytes_recv)
    cpuUsage = psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    process = psutil.Process(os.getpid())

    stats = (
        "🔐 **Da Vault Status Report**\n\n"
        f"**⏱️ Uptime:** `{currentTime}`\n"
        f"**💾 Storage:** `{used} / {total}` (Free: `{free}`)\n"
        f"**🧠 Memory:** `{round(process.memory_info()[0] / 1024**2)} MiB`\n\n"
        f"**📤 Uploaded:** `{sent}`\n"
        f"**📥 Downloaded:** `{recv}`\n\n"
        f"**⚡ Performance:**\n"
        f"• CPU: `{cpuUsage}%`\n"
        f"• RAM: `{memory}%`\n"
        f"• Disk: `{disk}%`\n\n"
        "🔓 **Status:** Ready to unlock restricted content!"
    )
    await message.reply(stats)


@bot.on_message(filters.command("logs") & filters.private)
async def logs(_, message: Message):
    if os.path.exists("logs.txt"):
        await message.reply_document(document="logs.txt", caption="**Logs**")
    else:
        await message.reply("**Not exists**")


@bot.on_message(filters.command("killall") & filters.private)
async def cancel_all_tasks(_, message: Message):
    cancelled = 0
    for task in list(RUNNING_TASKS):
        if not task.done():
            task.cancel()
            cancelled += 1
    await message.reply(f"**Cancelled {cancelled} running task(s).**")


async def graceful_shutdown():
    """Gracefully shutdown the bot and user client"""
    try:
        LOGGER(__name__).info("Shutting down gracefully...")
        
        # Cancel all running tasks
        if RUNNING_TASKS:
            LOGGER(__name__).info(f"Cancelling {len(RUNNING_TASKS)} running tasks...")
            for task in list(RUNNING_TASKS):
                if not task.done():
                    task.cancel()
        
        # Stop clients with timeout
        try:
            if user.is_connected:
                await asyncio.wait_for(user.stop(), timeout=5.0)
                LOGGER(__name__).info("User client stopped")
        except asyncio.TimeoutError:
            LOGGER(__name__).warning("User client stop timeout, forcing stop")
            user.stop()
        except Exception as e:
            LOGGER(__name__).warning(f"Error stopping user client: {e}")
        
        try:
            if bot.is_connected:
                await asyncio.wait_for(bot.stop(), timeout=5.0)
                LOGGER(__name__).info("Bot client stopped")
        except asyncio.TimeoutError:
            LOGGER(__name__).warning("Bot client stop timeout, forcing stop")
            bot.stop()
        except Exception as e:
            LOGGER(__name__).warning(f"Error stopping bot client: {e}")
            
    except Exception as e:
        LOGGER(__name__).error(f"Error during shutdown: {e}")
    finally:
        LOGGER(__name__).info("Shutdown complete")

def signal_handler(signum, frame):
    """Handle shutdown signals"""
    LOGGER(__name__).info(f"Received signal {signum}, initiating shutdown...")
    try:
        # Try to get the current event loop
        loop = asyncio.get_event_loop()
        if loop.is_running():
            # Schedule the shutdown task
            asyncio.create_task(graceful_shutdown())
        else:
            # Run the shutdown in a new event loop
            asyncio.run(graceful_shutdown())
    except Exception as e:
        LOGGER(__name__).error(f"Error in signal handler: {e}")
        # Force exit if graceful shutdown fails
        sys.exit(0)

async def main():
    """Main async function for cloud deployment"""
    try:
        LOGGER(__name__).info("🔐 Da Vault Bot Starting...")
        
        # Start health check server first
        LOGGER(__name__).info("Starting health check server...")
        await start_web_server()
        LOGGER(__name__).info("Health check server started!")
        
        # Start user client first
        try:
            LOGGER(__name__).info("Starting user client...")
            await user.start()
            LOGGER(__name__).info("✅ User client started successfully")
        except Exception as e:
            LOGGER(__name__).error(f"❌ Failed to start user client: {e}")
            LOGGER(__name__).error("Please check your SESSION_STRING environment variable")
            sys.exit(1)
        
        # Start bot
        try:
            LOGGER(__name__).info("Starting bot client...")
            await bot.start()
            LOGGER(__name__).info("✅ Bot client started successfully")
            LOGGER(__name__).info("🚀 Da Vault Bot is now running!")
            
            # Keep bot running and polling for updates
            await idle()
            
        except Exception as e:
            LOGGER(__name__).error(f"❌ Bot runtime error: {e}")
            raise
            
    except KeyboardInterrupt:
        LOGGER(__name__).info("⚠️ Received keyboard interrupt")
    except Exception as err:
        LOGGER(__name__).error(f"❌ Critical error: {err}")
        LOGGER(__name__).error("Bot stopped due to error")
    finally:
        # Ensure graceful shutdown
        try:
            await graceful_shutdown()
        except Exception as e:
            LOGGER(__name__).error(f"Error in final cleanup: {e}")
        LOGGER(__name__).info("🛑 Bot Stopped")

if __name__ == "__main__":
    import signal
    
    # Set up signal handlers for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Check if running in cloud environment
    is_railway = os.getenv('RAILWAY_ENVIRONMENT') or os.getenv('RAILWAY_SERVICE_NAME')
    is_render = os.getenv('RENDER') or os.getenv('RENDER_SERVICE_NAME')
    is_replit = os.getenv('REPLIT_DB_URL')
    
    if is_railway or is_render or is_replit:
        # Cloud deployment - use async main
        env_name = "Railway" if is_railway else "Render" if is_render else "Replit"
        LOGGER(__name__).info(f"☁️ Detected {env_name} environment - using async startup")
        try:
            asyncio.run(main())
        except Exception as e:
            LOGGER(__name__).error(f"❌ Cloud deployment error: {e}")
            import traceback
            LOGGER(__name__).error(traceback.format_exc())
            sys.exit(1)
    else:
        # Local deployment - use original sync method
        try:
            LOGGER(__name__).info("🔐 Da Vault Bot Starting...")
            LOGGER(__name__).info("Bot Started!")
            
            # Start user client first
            try:
                user.start()
                LOGGER(__name__).info("User client started successfully")
            except Exception as e:
                LOGGER(__name__).error(f"Failed to start user client: {e}")
                LOGGER(__name__).error("Please check your SESSION_STRING in config.env")
                sys.exit(1)
            
            # Start bot
            try:
                bot.run()
            except Exception as e:
                LOGGER(__name__).error(f"Bot runtime error: {e}")
                raise
                
        except KeyboardInterrupt:
            LOGGER(__name__).info("Received keyboard interrupt")
        except Exception as err:
            LOGGER(__name__).error(f"Critical error: {err}")
            LOGGER(__name__).error("Bot stopped due to error")
        finally:
            # Ensure graceful shutdown
            try:
                asyncio.run(graceful_shutdown())
            except Exception as e:
                LOGGER(__name__).error(f"Error in final cleanup: {e}")
            LOGGER(__name__).info("Bot Stopped")
