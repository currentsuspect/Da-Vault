#!/usr/bin/env python3
"""
Da Vault Bot - Railway Launcher
Optimized for Railway deployment with better error handling
"""

import os
import sys
import signal
import asyncio
from pathlib import Path

def setup_railway_environment():
    """Setup Railway-specific environment"""
    print("🚀 Da Vault Bot - Railway Launcher")
    print("=" * 50)
    
    # Check if we're on Railway
    if os.getenv('RAILWAY_ENVIRONMENT'):
        print("✅ Running on Railway platform")
        print(f"   Environment: {os.getenv('RAILWAY_ENVIRONMENT')}")
        print(f"   Service: {os.getenv('RAILWAY_SERVICE_NAME', 'da-vault-bot')}")
    else:
        print("⚠️  Not running on Railway (local testing)")
    
    # Check environment variables
    required_vars = ['API_ID', 'API_HASH', 'BOT_TOKEN', 'SESSION_STRING']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        print("💡 Set these in Railway dashboard → Variables tab")
        sys.exit(1)
    else:
        print("✅ All environment variables configured")

def setup_signal_handlers():
    """Setup signal handlers for Railway"""
    def signal_handler(signum, frame):
        print(f"\n🛑 Received signal {signum}, shutting down...")
        try:
            # Try graceful shutdown
            import asyncio
            from main import graceful_shutdown
            asyncio.run(graceful_shutdown())
        except Exception as e:
            print(f"⚠️  Graceful shutdown failed: {e}")
        finally:
            sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

def main():
    """Main launcher function for Railway"""
    # Setup Railway environment
    setup_railway_environment()
    
    # Setup signal handlers
    setup_signal_handlers()
    
    try:
        # Import and run the bot
        from main import bot, user
        from logger import LOGGER
        
        LOGGER(__name__).info("🔐 Da Vault Bot Starting on Railway...")
        LOGGER(__name__).info("Bot Started!")
        
        # Give health server time to start
        import time
        time.sleep(3)
        LOGGER(__name__).info("Health check server should be running")
        
        # Start user client first
        try:
            user.start()
            LOGGER(__name__).info("User client started successfully")
        except Exception as e:
            LOGGER(__name__).error(f"Failed to start user client: {e}")
            LOGGER(__name__).error("Please check your SESSION_STRING in Railway variables")
            sys.exit(1)
        
        # Start bot using the working method
        try:
            bot.run()
        except Exception as e:
            LOGGER(__name__).error(f"Bot runtime error: {e}")
            raise
            
    except KeyboardInterrupt:
        print("🛑 Bot stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
