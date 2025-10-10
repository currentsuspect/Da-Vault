#!/bin/bash
# Da Vault Bot - Cloud Start Script
# Handles Python compatibility issues for cloud deployment

echo "🔐 Da Vault Bot - Cloud Launcher"
echo "=================================================="

# Check Python version
python_version=$(python3 --version 2>&1)
echo "Python version: $python_version"

# Install missing dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Try different approaches based on Python version
if python3 -c "import sys; exit(0 if sys.version_info >= (3, 14) else 1)" 2>/dev/null; then
    echo "⚠️  Python 3.14+ detected. Using compatibility mode."
    echo "🚀 Starting with simple main..."
    python3 simple_main.py
else
    echo "✅ Standard Python version detected."
    echo "🚀 Starting bot directly..."
    python3 main.py
fi
