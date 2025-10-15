# 🚀 Da Vault Bot - Free Deployment Alternatives (2025)

Since Railway removed their free tier, here are the best **completely FREE** alternatives for deploying your Telegram bot 24/7.

---

## 🌟 **Best Free Platforms (Ranked)**

### 1. ⭐ **Koyeb** (Most Recommended - Truly Free)
- **Free Tier:** Unlimited deployment time
- **Uptime:** 24/7 with no sleep
- **Speed:** Global CDN, very fast
- **Setup:** 5 minutes
- **Limits:** 2 services, 512MB RAM
- **Perfect for:** Telegram bots

### 2. 🔥 **Fly.io** (Excellent Choice)
- **Free Tier:** 3 shared VMs, 256MB RAM each
- **Uptime:** True 24/7, no sleep
- **Speed:** Global deployment
- **Setup:** 7 minutes
- **Limits:** 160GB bandwidth/month
- **Perfect for:** Production bots

### 3. 🌍 **Oracle Cloud Free Tier** (Most Generous)
- **Free Tier:** Always free VM instances
- **Uptime:** 24/7 enterprise level
- **Speed:** Excellent
- **Setup:** 15 minutes
- **Limits:** 2 VMs, 1GB RAM each, 10TB bandwidth/month
- **Perfect for:** Serious deployments

### 4. ☁️ **Google Cloud Run** (Serverless)
- **Free Tier:** 2 million requests/month
- **Uptime:** Auto-scales from 0
- **Speed:** Google infrastructure
- **Setup:** 10 minutes
- **Limits:** 180k vCPU-seconds/month
- **Perfect for:** Low-traffic bots

### 5. 🎨 **Glitch** (Easiest Setup)
- **Free Tier:** Unlimited projects
- **Uptime:** 24/7 with keep-alive
- **Speed:** Good
- **Setup:** 2 minutes
- **Limits:** 512MB RAM, 4000 requests/hour
- **Perfect for:** Quick deployment

---

## 📋 **Quick Comparison Table**

| Platform | Uptime | RAM | Bandwidth | Setup Difficulty | Best For |
|----------|--------|-----|-----------|------------------|----------|
| **Koyeb** | 24/7 | 512MB | Unlimited | Easy ⭐⭐ | Best overall |
| **Fly.io** | 24/7 | 256MB x3 | 160GB/mo | Medium ⭐⭐⭐ | Production |
| **Oracle Cloud** | 24/7 | 1GB x2 | 10TB/mo | Hard ⭐⭐⭐⭐ | Power users |
| **Google Cloud Run** | On-demand | 512MB | High | Medium ⭐⭐⭐ | Serverless |
| **Glitch** | 24/7* | 512MB | Good | Very Easy ⭐ | Beginners |

---

## 🚀 **1. Koyeb Deployment (Recommended)**

### **Why Koyeb?**
- ✅ Truly free forever
- ✅ No credit card required
- ✅ Never sleeps
- ✅ GitHub auto-deploy
- ✅ Environment variables
- ✅ Real-time logs

### **Step-by-Step Guide:**

