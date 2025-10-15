# 🚀 Da Vault Bot - Free Cloud Deployment Guide (2025 Updated)

Deploy your Da Vault bot to the cloud for 24/7 operation with super fast speeds!

## ⚠️ **Important Update (2025)**
- **Railway** is no longer free (removed free tier in 2024)
- **Heroku** removed free tier in 2022
- See `FREE_DEPLOYMENT_ALTERNATIVES.md` for comprehensive guide

## 🌟 **Recommended Platforms (100% Free)**

### 1. **Koyeb** ⭐ (Most Recommended - Truly Free)
- **Free Tier:** Unlimited deployment time, no credit card required
- **Uptime:** 24/7 guaranteed, never sleeps
- **Speed:** Global CDN, very fast
- **Setup:** 5 minutes
- **Limits:** 2 services, 512MB RAM

### 2. **Fly.io** 
- **Free Tier:** 3 shared VMs, 256MB RAM each
- **Uptime:** True 24/7, no sleep issues
- **Speed:** Global deployment
- **Setup:** 7 minutes
- **Limits:** 160GB bandwidth/month

### 3. **Oracle Cloud Free Tier**
- **Free Tier:** Always free tier (not trial)
- **Uptime:** 24/7 enterprise level
- **Speed:** Excellent
- **Setup:** 15 minutes
- **Limits:** 2 VMs, 1GB RAM each, 10TB bandwidth/month

### 4. **Render** 
- **Free Tier:** 750 hours/month (enough for 24/7)
- **Uptime:** 24/7 with sleep after 15min inactivity
- **Speed:** Fast US/EU servers
- **Setup:** 3 minutes

### 5. **Glitch**
- **Free Tier:** Unlimited projects
- **Uptime:** 24/7 with keep-alive
- **Speed:** Good
- **Setup:** 2 minutes

---

## 🚀 **Koyeb Deployment (Recommended - 100% Free)**

