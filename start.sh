#!/bin/bash
# Da Vault Bot - Cloud Start Script
# Universal launcher for cloud deployment

echo "🔐 Da Vault Bot - Cloud Launcher"
echo "=================================================="

# Check Python version
python_version=$(python3 --version 2>&1)
echo "Python version: $python_version"

# Install missing dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Detect cloud environment
if [ ! -z "$RAILWAY_ENVIRONMENT" ] || [ ! -z "$RAILWAY_SERVICE_NAME" ]; then
    echo "☁️  Detected Railway environment"
elif [ ! -z "$RENDER" ] || [ ! -z "$RENDER_SERVICE_NAME" ]; then
    echo "☁️  Detected Render environment"
elif [ ! -z "$REPLIT_DB_URL" ]; then
    echo "☁️  Detected Replit environment"
else
    echo "💻 Running in local/other environment"
fi

# Run the bot (main.py auto-detects environment and uses correct startup mode)
echo "🚀 Starting Da Vault Bot..."
python3 main.py
