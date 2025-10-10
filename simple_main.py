#!/usr/bin/env python3
"""
Da Vault Bot - Simple Main (Cloud Compatible)
Simplified version that avoids Python 3.14 asyncio issues
"""

import os
import sys
import asyncio
import signal
from time import time

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def setup_asyncio():
    """Setup asyncio for cloud environments"""
    try:
        # Try to set event loop policy for Windows
        if sys.platform == "win32":
            asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    except Exception:
        pass  # Ignore if not available

def main():
    """Main function with cloud compatibility"""
    print("🔐 Da Vault Bot - Cloud Compatible Version")
    print("=" * 50)
    
    # Setup asyncio
    setup_asyncio()
    
    try:
        # Import the bot components directly
        from main import bot, user
        from logger import LOGGER
        import signal
        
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
            print("⚠️  Event loop error detected. Using alternative approach...")
            try:
                # Create new event loop
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                # Try the working approach
                from main import bot, user
                from logger import LOGGER
                
                LOGGER(__name__).info("🔐 Da Vault Bot Starting...")
                user.start()
                bot.run()
            except Exception as alt_e:
                print(f"❌ Alternative approach failed: {alt_e}")
                print("❌ Bot cannot start due to Python compatibility issues.")
                print("💡 Consider using Python 3.11 or 3.12 for better compatibility.")
                sys.exit(1)
        else:
            print(f"❌ Runtime error: {e}")
            sys.exit(1)
    except KeyboardInterrupt:
        print("🛑 Bot stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
