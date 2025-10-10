# Copyright (C) @TheSmartBisnu
# Channel: https://t.me/itsSmartDev

from pyrogram.parser import Parser
from pyrogram.utils import get_channel_id


async def get_parsed_msg(text, entities):
    return Parser.unparse(text, entities or [], is_html=False)
    

def getChatMsgID(link: str):
    """Parse Telegram URL with comprehensive error handling"""
    if not link or not isinstance(link, str):
        raise ValueError("Invalid URL: Empty or non-string input")
    
    # Basic URL validation
    if not link.startswith("https://t.me/"):
        raise ValueError("Invalid URL format: Must start with 'https://t.me/'")
    
    try:
        linkps = link.split("/")
        chat_id, message_thread_id, message_id = None, None, None
        
        # Validate minimum URL structure
        if len(linkps) < 5:
            raise ValueError("Invalid URL: Too few path segments")
        
        # Handle different URL formats
        if len(linkps) == 7 and linkps[3] == "c":
            # Format: https://t.me/c/CHANNEL_ID/THREAD_ID/MESSAGE_ID
            try:
                chat_id = get_channel_id(int(linkps[4]))
                message_thread_id = int(linkps[5])
                message_id = int(linkps[6])
            except (ValueError, TypeError) as e:
                raise ValueError(f"Invalid channel ID or message ID: {e}")
                
        elif len(linkps) == 6:
            if linkps[3] == "c":
                # Format: https://t.me/c/CHANNEL_ID/MESSAGE_ID
                try:
                    chat_id = get_channel_id(int(linkps[4]))
                    message_id = int(linkps[5])
                except (ValueError, TypeError) as e:
                    raise ValueError(f"Invalid channel ID or message ID: {e}")
            else:
                # Format: https://t.me/USERNAME/THREAD_ID/MESSAGE_ID
                try:
                    chat_id = linkps[3]
                    message_thread_id = int(linkps[4])
                    message_id = int(linkps[5])
                except (ValueError, TypeError) as e:
                    raise ValueError(f"Invalid thread ID or message ID: {e}")
                    
        elif len(linkps) == 5:
            # Format: https://t.me/USERNAME/MESSAGE_ID
            chat_id = linkps[3]
            if chat_id == "m":
                raise ValueError("Invalid ClientType used to parse this message link")
            try:
                message_id = int(linkps[4])
            except (ValueError, TypeError) as e:
                raise ValueError(f"Invalid message ID: {e}")
        else:
            raise ValueError("Invalid URL format: Unrecognized path structure")
            
    except (ValueError, TypeError) as e:
        if "Invalid" in str(e):
            raise e
        else:
            raise ValueError("Invalid post URL. Must end with a numeric ID.")

    # Final validation
    if not chat_id:
        raise ValueError("Could not extract chat ID from URL")
    if not message_id or message_id <= 0:
        raise ValueError("Invalid message ID: Must be a positive integer")

    return chat_id, message_id


def get_file_name(message_id: int, chat_message) -> str:
    if chat_message.document:
        return chat_message.document.file_name
    elif chat_message.video:
        return chat_message.video.file_name or f"{message_id}.mp4"
    elif chat_message.audio:
        return chat_message.audio.file_name or f"{message_id}.mp3"
    elif chat_message.voice:
        return f"{message_id}.ogg"
    elif chat_message.video_note:
        return f"{message_id}.mp4"
    elif chat_message.animation:
        return chat_message.animation.file_name or f"{message_id}.gif"
    elif chat_message.sticker:
        if chat_message.sticker.is_animated:
            return f"{message_id}.tgs"
        elif chat_message.sticker.is_video:
            return f"{message_id}.webm"
        else:
            return f"{message_id}.webp"
    elif chat_message.photo:
        return f"{message_id}.jpg"
    else:
        return f"{message_id}"
