# Copyright (C) @TheSmartBisnu
# Channel: https://t.me/itsSmartDev

import os
import sys
from os import getenv
from time import time
from dotenv import load_dotenv

def validate_config():
    """Validate configuration with comprehensive error handling"""
    errors = []
    
    # Load environment file (only if it exists - for local dev)
    # Railway and other cloud platforms use environment variables directly
    if os.path.exists("config.env"):
        try:
            load_dotenv("config.env")
        except Exception as e:
            errors.append(f"Failed to load config.env: {e}")
    
    # Validate API_ID
    api_id = getenv("API_ID")
    if not api_id:
        errors.append("API_ID is required")
    else:
        try:
            api_id = int(api_id)
            if api_id <= 0:
                errors.append("API_ID must be a positive integer")
        except ValueError:
            errors.append("API_ID must be a valid integer")
    
    # Validate API_HASH
    api_hash = getenv("API_HASH")
    if not api_hash:
        errors.append("API_HASH is required")
    elif len(api_hash) != 32:
        errors.append("API_HASH must be 32 characters long")
    
    # Validate BOT_TOKEN
    bot_token = getenv("BOT_TOKEN")
    if not bot_token:
        errors.append("BOT_TOKEN is required")
    elif not bot_token.count(":") == 1:
        errors.append("BOT_TOKEN must be in format '123456:abcdefghijklmnopqrstuvwxyz'")
    elif len(bot_token.split(":")[1]) < 10:
        errors.append("BOT_TOKEN appears to be invalid (hash too short)")
    
    # Validate SESSION_STRING
    session_string = getenv("SESSION_STRING")
    if not session_string:
        errors.append("SESSION_STRING is required")
    elif session_string == "xxxxxxxxxxxxxxxxxxxxxxx":
        errors.append("SESSION_STRING must be set with a valid string")
    elif len(session_string) < 100:
        errors.append("SESSION_STRING appears to be invalid (too short)")
    
    # Check if config file exists (only for local deployment)
    # Skip this check if we're in a cloud environment (Railway, Render, etc.)
    is_cloud = os.getenv('RAILWAY_ENVIRONMENT') or os.getenv('RENDER') or os.getenv('REPLIT_DB_URL')
    if not is_cloud and not os.path.exists("config.env"):
        errors.append("config.env file not found. Please copy config.env.template to config.env")
    
    return errors

def load_config():
    """Load configuration with error handling"""
    errors = validate_config()
    
    if errors:
        # Check if we're in a cloud environment
        is_cloud = os.getenv('RAILWAY_ENVIRONMENT') or os.getenv('RENDER') or os.getenv('REPLIT_DB_URL')
        
        print("❌ Configuration Errors:")
        for error in errors:
            print(f"   • {error}")
        print("\n💡 Please fix these issues and try again.")
        
        if is_cloud:
            print("☁️ Running in cloud environment - set these variables in your platform's dashboard:")
            print("   • Railway: Settings → Variables tab")
            print("   • Render: Environment → Environment Variables")
        else:
            print("📋 For local setup, see config.env.template for reference.")
        sys.exit(1)
    
    return {
        'API_ID': int(getenv("API_ID")),
        'API_HASH': getenv("API_HASH"),
        'BOT_TOKEN': getenv("BOT_TOKEN"),
        'SESSION_STRING': getenv("SESSION_STRING")
    }

# Load and validate configuration
try:
    config = load_config()
except Exception as e:
    print(f"❌ Critical configuration error: {e}")
    sys.exit(1)

# Pyrogram setup
class PyroConf(object):
    API_ID = config['API_ID']
    API_HASH = config['API_HASH']
    BOT_TOKEN = config['BOT_TOKEN']
    SESSION_STRING = config['SESSION_STRING']
    BOT_START_TIME = time()
