#!/usr/bin/env python3
"""
Da Vault Bot - Simple Cloud Launcher
Uses the exact same approach as the working batch file
"""

import os
import sys
import subprocess
import signal
from pathlib import Path

# Ensure we're using the virtual environment Python
def ensure_venv():
    """Ensure we're using the virtual environment Python"""
    venv_python = os.path.join(os.path.dirname(__file__), 'venv', 'Scripts', 'python.exe')
    if os.path.exists(venv_python) and sys.executable != venv_python:
        print(f"🔄 Switching to virtual environment Python: {venv_python}")
        os.execv(venv_python, [venv_python] + sys.argv)
    elif not os.path.exists(venv_python):
        print("⚠️  Virtual environment not found. Using system Python.")
        print("💡 For local testing, make sure venv is set up properly.")

def main():
    """Main launcher function - exactly like the batch file"""
    print("🔐 Da Vault Bot - Simple Cloud Launcher")
    print("=" * 50)
    
    # Ensure we're using virtual environment Python
    ensure_venv()
    
    # Check if we're in a virtual environment
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("⚠️  Warning: Not in virtual environment. Some dependencies might be missing.")
        print("💡 For local testing, run: .\\venv\\Scripts\\Activate.ps1")
    
    # Setup signal handlers
    def signal_handler(signum, frame):
        print(f"\n🛑 Received signal {signum}, shutting down...")
        try:
            # Try graceful shutdown first
            import asyncio
            from main import graceful_shutdown
            asyncio.run(graceful_shutdown())
        except Exception as e:
            print(f"⚠️  Graceful shutdown failed: {e}")
        finally:
            sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    try:
        # Import and run exactly like the batch file
        from main import bot, user
        from logger import LOGGER
        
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
            
    except KeyboardInterrupt:
        print("🛑 Bot stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
