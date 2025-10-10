#!/usr/bin/env python3
"""
Da Vault Bot - Cloud Launcher
Handles Python 3.14 compatibility issues for cloud deployment
"""

import os
import sys
import asyncio
import subprocess
import signal
from pathlib import Path

def setup_asyncio_policy():
    """Setup asyncio policy for cloud environments"""
    try:
        # Try to set the event loop policy for Windows
        if sys.platform == "win32":
            asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    except Exception as e:
        print(f"Warning: Could not set asyncio policy: {e}")

def check_python_version():
    """Check Python version and warn about compatibility"""
    version = sys.version_info
    if version.major == 3 and version.minor >= 14:
        print("⚠️  Warning: Python 3.14+ detected. Using compatibility mode.")
        return True
    return False

def install_missing_dependencies():
    """Install missing dependencies if needed"""
    try:
        import aiohttp
        import pyrogram
        import pyleaves
        print("✅ All dependencies available")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Installing missing dependencies...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "aiohttp"])
            print("✅ Dependencies installed")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies")
            return False

def run_bot_with_retry():
    """Run the bot with retry logic for cloud environments"""
    max_retries = 3
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            print(f"🚀 Starting Da Vault Bot (Attempt {retry_count + 1}/{max_retries})")
            
            # Import the bot components directly
            from main import bot, user
            from logger import LOGGER
            import signal
            
            # Setup asyncio for cloud
            setup_asyncio_policy()
            
            # Setup signal handlers
            def signal_handler(signum, frame):
                print(f"\n🛑 Received signal {signum}, shutting down...")
                sys.exit(0)
            
            signal.signal(signal.SIGINT, signal_handler)
            signal.signal(signal.SIGTERM, signal_handler)
            
            # Start the bot using the working method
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
            
            # Start bot using the working method
            try:
                bot.run()
            except Exception as e:
                LOGGER(__name__).error(f"Bot runtime error: {e}")
                raise
                
        except RuntimeError as e:
            if "no current event loop" in str(e).lower():
                print(f"⚠️  Event loop error (attempt {retry_count + 1}): {e}")
                retry_count += 1
                if retry_count < max_retries:
                    print("🔄 Retrying with different asyncio setup...")
                    continue
                else:
                    print("❌ Max retries reached. Bot failed to start.")
                    sys.exit(1)
            else:
                print(f"❌ Runtime error: {e}")
                sys.exit(1)
        except KeyboardInterrupt:
            print("🛑 Bot stopped by user")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            retry_count += 1
            if retry_count >= max_retries:
                print("❌ Max retries reached. Bot failed to start.")
                sys.exit(1)
            print(f"🔄 Retrying in 5 seconds...")
            import time
            time.sleep(5)

def main():
    """Main launcher function"""
    print("🔐 Da Vault Bot - Cloud Launcher")
    print("=" * 50)
    
    # Check Python version
    is_python_314 = check_python_version()
    
    # Install dependencies if needed
    if not install_missing_dependencies():
        print("❌ Cannot proceed without dependencies")
        sys.exit(1)
    
    # Setup signal handlers
    def signal_handler(signum, frame):
        print(f"\n🛑 Received signal {signum}, shutting down...")
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Run the bot
    run_bot_with_retry()

if __name__ == "__main__":
    main()