#### **Step 1: Create Koyeb Account**
1. Go to [koyeb.com](https://www.koyeb.com/)
2. Sign up with GitHub (no credit card needed!)
3. Verify your email

#### **Step 2: Deploy from GitHub**
1. Click **"Create App"**
2. Select **"GitHub"** as source
3. Choose your repository: `currentsuspect/Da-Vault`
4. Select branch: `main`

#### **Step 3: Configure Deployment**
- **Name:** `da-vault-bot`
- **Region:** `Washington, D.C. (us-east)`
- **Instance Type:** `Free`
- **Builder:** `Buildpack`
- **Build Command:** `pip install -r requirements.txt`
- **Run Command:** `python cloud_simple.py`

#### **Step 4: Set Environment Variables**
In the **Environment Variables** section:
```
API_ID = your_api_id
API_HASH = your_api_hash
BOT_TOKEN = your_bot_token
SESSION_STRING = your_session_string
```

#### **Step 5: Deploy**
1. Click **"Deploy"**
2. Wait 2-3 minutes
3. Your bot will be live at: `https://da-vault-bot-[your-org].koyeb.app`

#### **Health Check:**
- Path: `/health`
- Port: `8000`

---

## 🔥 **2. Fly.io Deployment**

### **Why Fly.io?**
- ✅ True 24/7 uptime
- ✅ Global deployment
- ✅ 3 free VMs
- ✅ No sleep issues

### **Step-by-Step Guide:**

#### **Step 1: Install Fly CLI**
```bash
# Windows (PowerShell)
powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"

# Verify installation
fly version
```

#### **Step 2: Login to Fly**
```bash
fly auth signup
# OR if you have an account:
fly auth login
```

#### **Step 3: Create Fly.toml**
Create a file named `fly.toml` in your project root:
```toml
app = "da-vault-bot"
primary_region = "iad"

[build]
  builder = "paketobuildpacks/builder:base"

[env]
  PORT = "8000"

[http_service]
  internal_port = 8000
  force_https = true
  auto_stop_machines = false
  auto_start_machines = false
  min_machines_running = 1

[[vm]]
  cpu_kind = "shared"
  cpus = 1
  memory_mb = 256
```

#### **Step 4: Set Environment Secrets**
```bash
fly secrets set API_ID=your_api_id
fly secrets set API_HASH=your_api_hash
fly secrets set BOT_TOKEN=your_bot_token
fly secrets set SESSION_STRING=your_session_string
```

#### **Step 5: Deploy**
```bash
fly deploy
```

Your bot will be live at: `https://da-vault-bot.fly.dev`

---

## 🌍 **3. Oracle Cloud Free Tier (Most Powerful)**

### **Why Oracle Cloud?**
- ✅ Always free tier (not trial)
- ✅ 2 VMs with 1GB RAM each
- ✅ 10TB bandwidth/month
- ✅ Enterprise-level infrastructure

### **Step-by-Step Guide:**

#### **Step 1: Create Oracle Cloud Account**
1. Go to [oracle.com/cloud/free](https://www.oracle.com/cloud/free/)
2. Sign up (credit card required but never charged for free tier)
3. Complete verification

#### **Step 2: Create Compute Instance**
1. Go to **Compute → Instances**
2. Click **"Create Instance"**
3. **Image:** Oracle Linux 8
4. **Shape:** VM.Standard.E2.1.Micro (Always Free)
5. **Public IP:** Assign
6. Download SSH key

#### **Step 3: Connect to Instance**
```bash
# Windows (use Git Bash or WSL)
ssh -i private-key.key opc@your-instance-ip
```

#### **Step 4: Setup Python Environment**
```bash
# Update system
sudo dnf update -y

# Install Python 3.11
sudo dnf install python3.11 python3.11-pip git -y

# Clone repository
git clone https://github.com/currentsuspect/Da-Vault.git
cd Da-Vault

# Install dependencies
python3.11 -m pip install -r requirements.txt
```

#### **Step 5: Configure Environment**
```bash
# Create config.env
nano config.env

# Add your credentials:
API_ID=your_api_id
API_HASH=your_api_hash
BOT_TOKEN=your_bot_token
SESSION_STRING=your_session_string
```

#### **Step 6: Run Bot as Service**
```bash
# Create systemd service
sudo nano /etc/systemd/system/davault.service
```

Add this content:
```ini
[Unit]
Description=Da Vault Telegram Bot
After=network.target

[Service]
Type=simple
User=opc
WorkingDirectory=/home/opc/Da-Vault
ExecStart=/usr/bin/python3.11 /home/opc/Da-Vault/cloud_simple.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable davault
sudo systemctl start davault
sudo systemctl status davault
```

---

## ☁️ **4. Google Cloud Run Deployment**

### **Why Cloud Run?**
- ✅ 2 million requests/month free
- ✅ Google infrastructure
- ✅ Auto-scaling
- ✅ Pay only for usage (within free tier)

### **Step-by-Step Guide:**

#### **Step 1: Install Google Cloud SDK**
```bash
# Download from https://cloud.google.com/sdk/docs/install
# Run installer

# Login
gcloud auth login
gcloud config set project your-project-id
```

#### **Step 2: Create Dockerfile** (already exists in your project)

#### **Step 3: Build and Deploy**
```bash
# Build container
gcloud builds submit --tag gcr.io/your-project-id/da-vault-bot

# Deploy to Cloud Run
gcloud run deploy da-vault-bot \
  --image gcr.io/your-project-id/da-vault-bot \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars API_ID=your_api_id,API_HASH=your_api_hash,BOT_TOKEN=your_bot_token,SESSION_STRING=your_session_string
```

---

## 🎨 **5. Glitch Deployment (Easiest)**

### **Why Glitch?**
- ✅ Easiest setup (2 minutes)
- ✅ No credit card
- ✅ Code in browser
- ✅ Auto-restart

### **Step-by-Step Guide:**

#### **Step 1: Create Glitch Account**
1. Go to [glitch.com](https://glitch.com/)
2. Sign up with GitHub

#### **Step 2: Import from GitHub**
1. Click **"New Project"**
2. Select **"Import from GitHub"**
3. Enter: `https://github.com/currentsuspect/Da-Vault.git`

#### **Step 3: Set Environment Variables**
1. Click **".env"** file
2. Add your credentials:
```
API_ID=your_api_id
API_HASH=your_api_hash
BOT_TOKEN=your_bot_token
SESSION_STRING=your_session_string
```

#### **Step 4: Configure Glitch**
1. Click **"glitch.json"** (create if not exists):
```json
{
  "install": "pip install -r requirements.txt",
  "start": "python cloud_simple.py",
  "watch": {
    "throttle": 1000
  }
}
```

#### **Step 5: Keep Alive**
Glitch projects sleep after 5 minutes of inactivity. Use [UptimeRobot](https://uptimerobot.com/) to ping your bot every 5 minutes:
- Monitor Type: HTTP(s)
- URL: `https://your-project.glitch.me/health`
- Interval: 5 minutes

---

## 🔄 **Additional Free Options**

### **6. Render.com (Still Free)**
- 750 hours/month (enough for 24/7)
- Sleeps after 15 min inactivity
- Use external monitor to keep alive

### **7. Cyclic.sh**
- Serverless deployment
- AWS Lambda based
- 10,000 requests/day free

### **8. Deta Space**
- Completely free
- Micro VMs
- Simple deployment

---

## ⚡ **Keep-Alive Services (Free)**

To prevent free-tier services from sleeping:

1. **UptimeRobot** - [uptimerobot.com](https://uptimerobot.com/)
   - 50 monitors free
   - 5-minute intervals

2. **Cron-Job.org** - [cron-job.org](https://cron-job.org/)
   - Unlimited jobs
   - 1-minute intervals

3. **Better Uptime** - [betteruptime.com](https://betteruptime.com/)
   - 10 monitors free
   - 30-second intervals

---

## 🎯 **Recommended Setup by Use Case**

### **For Beginners:**
1. **Glitch** (easiest, 2 min setup)
2. Add UptimeRobot to keep alive

### **For Reliability:**
1. **Koyeb** (no sleep, true free)
2. **Fly.io** (production-ready)

### **For Power Users:**
1. **Oracle Cloud** (most powerful)
2. Full VM control

### **For Serverless:**
1. **Google Cloud Run** (auto-scale)
2. **Cyclic.sh** (simple)

---

## 🛠️ **Migration from Railway/Render**

### **Quick Steps:**
1. Export your environment variables
2. Choose a platform above
3. Follow the deployment guide
4. Update your bot's webhook (if used)
5. Test with `/start` command

### **Environment Variables to Export:**
```
API_ID
API_HASH
BOT_TOKEN
SESSION_STRING
```

---

## 📊 **Cost Analysis (All Free)**

| Platform | Monthly Cost | Limits |
|----------|-------------|--------|
| Koyeb | $0 | 2 services, 512MB |
| Fly.io | $0 | 3 VMs, 160GB bandwidth |
| Oracle Cloud | $0 | 2 VMs, 10TB bandwidth |
| Google Cloud Run | $0 | 2M requests/month |
| Glitch | $0 | 4000 requests/hour |
| Render | $0 | 750 hours/month |

**All options are 100% free with no hidden costs!**

---

## 🎉 **Success Checklist**

After deploying, verify:
- ✅ Bot responds to `/start`
- ✅ Bot can download media
- ✅ Health check endpoint works
- ✅ Bot doesn't sleep (or keep-alive is working)
- ✅ Logs show no errors
- ✅ All environment variables set correctly

---

## 🆘 **Troubleshooting**

### **Bot Not Starting:**
1. Check environment variables are set correctly
2. Verify SESSION_STRING is valid
3. Check platform logs for errors
4. Ensure Python 3.11 is being used

### **Bot Sleeping:**
1. Use Koyeb or Fly.io (no sleep)
2. Add UptimeRobot monitoring
3. Enable keep-alive features

### **Slow Performance:**
1. Choose nearest region
2. Use Koyeb or Fly.io for speed
3. Monitor resource usage

---

## 🔗 **Quick Links**

- [Koyeb Dashboard](https://app.koyeb.com/)
- [Fly.io Dashboard](https://fly.io/dashboard)
- [Oracle Cloud Console](https://cloud.oracle.com/)
- [Google Cloud Console](https://console.cloud.google.com/)
- [Glitch Dashboard](https://glitch.com/dashboard)
- [UptimeRobot](https://uptimerobot.com/)

---

## 💡 **Pro Tips**

1. **Use Multiple Platforms:** Deploy on 2-3 platforms for redundancy
2. **Monitor Uptime:** Use UptimeRobot to track all deployments
3. **Keep Backups:** Export environment variables regularly
4. **Update Regularly:** Keep dependencies up to date
5. **Check Logs:** Monitor logs daily for issues

---

## 📝 **Notes**

- All platforms listed are **100% free** with no time limits
- No credit card required for most (except Oracle, but never charged)
- Railway is no longer free as of 2024
- Heroku removed free tier in 2022
- These alternatives are stable and maintained

**Your bot can run 24/7 completely free! 🚀**

---

**Need help? Check platform documentation or open an issue on GitHub!**