### **Step 1: Create Koyeb Account**
1. Go to [koyeb.com](https://www.koyeb.com/)
2. Sign up with GitHub (no credit card needed!)
3. Verify your email

### **Step 2: Deploy from GitHub**
1. Click **"Create App"**
2. Select **"GitHub"** as source
3. Choose your repository
4. Select branch: `main`

### **Step 3: Configure Deployment**
- **Name:** `da-vault-bot`
- **Region:** `Washington, D.C. (us-east)`
- **Instance Type:** `Free`
- **Builder:** `Buildpack`
- **Build Command:** `pip install -r requirements.txt`
- **Run Command:** `python cloud_simple.py`

### **Step 4: Set Environment Variables**
In the **Environment Variables** section:
```
API_ID = your_api_id
API_HASH = your_api_hash
BOT_TOKEN = your_bot_token
SESSION_STRING = your_session_string
```

### **Step 5: Deploy**
1. Click **"Deploy"**
2. Wait 2-3 minutes
3. Your bot will be live at: `https://da-vault-bot-[your-org].koyeb.app`

### **Health Check:**
- Path: `/health`
- Port: `8000`

---

## 🔥 **Fly.io Deployment (Production-Ready)**

### **Step 1: Install Fly CLI**
```bash
# Windows (PowerShell)
powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"

# Verify installation
fly version
```

### **Step 2: Login to Fly**
```bash
fly auth signup
# OR if you have an account:
fly auth login
```

### **Step 3: Set Environment Secrets**
```bash
fly secrets set API_ID=your_api_id
fly secrets set API_HASH=your_api_hash
fly secrets set BOT_TOKEN=your_bot_token
fly secrets set SESSION_STRING=your_session_string
```

### **Step 4: Deploy**
```bash
fly deploy
```

Your bot will be live at: `https://da-vault-bot.fly.dev`

**Note:** A `fly.toml` configuration file is already included in your project.

---

## 🎯 **Render Deployment**

### **Step 1: Connect Repository**
1. Go to [Render.com](https://render.com)
2. Sign up with GitHub
3. Click "New" → "Web Service"
4. Connect your GitHub repository

### **Step 2: Configure Service**
- **Name:** `da-vault-bot`
- **Environment:** `Python 3`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python main.py`

### **Step 3: Set Environment Variables**
In Render dashboard → Environment tab:
```
API_ID = your_api_id
API_HASH = your_api_hash
BOT_TOKEN = your_bot_token  
SESSION_STRING = your_session_string
```

### **Step 4: Deploy**
- Click "Create Web Service"
- Render will build and deploy automatically
- Your bot will be live in ~3 minutes

---

## 🎨 **Glitch Deployment (Easiest - 2 Minutes)**

### **Step 1: Create Glitch Account**
1. Go to [glitch.com](https://glitch.com/)
2. Sign up with GitHub

### **Step 2: Import from GitHub**
1. Click **"New Project"**
2. Select **"Import from GitHub"**
3. Enter: `https://github.com/currentsuspect/Da-Vault.git`

### **Step 3: Set Environment Variables**
1. Click **".env"** file
2. Add your credentials:
```
API_ID=your_api_id
API_HASH=your_api_hash
BOT_TOKEN=your_bot_token
SESSION_STRING=your_session_string
```

### **Step 4: Keep Alive**
Glitch projects sleep after 5 minutes of inactivity. Use [UptimeRobot](https://uptimerobot.com/) to ping your bot:
- Monitor Type: HTTP(s)
- URL: `https://your-project.glitch.me/health`
- Interval: 5 minutes

**Note:** A `glitch.json` configuration file is already included in your project.

---

## ⚡ **Performance Optimizations**

### **For Super Fast Speeds:**
1. **Use Railway** - Best global CDN
2. **Enable Keep-Alive** - Prevents sleep
3. **Optimize Dependencies** - Only install what you need
4. **Use Health Checks** - Keeps bot alive

### **Health Check Endpoint:**
Your bot includes a health check at `/health`:
```
https://your-bot-url.railway.app/health
```

---

## 🔍 **Monitoring Your Bot**

### **Check Bot Status:**
1. Visit your bot's health check URL
2. Check logs in the platform dashboard
3. Test with `/start` command on Telegram

### **Logs and Debugging:**
- **Railway:** Built-in logs viewer
- **Render:** Logs tab in dashboard  
- **Replit:** Console output

---

## 🛠️ **Troubleshooting**

### **Common Issues:**

**Bot not starting:**
- Check environment variables are set correctly
- Verify SESSION_STRING is valid
- Check logs for error messages

**Bot sleeping:**
- Use Railway (no sleep) or enable Always-On on Replit
- Add uptime monitoring service

**Slow downloads:**
- Railway has the fastest global CDN
- Check your internet connection
- Verify bot is in the same region as content

---

## 📊 **Platform Comparison**

| Platform | Free Tier | Uptime | Speed | Setup Time | Truly Free? |
|----------|-----------|--------|-------|------------|-------------|
| **Koyeb** | Unlimited | 24/7 | ⭐⭐⭐⭐⭐ | 5 min | ✅ Yes |
| **Fly.io** | 3 VMs | 24/7 | ⭐⭐⭐⭐⭐ | 7 min | ✅ Yes |
| **Oracle Cloud** | 2 VMs, 1GB each | 24/7 | ⭐⭐⭐⭐⭐ | 15 min | ✅ Yes |
| **Render** | 750 hours/month | 24/7* | ⭐⭐⭐⭐ | 3 min | ✅ Yes |
| **Glitch** | Unlimited | 24/7** | ⭐⭐⭐ | 2 min | ✅ Yes |
| ~~Railway~~ | ❌ No longer free | - | - | - | ❌ No |

*Sleeps after 15min inactivity (use UptimeRobot to keep alive)  
**Sleeps after 5min inactivity (use UptimeRobot to keep alive)

---

## 🎉 **Success!**

Once deployed, your Da Vault bot will:
- ✅ Run 24/7 without interruption
- ✅ Have super fast download/upload speeds
- ✅ Be accessible from anywhere
- ✅ Automatically restart if it crashes
- ✅ Scale with your usage

**Your bot is now live in the cloud! 🚀**

---

## 🔗 **Quick Links**

- [Koyeb Dashboard](https://app.koyeb.com/)
- [Fly.io Dashboard](https://fly.io/dashboard)
- [Oracle Cloud Console](https://cloud.oracle.com/)
- [Render Dashboard](https://dashboard.render.com)
- [Glitch Dashboard](https://glitch.com/dashboard)
- [UptimeRobot](https://uptimerobot.com/) - Free monitoring
- [FREE_DEPLOYMENT_ALTERNATIVES.md](FREE_DEPLOYMENT_ALTERNATIVES.md) - Detailed guide

## 📚 **Additional Resources**

For more deployment options and detailed guides, see:
- **[FREE_DEPLOYMENT_ALTERNATIVES.md](FREE_DEPLOYMENT_ALTERNATIVES.md)** - Comprehensive guide with 8+ free platforms
- **[RAILWAY_DEPLOYMENT.md](RAILWAY_DEPLOYMENT.md)** - Legacy guide (Railway no longer free)
- **[RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md)** - Detailed Render guide

**Need help? Check the logs or contact support!**
