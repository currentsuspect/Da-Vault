#!/usr/bin/env python3
"""
Da Vault Session Generator
Generate session strings for your personal Telegram account
Fixed for Python 3.14 compatibility
"""

import asyncio
import sys
import os
import threading

def generate_session_sync():
    """Generate session in a separate thread with proper asyncio setup"""
    print("🔐 DA VAULT SESSION GENERATOR")
    print("=" * 50)
    print()
    
    # Your credentials
    API_ID = 16349594
    API_HASH = "df1f968d3f3bfe8f839872e2df580de4"
    PHONE_NUMBER = "+254750192512"
    
    print(f"🔑 API ID: {API_ID}")
    print(f"📱 Phone: {PHONE_NUMBER}")
    print()
    print("🚀 Starting session generation...")
    print("You'll receive a verification code on your phone...")
    print()
    
    try:
        # Create a new event loop for this thread
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        # Run the async function
        loop.run_until_complete(generate_session_async(API_ID, API_HASH, PHONE_NUMBER))
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure pyrogram is installed: pip install pyrogram tgcrypto")

async def generate_session_async(API_ID, API_HASH, PHONE_NUMBER):
    """Async function to generate session"""
    try:
        from pyrogram import Client
        
        # Create a temporary client
        client = Client(
            "da_vault_session",
            api_id=API_ID,
            api_hash=API_HASH,
            phone_number=PHONE_NUMBER
        )
        
        # Start the client
        await client.start()
        
        # Get the session string
        session_string = await client.export_session_string()
        
        print()
        print("✅ SESSION STRING GENERATED SUCCESSFULLY!")
        print("=" * 50)
        print(f"Session: {session_string}")
        print("=" * 50)
        
        # Update config file
        with open('config.env', 'w', encoding='utf-8') as f:
            f.write(f"""API_ID = {API_ID}
API_HASH = {API_HASH}
BOT_TOKEN = 8452795350:AAHEmzKmMtUrcz_TnpGqC3ZLAh0prcB0mpQ
SESSION_STRING = {session_string}""")
        
        print("✅ Config file updated!")
        print()
        print("🚀 Now you can run: python launch.py")
        print("🔓 Da Vault is ready to unlock restricted content!")
        
        # Stop the client
        await client.stop()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        raise e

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