#!/usr/bin/env python3
"""
Da Vault Session Generator
Generate session strings for your personal Telegram account
Fixed for Python 3.14 compatibility with comprehensive error handling
"""

import asyncio
import sys
import os
import threading
import re
from dotenv import load_dotenv
from os import getenv

def validate_phone_number(phone):
    """Validate phone number format"""
    # Remove all non-digit characters except +
    cleaned = re.sub(r'[^\d+]', '', phone)
    
    # Check if it starts with + and has 10-15 digits
    if not cleaned.startswith('+'):
        cleaned = '+' + cleaned
    
    if not re.match(r'^\+\d{10,15}$', cleaned):
        return None
    
    return cleaned

def get_user_credentials():
    """Get credentials from user with validation"""
    print("🔐 DA VAULT SESSION GENERATOR")
    print("=" * 50)
    print()
    
    # Try to load from config first
    try:
        load_dotenv("config.env")
        api_id = getenv("API_ID")
        api_hash = getenv("API_HASH")
        
        if api_id and api_hash:
            print("📋 Found existing API credentials in config.env")
            use_existing = input("Use existing credentials? (y/n): ").lower().strip()
            if use_existing in ['y', 'yes', '']:
                try:
                    return int(api_id), api_hash, None
                except ValueError:
                    print("❌ Invalid API_ID in config.env")
    except Exception:
        pass
    
    # Get API credentials
    while True:
        try:
            api_id = input("🔑 Enter your API ID: ").strip()
            if not api_id:
                print("❌ API ID is required")
                continue
            api_id = int(api_id)
            if api_id <= 0:
                print("❌ API ID must be positive")
                continue
            break
        except ValueError:
            print("❌ API ID must be a number")
        except KeyboardInterrupt:
            print("\n❌ Cancelled by user")
            sys.exit(1)
    
    while True:
        api_hash = input("🔑 Enter your API Hash: ").strip()
        if not api_hash:
            print("❌ API Hash is required")
            continue
        if len(api_hash) != 32:
            print("❌ API Hash must be 32 characters")
            continue
        break
    
    # Get phone number
    while True:
        phone = input("📱 Enter your phone number (with country code, e.g., +1234567890): ").strip()
        if not phone:
            print("❌ Phone number is required")
            continue
        
        validated_phone = validate_phone_number(phone)
        if not validated_phone:
            print("❌ Invalid phone number format. Use format: +1234567890")
            continue
        break
    
    return api_id, api_hash, validated_phone

def generate_session_sync():
    """Generate session in a separate thread with proper asyncio setup"""
    try:
        api_id, api_hash, phone_number = get_user_credentials()
        
        print(f"🔑 API ID: {api_id}")
        print(f"📱 Phone: {phone_number}")
        print()
        print("🚀 Starting session generation...")
        print("You'll receive a verification code on your phone...")
        print()
        
        # Create a new event loop for this thread
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        # Run the async function
        loop.run_until_complete(generate_session_async(api_id, api_hash, phone_number))
        
    except KeyboardInterrupt:
        print("\n❌ Cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure pyrogram is installed: pip install pyrogram tgcrypto")
        sys.exit(1)

async def generate_session_async(API_ID, API_HASH, PHONE_NUMBER):
    """Async function to generate session with comprehensive error handling"""
    client = None
    try:
        from pyrogram import Client
        from pyrogram.errors import (
            PhoneNumberInvalid, 
            PhoneCodeInvalid, 
            PhoneCodeExpired,
            SessionPasswordNeeded,
            FloodWait,
            AuthKeyUnregistered,
            AuthKeyInvalid
        )
        
        # Create a temporary client
        client = Client(
            "da_vault_session",
            api_id=API_ID,
            api_hash=API_HASH,
            phone_number=PHONE_NUMBER
        )
        
        print("🔐 Connecting to Telegram...")
        # Start the client
        await client.start()
        
        print("✅ Connected successfully!")
        print("📱 Getting session string...")
        
        # Get the session string
        session_string = await client.export_session_string()
        
        if not session_string:
            raise Exception("Failed to generate session string")
        
        print()
        print("✅ SESSION STRING GENERATED SUCCESSFULLY!")
        print("=" * 50)
        print(f"Session: {session_string}")
        print("=" * 50)
        
        # Update config file with error handling
        try:
            # Read existing config to preserve BOT_TOKEN
            bot_token = "8452795350:AAHEmzKmMtUrcz_TnpGqC3ZLAh0prcB0mpQ"
            try:
                with open('config.env', 'r', encoding='utf-8') as f:
                    content = f.read()
                    for line in content.split('\n'):
                        if line.startswith('BOT_TOKEN'):
                            bot_token = line.split('=', 1)[1].strip()
                            break
            except FileNotFoundError:
                pass
            
            with open('config.env', 'w', encoding='utf-8') as f:
                f.write(f"""API_ID = {API_ID}
API_HASH = {API_HASH}
BOT_TOKEN = {bot_token}
SESSION_STRING = {session_string}""")
            
            print("✅ Config file updated successfully!")
            
        except Exception as e:
            print(f"⚠️ Warning: Could not update config file: {e}")
            print("Please manually update your config.env with the session string above")
        
        print()
        print("🚀 Now you can run: python main.py")
        print("🔓 Da Vault is ready to unlock restricted content!")
        
    except PhoneNumberInvalid:
        print("❌ Invalid phone number. Please check the format and try again.")
        raise
    except PhoneCodeInvalid:
        print("❌ Invalid verification code. Please try again.")
        raise
    except PhoneCodeExpired:
        print("❌ Verification code expired. Please request a new one.")
        raise
    except SessionPasswordNeeded:
        print("❌ Two-factor authentication is enabled. Please disable it temporarily or use a different account.")
        raise
    except FloodWait as e:
        print(f"❌ Rate limited. Please wait {e.value} seconds before trying again.")
        raise
    except AuthKeyUnregistered:
        print("❌ Authentication key is unregistered. Please try again.")
        raise
    except AuthKeyInvalid:
        print("❌ Invalid authentication key. Please check your API credentials.")
        raise
    except ImportError:
        print("❌ Pyrogram not installed. Run: pip install pyrogram tgcrypto")
        raise
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        raise
    finally:
        # Always try to stop the client
        if client:
            try:
                await client.stop()
            except Exception:
                pass

def main():
    try:
        # Run in a separate thread to avoid asyncio issues
        session_thread = threading.Thread(target=generate_session_sync, daemon=True)
        session_thread.start()
        session_thread.join()  # Wait for completion
        
    except Exception as e:
        print(f"❌ Failed to generate session: {e}")

if __name__ == '__main__':
    main()