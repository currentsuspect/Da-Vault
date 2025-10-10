# Copyright (C) @TheSmartBisnu
# Channel: https://t.me/itsSmartDev

import os
from typing import Optional

from logger import LOGGER

SIZE_UNITS = ["B", "KB", "MB", "GB", "TB", "PB"]

def get_download_path(folder_id: int, filename: str, root_dir: str = "downloads") -> str:
    folder = os.path.join(root_dir, str(folder_id))
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, filename)


def cleanup_download(path: str) -> None:
    """Clean up downloaded files with comprehensive error handling"""
    if not path:
        return
        
    try:
        LOGGER(__name__).info(f"Cleaning Download: {path}")
        
        # Remove main file
        if os.path.exists(path):
            try:
                os.remove(path)
                LOGGER(__name__).debug(f"Removed file: {path}")
            except (OSError, PermissionError) as e:
                LOGGER(__name__).warning(f"Could not remove file {path}: {e}")
        
        # Remove temp file
        temp_path = path + ".temp"
        if os.path.exists(temp_path):
            try:
                os.remove(temp_path)
                LOGGER(__name__).debug(f"Removed temp file: {temp_path}")
            except (OSError, PermissionError) as e:
                LOGGER(__name__).warning(f"Could not remove temp file {temp_path}: {e}")

        # Clean up empty folder
        try:
            folder = os.path.dirname(path)
            if folder and os.path.isdir(folder):
                # Check if folder is empty
                try:
                    if not os.listdir(folder):
                        os.rmdir(folder)
                        LOGGER(__name__).debug(f"Removed empty folder: {folder}")
                except OSError:
                    # Folder not empty or permission denied
                    pass
        except Exception as e:
            LOGGER(__name__).debug(f"Could not clean folder {folder}: {e}")

    except Exception as e:
        LOGGER(__name__).error(f"Cleanup failed for {path}: {e}")


def get_readable_file_size(size_in_bytes: Optional[float]) -> str:
    if size_in_bytes is None or size_in_bytes < 0:
        return "0B"

    for unit in SIZE_UNITS:
        if size_in_bytes < 1024:
            return f"{size_in_bytes:.2f} {unit}"
        size_in_bytes /= 1024

    return "File too large"


def get_readable_time(seconds: int) -> str:
    result = ""
    (days, remainder) = divmod(seconds, 86400)
    days = int(days)
    if days:
        result += f"{days}d"
    (hours, remainder) = divmod(remainder, 3600)
    hours = int(hours)
    if hours:
        result += f"{hours}h"
    (minutes, seconds) = divmod(remainder, 60)
    minutes = int(minutes)
    if minutes:
        result += f"{minutes}m"
    seconds = int(seconds)
    result += f"{seconds}s"
    return result


async def fileSizeLimit(file_size, message, action_type="download", is_premium=False):
    MAX_FILE_SIZE = 2 * 2097152000 if is_premium else 2097152000
    if file_size > MAX_FILE_SIZE:
        await message.reply(
            f"The file size exceeds the {get_readable_file_size(MAX_FILE_SIZE)} limit and cannot be {action_type}ed."
        )
        return False
    return True
