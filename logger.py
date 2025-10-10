import logging
import os
import sys
from logging.handlers import RotatingFileHandler
from datetime import datetime

def setup_logging():
    """Setup logging with comprehensive error handling"""
    try:
        # Create logs directory if it doesn't exist
        os.makedirs("logs", exist_ok=True)
        
        # Remove old logs file if they exist (with error handling)
        try:
            if os.path.exists("logs.txt"):
                os.remove("logs.txt")
        except (OSError, PermissionError) as e:
            print(f"Warning: Could not remove old logs.txt: {e}")
        
        # Configure logging
        log_format = "[%(asctime)s - %(levelname)s] - %(funcName)s() - Line %(lineno)d: %(name)s - %(message)s"
        date_format = "%d-%b-%y %I:%M:%S %p"
        
        # Create formatter
        formatter = logging.Formatter(log_format, date_format)
        
        # Setup file handler with rotation
        file_handler = RotatingFileHandler(
            "logs.txt", 
            mode="w+", 
            maxBytes=5000000,  # 5MB
            backupCount=10,
            encoding='utf-8'
        )
        file_handler.setFormatter(formatter)
        file_handler.setLevel(logging.INFO)
        
        # Setup console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        console_handler.setLevel(logging.INFO)
        
        # Configure root logger
        root_logger = logging.getLogger()
        root_logger.setLevel(logging.INFO)
        root_logger.handlers.clear()  # Clear existing handlers
        root_logger.addHandler(file_handler)
        root_logger.addHandler(console_handler)
        
        # Reduce noise from third-party libraries
        logging.getLogger("pyrogram").setLevel(logging.ERROR)
        logging.getLogger("pyrogram.client").setLevel(logging.ERROR)
        logging.getLogger("pyrogram.session").setLevel(logging.ERROR)
        logging.getLogger("pyrogram.connection").setLevel(logging.ERROR)
        logging.getLogger("urllib3").setLevel(logging.WARNING)
        logging.getLogger("requests").setLevel(logging.WARNING)
        
        return True
        
    except Exception as e:
        print(f"Critical error setting up logging: {e}")
        # Fallback to basic logging
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        return False

def LOGGER(name: str) -> logging.Logger:
    """Get logger instance with error handling"""
    try:
        return logging.getLogger(name)
    except Exception as e:
        # Fallback logger
        fallback_logger = logging.getLogger("fallback")
        fallback_logger.error(f"Failed to get logger for {name}: {e}")
        return fallback_logger

# Initialize logging
setup_logging()
