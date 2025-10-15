# 🚀 Da Vault Bot - Railway Deployment Guide

Deploy your Da Vault bot to Railway for 24/7 operation with maximum control and reliability!

## 🌟 **Why Railway?**

- ✅ **$5 credit monthly** (enough for small bots - pay as you go after)
- ✅ **24/7 uptime** - never sleeps unlike Render's free tier
- ✅ **Super fast global deployment** 
- ✅ **Full control** over deployment
- ✅ **Real-time logs** and monitoring
- ✅ **Auto-restart** on failure with health checks
- ✅ **Easy environment management**
- ✅ **No credit card required** for trial

---

## 🚀 **Step-by-Step Railway Deployment**

### **Step 1: Create Railway Account**
1. Go to [Railway.app](https://railway.app)
2. Sign up with your GitHub account
3. Verify your email address

### **Step 2: Deploy from GitHub**
1. Click **"New Project"**
2. Select **"Deploy from GitHub repo"**
3. Choose **"currentsuspect/Da-Vault"**
4. Railway will automatically detect the configuration

### **Step 3: Configure Environment Variables**
In Railway dashboard, go to your project → **Variables** tab:

```
API_ID = your_api_id_here
API_HASH = your_api_hash_here
BOT_TOKEN = your_bot_token_here
SESSION_STRING = your_session_string_here
```

### **Step 4: Deploy!**
1. Railway will automatically build and deploy
2. Wait ~2-3 minutes for deployment
3. Your bot will be live at: `https://da-vault-production.up.railway.app`

---

## 🔧 **Railway Configuration Details**

### **Build Process:**
- **Builder:** NIXPACKS (automatic Python detection)
- **Dependencies:** Installed from `requirements.txt`
- **Python Version:** 3.11+ (automatic)

### **Deployment Settings:**
- **Start Command:** `python main.py`
- **Health Check:** `/health` endpoint (port 8000)
- **Restart Policy:** On failure (max 10 retries)
- **Health Check Timeout:** 100 seconds

### **Environment Variables:**
Railway automatically detects and uses:
- `API_ID` - Your Telegram API ID
- `API_HASH` - Your Telegram API Hash (32 characters)
- `BOT_TOKEN` - Your bot token from @BotFather
- `SESSION_STRING` - Your Pyrogram session string

---

## 📊 **Railway vs Render Comparison**

| Feature | Railway | Render (Free Tier) |
|---------|---------|--------|
| **Free Tier** | $5 trial credit | 750 hours/month |
| **Uptime** | 24/7 guaranteed | ❌ Sleeps after 15 min inactivity |
| **Bot Support** | ✅ Perfect for bots | ❌ Not suitable for bots |
| **Speed** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Control** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Logs** | Real-time | Basic |
| **Restart** | Instant | Delayed |
| **Monitoring** | Advanced | Basic |
| **Health Checks** | Built-in | Limited on free tier |

**Railway is the better choice for Telegram bots** because:
- ✅ Never sleeps (Render free tier sleeps after inactivity)
- ✅ Better suited for background processes
- ✅ More reliable health checks
- ✅ Faster deployment and restarts

---

## 🔍 **Monitoring Your Bot**

### **Railway Dashboard:**
1. **Real-time logs** - See everything as it happens
2. **Metrics** - CPU, memory, network usage
3. **Deployments** - Track all deployments
4. **Environment** - Manage variables easily

### **Health Check:**
Visit: `https://your-app-name.up.railway.app/health`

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

### **Test Your Bot:**
1. Open Telegram
2. Find your bot: `@your_bot_username`
3. Send `/start`
4. Test with a media URL

---

## ⚡ **Performance Optimizations**

### **Railway Advantages:**
1. **Global CDN** - Super fast worldwide
2. **No sleep** - Always running
3. **Instant restarts** - Quick recovery
4. **Real-time monitoring** - See issues immediately
5. **Easy scaling** - Upgrade when needed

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
- Check Railway logs for error messages

**Bot sleeping:**
- Railway never sleeps! Bot runs 24/7
- Check if you're on the free tier limit

**Slow downloads:**
- Railway has the fastest global CDN
- Check your internet connection
- Monitor Railway metrics

### **Railway Logs to Check:**
```
☁️ Detected Railway environment - using async startup
🔐 Da Vault Bot Starting...
Starting health check server...
Health check server started on port 8000
Health check server started!
Starting user client...
✅ User client started successfully
Starting bot client...
✅ Bot client started successfully
🚀 Da Vault Bot is now running!
```

**If you see these logs, your bot is working perfectly!**

### **Common Error Messages:**

**"Failed to start user client"**
- Your SESSION_STRING is invalid or expired
- Generate a new session string using `session_generator.py`
- Make sure you set it correctly in Railway Variables

**"Health check failed"**
- Wait 2-3 minutes for first deployment
- Railway needs time to start the server
- Check if PORT environment variable is set (should be 8000)

**"Module not found"**
- Railway is still installing dependencies
- Check build logs for any errors
- Verify `requirements.txt` is correct

---

## 📊 **Railway Free Tier Limits**

| Resource | Free Tier | Your Usage |
|----------|-----------|------------|
| **Credit** | $5/month | ~$3-4 (bot usage) |
| **Memory** | 512MB | ✅ Sufficient |
| **CPU** | 0.1 CPU | ✅ Sufficient |
| **Bandwidth** | 100GB | ✅ Plenty |
| **Uptime** | 24/7 | ✅ Guaranteed |

---

## 🎉 **Success!**

Once deployed, your Da Vault bot will:
- ✅ Run 24/7 without interruption
- ✅ Have super fast download speeds
- ✅ Auto-restart if it crashes
- ✅ Be accessible from anywhere
- ✅ Scale with your usage

**Your bot is now live on Railway! 🚀**

---

## 🔗 **Quick Links**

- [Railway Dashboard](https://railway.app/dashboard)
- [Your Bot URL](https://da-vault-production.up.railway.app)
- [Health Check](https://da-vault-production.up.railway.app/health)
- [GitHub Repository](https://github.com/currentsuspect/Da-Vault)

**Need help? Check the Railway logs or contact Railway support!**
