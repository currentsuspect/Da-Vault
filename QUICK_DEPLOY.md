# ⚡ Quick Deploy Guide - Da Vault Bot (100% Free)

Choose your platform and deploy in minutes!

---

## 🚀 Option 1: Koyeb (Recommended - Easiest)

**Time: 5 minutes | Difficulty: ⭐ Easy**

1. Go to [koyeb.com](https://www.koyeb.com/)
2. Sign up with GitHub (no credit card!)
3. Click "Create App" → "GitHub"
4. Choose your repo → Select `main` branch
5. Configure:
   - Name: `da-vault-bot`
   - Run command: `python cloud_simple.py`
6. Add environment variables:
   ```
   API_ID = your_api_id
   API_HASH = your_api_hash
   BOT_TOKEN = your_bot_token
   SESSION_STRING = your_session_string
   ```
7. Click "Deploy"
8. ✅ Done! Your bot is live 24/7

**Pros:** Never sleeps, fast, no credit card, truly free forever

---

## 🔥 Option 2: Fly.io (Best Performance)

**Time: 7 minutes | Difficulty: ⭐⭐ Medium**

1. Install Fly CLI:
   ```bash
   powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"
   ```
2. Sign up/Login:
   ```bash
   fly auth signup
   ```
3. Set secrets:
   ```bash
   fly secrets set API_ID=your_api_id
   fly secrets set API_HASH=your_api_hash
   fly secrets set BOT_TOKEN=your_bot_token
   fly secrets set SESSION_STRING=your_session_string
   ```
4. Deploy:
   ```bash
   fly deploy
   ```
5. ✅ Done! Your bot is live at `https://da-vault-bot.fly.dev`

**Pros:** 3 free VMs, global deployment, production-ready

---

## 🎨 Option 3: Glitch (Fastest Setup)

**Time: 2 minutes | Difficulty: ⭐ Very Easy**

1. Go to [glitch.com](https://glitch.com/)
2. Sign up with GitHub
3. "New Project" → "Import from GitHub"
4. Enter your repo URL
5. Click `.env` file and add:
   ```
   API_ID=your_api_id
   API_HASH=your_api_hash
   BOT_TOKEN=your_bot_token
   SESSION_STRING=your_session_string
   ```
6. Set up keep-alive at [uptimerobot.com](https://uptimerobot.com/):
   - Add monitor: `https://your-project.glitch.me/health`
   - Interval: 5 minutes
7. ✅ Done! Your bot is live

**Pros:** Easiest setup, code in browser, instant deployment

---

## 🌍 Option 4: Oracle Cloud (Most Powerful)

**Time: 15 minutes | Difficulty: ⭐⭐⭐⭐ Advanced**

**Best for:** Power users who want full control

1. Sign up at [oracle.com/cloud/free](https://www.oracle.com/cloud/free/)
2. Create VM instance (Always Free tier)
3. SSH into instance:
   ```bash
   ssh -i private-key.key opc@your-instance-ip
   ```
4. Install dependencies:
   ```bash
   sudo dnf install python3.11 python3.11-pip git -y
   git clone https://github.com/currentsuspect/Da-Vault.git
   cd Da-Vault
   python3.11 -m pip install -r requirements.txt
   ```
5. Create config:
   ```bash
   nano config.env
   # Add your credentials
   ```
6. Set up as service (see FREE_DEPLOYMENT_ALTERNATIVES.md for details)
7. ✅ Done! Full VM with 1GB RAM, 10TB bandwidth/month

**Pros:** Most powerful free tier, full control, enterprise-level

---

## 📊 Quick Comparison

| Platform | Setup Time | Difficulty | Uptime | Best For |
|----------|------------|------------|--------|----------|
| Koyeb | 5 min | ⭐ | 24/7 | Beginners |
| Fly.io | 7 min | ⭐⭐ | 24/7 | Production |
| Glitch | 2 min | ⭐ | 24/7* | Quick start |
| Oracle | 15 min | ⭐⭐⭐⭐ | 24/7 | Power users |

*Requires UptimeRobot to prevent sleep

---

## 🎯 Which Should You Choose?

- **First time deploying?** → **Koyeb** (easiest, no credit card)
- **Want best performance?** → **Fly.io** (production-ready)
- **Need it working NOW?** → **Glitch** (2 minutes)
- **Power user?** → **Oracle Cloud** (most powerful)

---

## ✅ After Deployment Checklist

1. Test your bot:
   - Open Telegram
   - Send `/start` to your bot
   - Forward a media message
   
2. Check health endpoint:
   - Visit: `https://your-bot-url/health`
   - Should show: `{"status": "healthy"}`

3. Monitor logs:
   - Check platform dashboard
   - Look for "Bot Started!" message

4. Set up monitoring (optional):
   - Add to [UptimeRobot](https://uptimerobot.com/)
   - Get alerts if bot goes down

---

## 🆘 Troubleshooting

**Bot not responding?**
- Check environment variables are correct
- Verify SESSION_STRING is valid
- Check platform logs for errors

**Bot sleeping?**
- Koyeb/Fly.io: Never sleep on free tier
- Glitch: Add UptimeRobot monitoring
- Render: Add UptimeRobot monitoring

**Need more help?**
- See [FREE_DEPLOYMENT_ALTERNATIVES.md](FREE_DEPLOYMENT_ALTERNATIVES.md) for detailed guides
- Check platform documentation
- Review bot logs in dashboard

---

## 🔗 Useful Links

- [FREE_DEPLOYMENT_ALTERNATIVES.md](FREE_DEPLOYMENT_ALTERNATIVES.md) - Full guide
- [Koyeb](https://www.koyeb.com/)
- [Fly.io](https://fly.io/)
- [Glitch](https://glitch.com/)
- [Oracle Cloud](https://www.oracle.com/cloud/free/)
- [UptimeRobot](https://uptimerobot.com/)

---

**Your bot will be running 24/7, completely free! 🚀**
