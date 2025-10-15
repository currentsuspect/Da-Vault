# 🚀 Da Vault Bot - Render Deployment Guide

> ⚠️ **IMPORTANT WARNING:** Render's free tier is **NOT RECOMMENDED** for Telegram bots!
> 
> **Why?** Render's free tier **sleeps after 15 minutes of inactivity**, which means your bot will go offline frequently and won't respond to messages reliably.
>
> ✅ **Recommended Alternative:** Use **[Railway](RAILWAY_DEPLOYMENT.md)** instead - it never sleeps and is perfect for bots!

---

## ⚠️ **Render Free Tier Limitations**

- ❌ **Sleeps after 15 min inactivity** - Your bot will be offline most of the time
- ❌ **Slow wake-up** - Takes 30-60 seconds to respond after sleep
- ❌ **Not suitable for bots** - Bots need to be online 24/7
- ⚠️ **Only 750 hours/month** - Not truly unlimited

## 🚀 **Use Railway Instead!**

Railway is the better choice for Telegram bots:
- ✅ **Never sleeps** - Always online 24/7
- ✅ **$5 trial credit** - Enough for small bots
- ✅ **Instant response** - No wake-up delays
- ✅ **Better for bots** - Designed for background processes

**[Switch to Railway Deployment Guide](RAILWAY_DEPLOYMENT.md)**

---

## 📝 **If You Still Want to Use Render (Paid Plan Only)**

The instructions below are only recommended if you're using Render's **paid plan** which doesn't sleep.

### 🌟 **Render Paid Plan Features:**

- ✅ **No Sleep:** Stays online 24/7
- ✅ **Fast Deployment:** 3 minutes setup
- ✅ **Auto Deploy:** Updates automatically from GitHub
- ✅ **Health Checks:** Built-in monitoring
- ✅ **Persistent Storage:** 1GB disk for downloads
- ✅ **US/EU Servers:** Fast global access

---

## 🚀 **Step-by-Step Deployment**

### **Step 1: Prepare Your Repository**
✅ Your code is already on GitHub at: `https://github.com/currentsuspect/Da-Vault.git`

### **Step 2: Deploy on Render**
1. Go to [Render.com](https://render.com)
2. Sign up with your GitHub account
3. Click **"New +"** → **"Web Service"**
4. Connect your GitHub repository:
   - Repository: `currentsuspect/Da-Vault`
   - Branch: `main`
   - Root Directory: `RestrictedContentDL`

### **Step 3: Configure Service**
- **Name:** `da-vault-bot`
- **Environment:** `Python 3`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python main.py`
- **Plan:** `Free`

### **Step 4: Set Environment Variables**
In the **Environment** tab, add these variables:

```
API_ID = your_api_id_here
API_HASH = your_api_hash_here
BOT_TOKEN = your_bot_token_here
SESSION_STRING = your_session_string_here
```

### **Step 5: Advanced Settings**
- **Health Check Path:** `/health`
- **Auto Deploy:** `Yes`
- **Region:** `Oregon (US West)`

### **Step 6: Deploy!**
1. Click **"Create Web Service"**
2. Render will build and deploy automatically
3. Wait ~3 minutes for deployment
4. Your bot will be live at: `https://da-vault-bot.onrender.com`

---

## 🔍 **Monitoring Your Bot**

### **Health Check**
Visit: `https://da-vault-bot.onrender.com/health`

Expected response:
```json
{
  "status": "healthy",
  "bot_running": true,
  "user_running": true,
  "uptime": "2h 15m",
  "active_tasks": 0
}
```

### **Logs**
- Go to your Render dashboard
- Click on your service
- Go to **"Logs"** tab
- Monitor real-time bot activity

### **Test Your Bot**
1. Open Telegram
2. Find your bot: `@your_bot_username`
3. Send `/start`
4. Test with a media URL

---

## ⚡ **Performance Optimizations**

### **For Super Fast Speeds:**
1. **Oregon Region** - Fastest for US users
2. **Health Checks** - Keeps bot alive
3. **Auto Deploy** - Always up-to-date
4. **Persistent Storage** - 1GB for downloads

### **Bot Features:**
- ✅ **24/7 Uptime** - Never goes offline
- ✅ **Auto Restart** - Restarts if it crashes
- ✅ **Health Monitoring** - Built-in health checks
- ✅ **Fast Downloads** - Optimized for speed
- ✅ **Batch Processing** - Handle multiple downloads
- ✅ **Error Recovery** - Graceful error handling

---

## 🛠️ **Troubleshooting**

### **Common Issues:**

**Bot not starting:**
- Check environment variables are set correctly
- Verify SESSION_STRING is valid
- Check logs for error messages

**Bot sleeping:**
- Render free tier sleeps after 15min inactivity
- Health checks keep it alive
- Consider upgrading to paid plan for 24/7

**Slow downloads:**
- Check your internet connection
- Verify bot is in Oregon region
- Monitor logs for errors

### **Logs to Check:**
```
🔐 Da Vault Bot Starting...
Bot Started!
User client started successfully
Health check server started on port 8000
```

---

## 📊 **Render Free Tier Limits**

| Resource | Free Tier | Your Usage |
|----------|-----------|------------|
| **Hours** | 750/month | ~720 (24/7) |
| **Memory** | 512MB | ✅ Sufficient |
| **CPU** | 0.1 CPU | ✅ Sufficient |
| **Storage** | 1GB | ✅ Plenty |
| **Bandwidth** | 100GB | ✅ Plenty |

---

## 🎉 **Success!**

Once deployed, your Da Vault bot will:
- ✅ Run 24/7 (with occasional sleep on free tier)
- ✅ Have super fast download speeds
- ✅ Auto-restart if it crashes
- ✅ Update automatically from GitHub
- ✅ Be accessible from anywhere

**Your bot is now live on Render! 🚀**

---

## 🔗 **Quick Links**

- [Render Dashboard](https://dashboard.render.com)
- [Your Bot URL](https://da-vault-bot.onrender.com)
- [Health Check](https://da-vault-bot.onrender.com/health)
- [GitHub Repository](https://github.com/currentsuspect/Da-Vault)

**Need help? Check the logs or contact Render support!**
