# 🔐 Da Vault - Media Downloader Bot

A powerful Telegram bot that can download media from private channels even when downloads are disabled.

## 🚀 Quick Start

### Prerequisites
- Python 3.11 (required for compatibility)
- Telegram API credentials
- Valid Telegram session

### Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd RestrictedContentDL
   ```

2. **Install Python 3.11** (if not already installed)

3. **Set up virtual environment:**
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

4. **Configure your credentials:**
   ```bash
   # Copy the template
   copy config.env.template config.env
   
   # Edit config.env with your credentials
   # API_ID = your_api_id
   # API_HASH = your_api_hash
   # BOT_TOKEN = your_bot_token
   # SESSION_STRING = your_session_string
   ```

5. **Generate session string (if needed):**
   ```bash
   # Option 1: Double-click generate_session.bat
   # Option 2: python session_generator.py
   ```

6. **Run the bot:**
   ```bash
   # Option 1: Double-click start_bot.bat
   # Option 2: python main.py
   ```

## 📱 Usage

1. Find your bot on Telegram: `@newrcbeotbot`
2. Send `/start` to begin
3. Forward any message from a private channel to the bot
4. The bot will download the media even if downloads are disabled

## 🔧 Features

- ✅ Bypasses private channel download restrictions
- ✅ Downloads high-quality media without re-encoding
- ✅ Works with videos, photos, documents, voice messages
- ✅ Uses your personal Telegram account for access
- ✅ Custom "Da Vault" branding

## 📁 Project Structure

```
RestrictedContentDL/
├── main.py                 # Main bot application
├── session_generator.py    # Generate new session strings
├── start_bot.bat          # Easy bot launcher (Windows)
├── generate_session.bat   # Easy session generator (Windows)
├── config.env.template    # Configuration template (safe to commit)
├── config.env             # Your credentials (DO NOT COMMIT)
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── helpers/              # Helper modules
│   ├── files.py
│   ├── msg.py
│   └── utils.py
└── venv/                 # Virtual environment (DO NOT COMMIT)
```

## 🛠️ Troubleshooting

- **Python 3.14 issues:** Use Python 3.11 instead
- **Session expired:** Run `python session_generator.py`
- **Bot not responding:** Check your internet connection and API credentials

## 🔧 Development

### Git Setup
```bash
# Initialize repository
git init

# Add files
git add .

# Commit
git commit -m "Initial commit: Da Vault Media Downloader Bot"

# Add remote (replace with your repository URL)
git remote add origin <your-repository-url>

# Push to remote
git push -u origin main
```

### Important Files
- `main.py` - Main bot application
- `session_generator.py` - Session string generator
- `config.env.template` - Configuration template
- `.gitignore` - Git ignore rules (protects sensitive data)

## ☁️ Cloud Deployment (100% Free)

Deploy your bot to the cloud for 24/7 operation - completely free!

### Quick Deploy Options:
- **[QUICK_DEPLOY.md](QUICK_DEPLOY.md)** - Fast deployment guide (5-15 minutes)
- **[FREE_DEPLOYMENT_ALTERNATIVES.md](FREE_DEPLOYMENT_ALTERNATIVES.md)** - Comprehensive guide with 8+ platforms
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - General deployment information

### Recommended Platforms:
1. **Koyeb** - Easiest, no credit card, never sleeps (5 min setup)
2. **Fly.io** - Production-ready, 3 free VMs (7 min setup)
3. **Glitch** - Fastest, code in browser (2 min setup)
4. **Oracle Cloud** - Most powerful, 1GB RAM (15 min setup)

**All options are 100% free with 24/7 uptime!**

---

## ⚠️ Important Notes

- This bot requires your personal Telegram account session
- Keep your API credentials secure
- The bot works by using your account to access private channels
- Session strings may need to be regenerated periodically
- **Never commit `config.env` or `*.session` files to Git**
- **Railway is no longer free** (removed free tier in 2024)

---

**Made with ❤️ for unlocking restricted content**