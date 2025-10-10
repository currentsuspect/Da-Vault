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
        # Import and run the bot
        from main import main as bot_main
        
        # Run the bot
        asyncio.run(bot_main())
        
    except RuntimeError as e:
        if "no current event loop" in str(e).lower():
            print("⚠️  Event loop error detected. Using alternative approach...")
            try:
                # Create new event loop
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                loop.run_until_complete(bot_main())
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
