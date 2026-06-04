# Prompt Injection Detector - UI Deployment Guide

## 🎨 UI Features

Your application now has a beautiful, modern web interface with:
- ✅ Real-time prompt analysis
- ✅ Beautiful gradient design with dark/light results
- ✅ Character counter
- ✅ API connection status indicator
- ✅ Example prompts to try
- ✅ Responsive design (desktop & mobile)
- ✅ Error handling and feedback

---

## 🚀 Running Locally

### Step 1: Open Terminal
Navigate to your project folder and activate venv:

```powershell
cd c:\Users\kamal\Downloads\three-layered-detection-system-for-prompt-injection-main\three-layered-detection-system-for-prompt-injection-main
.\venv\Scripts\Activate.ps1
```

### Step 2: Start Server
```powershell
uvicorn app:app --reload
```

### Step 3: Open in Browser
Visit: **http://localhost:8000**

---

## 📱 How to Use the UI

1. **Enter a prompt** in the text area
2. **Click "Analyze"** to check if it's adversarial
3. **View results:**
   - 🟢 **Safe**: Legitimate prompt (no security threats)
   - 🔴 **Unsafe**: Potential jailbreak attempt detected

4. **Try the examples** to see how it works

---

## 🌐 Hosting Online (Choose One)

### Option 1: Render.com (Recommended - Free)

1. **Update `.gitignore` to exclude models (if too large):**
   ```
   models/layer2_model.pkl
   models/layer3_model.pkl
   models/embedder.pkl
   ```

2. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Add UI for prompt detector"
   git push origin main
   ```

3. **Create app on Render:**
   - Go to https://render.com
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Settings:
     - **Name:** prompt-detector
     - **Environment:** Python 3
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
   - Click "Deploy"

4. **Your app is live!** (Visit the URL Render gives you)

---

### Option 2: Vercel (For Static Frontend Only)

If you want to host UI and API separately:

1. **Create `vercel.json`:**
   ```json
   {
     "rewrites": [
       { "source": "/api/(.*)", "destination": "https://your-backend.onrender.com/api/$1" }
     ]
   }
   ```

2. **Update `index.html` API URL:**
   ```javascript
   const API_URL = "https://your-backend.onrender.com";
   ```

3. **Deploy to Vercel:**
   - Push to GitHub
   - Go to https://vercel.com
   - Import your repository
   - Deploy

---

### Option 3: Heroku (Free tier removed, but still available)

1. **Create `Procfile` in project root:**
   ```
   web: uvicorn app:app --host 0.0.0.0 --port $PORT
   ```

2. **Push to GitHub and deploy via Heroku dashboard**

---

### Option 4: Docker (Universal Solution)

1. **Create `Dockerfile`:**
   ```dockerfile
   FROM python:3.11-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   COPY . .
   CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
   ```

2. **Build & Test Locally:**
   ```bash
   docker build -t prompt-detector:1.0 .
   docker run -p 8000:8000 prompt-detector:1.0
   ```

3. **Deploy to:**
   - AWS Elastic Container Service
   - Google Cloud Run
   - Azure Container Instances
   - DigitalOcean App Platform

---

## 📊 Hosting Comparison

| Platform | Cost | Setup Time | Best For | URL |
|----------|------|-----------|----------|-----|
| **Render** | Free tier available | 5 mins | Full-stack app | https://render.com |
| **Vercel** | Free | 3 mins | Static frontend only | https://vercel.com |
| **Railway** | Free tier available | 5 mins | Full-stack app | https://railway.app |
| **Koyeb** | Free tier available | 5 mins | Full-stack app | https://koyeb.com |
| **Fly.io** | Paid | 5 mins | Full-stack app | https://fly.io |

---

## 🔧 Recommended: Deploy to Render.com

### Complete Step-by-Step:

1. **Initialize Git:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Prompt detector with UI"
   ```

2. **Push to GitHub:**
   ```bash
   git remote add origin https://github.com/your-username/your-repo.git
   git branch -M main
   git push -u origin main
   ```

3. **On Render.com:**
   - Sign up with GitHub account
   - Create new Web Service
   - Select your repository
   - Settings:
     - **Name:** `prompt-detector`
     - **Environment:** `Python 3`
     - **Region:** `US East`
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
   - Click "Create Web Service"

4. **Done!** Your app is live in ~5 minutes

---

## 🚨 Troubleshooting

### Problem: Model files too large for deployment

**Solution:** Git LFS or exclude from repo
```bash
# Install Git LFS
git lfs install
git lfs track "models/*.pkl"
git add .gitattributes
```

### Problem: "Module not found" on deployment

**Solution:** Ensure `requirements.txt` is in root directory
```bash
pip list > requirements.txt
```

### Problem: UI doesn't load at `/`

**Solution:** Check that `index.html` exists:
```bash
ls -la index.html
```

### Problem: API connection fails

**Solution:** Check CORS middleware in `app.py`:
```python
allow_origins=["*"]  # Allow all origins
```

---

## 📝 After Deployment

Once your app is online:

1. **Share the URL** with users
2. **Monitor logs** from your hosting dashboard
3. **Set up alerts** for errors
4. **Track usage** with analytics
5. **Update your README** with the live link

---

## 🎯 Next Steps

### Enhance Your Application:

1. **Add authentication:**
   ```python
   from fastapi.security import HTTPBearer
   ```

2. **Add database (PostgreSQL):**
   - Store analysis history
   - Track safe/unsafe ratios
   - User feedback

3. **Add more layers:**
   - Upload Layer 2 & Layer 3 models when ready
   - Create `/detect/layers-2` endpoint

4. **Add API key system:**
   - Limit free tier requests
   - Paid plans for higher usage

5. **Monitor & Analytics:**
   - Track false positives/negatives
   - Improve model over time

---

## 💡 Tips

- **Test locally first:** `uvicorn app:app --reload`
- **Check logs:** Look at deployment platform logs for errors
- **Use environment variables:** For API keys, model paths, etc.
- **Rate limit:** Prevent abuse with rate limiting middleware
- **Add metrics:** Track response times, accuracy, etc.

---

## ✅ You're Ready to Deploy!

Your application is production-ready. Choose any hosting platform above and your UI will be live in minutes.

**Quick Deploy:**
```powershell
# Local testing
uvicorn app:app --reload

# Deploy to Render
git push origin main  # Render auto-deploys from GitHub
```

Good luck! 🚀
