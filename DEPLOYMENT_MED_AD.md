# Med AD - Hugging Face Spaces Deployment Guide

## 🚀 Complete Deployment Steps

### Step 1: Get Your API Keys

#### A. Hugging Face API Key (Required - FREE)
1. Go to https://huggingface.co/join and create an account
2. Navigate to https://huggingface.co/settings/tokens
3. Click "New token" → Name: "Med AD" → Role: "Read"
4. Copy your API key (starts with `hf_...`)

#### B. Skininve Cloud AI Key (Optional - for skin analysis)
1. Visit https://skininve.com/api
2. Sign up for a free account
3. Go to API Dashboard
4. Copy your API key

### Step 2: Create Hugging Face Space

1. Go to https://huggingface.co/new-space
2. Fill in the details:
   - **Owner**: Your username
   - **Space name**: `Med-AD` or `med-ad`
   - **License**: MIT
   - **Select SDK**: Docker ⚠️ IMPORTANT
   - **Space hardware**: CPU basic (free tier)
   - **Visibility**: Public
3. Click **"Create Space"**

### Step 3: Add API Keys to Space

Before uploading files, add your API keys:

1. In your Space, go to **"Settings"** tab
2. Scroll to **"Repository secrets"**
3. Click **"New secret"**
4. Add these secrets:

   **Secret 1:**
   - Name: `HF_API_KEY`
   - Value: Your Hugging Face API token

   **Secret 2 (Optional):**
   - Name: `SKININVE_API_KEY`
   - Value: Your Skininve API key

5. Click "Add" for each

### Step 4: Upload Files to Space

#### Option A: Using Git (Recommended)

```powershell
# Navigate to project folder
cd "c:\Users\aarav\OneDrive\Desktop\weekend of code\heading"

# Initialize git (if not already)
git init

# Add all files
git add .

# Commit
git commit -m "Initial deployment of Med AD v4.1"

# Add Hugging Face remote (replace YOUR_USERNAME with your HF username)
git remote add space https://huggingface.co/spaces/YOUR_USERNAME/Med-AD

# Push to Hugging Face
git push --force space main
```

**Note**: You'll need to authenticate:
- Username: Your Hugging Face username
- Password: Use your **Access Token** (NOT your account password)

#### Option B: Web Upload (Easier)

1. Go to your Space page
2. Click **"Files"** tab
3. Click **"Add file"** → **"Upload files"**
4. Drag and drop ALL files from the `heading` folder:
   - ✅ app.py
   - ✅ models.py
   - ✅ requirements.txt
   - ✅ Dockerfile
   - ✅ README.md
   - ✅ .env.example
   - ✅ .gitignore
   - ✅ all_medicine databased.csv
   - ✅ medicine_dataset.csv
5. Write commit message: "Deploy Med AD v4.1"
6. Click **"Commit changes to main"**

### Step 5: Wait for Build

1. Go to **"App"** tab in your Space
2. You'll see "Building..." status
3. Click **"Build logs"** to monitor progress
4. Build takes **5-15 minutes** (first time)
5. When complete, you'll see: **"Running"** ✅

### Step 6: Test Your App

Your app will be live at:
```
https://huggingface.co/spaces/YOUR_USERNAME/Med-AD
```

Test these features:
- ✅ Search for medicines (e.g., "headache")
- ✅ AI Insights (should work with HF API)
- ✅ Translation (try Hindi: "bukhar aur sir dard")
- ✅ Skin analysis (upload a skin image if you have Skininve key)

---

## 🔧 Troubleshooting

### Build Fails

**Check Build Logs:**
1. Go to your Space
2. Click "App" tab → "See logs"
3. Look for error messages

**Common Issues:**

❌ **"No such file or directory: models.py"**
- Solution: Make sure you uploaded ALL files, including models.py

❌ **"Failed to install requirements"**
- Solution: Check requirements.txt is valid
- Verify all package versions are compatible

❌ **"Port 7860 already in use"**
- Solution: This shouldn't happen on HF, but check Dockerfile has `EXPOSE 7860`

### App Won't Start

❌ **"Application startup failed"**
- Check if API keys are set in Secrets
- Verify .csv files uploaded successfully
- Check app.py has no syntax errors

### API Features Not Working

❌ **"Translation not working"**
- Verify `HF_API_KEY` is set in Space Secrets
- Check HF token has "Read" permission
- Look at app logs for API errors

❌ **"Skin analysis shows API key error"**
- Verify `SKININVE_API_KEY` is set (or skip if not using)
- Check Skininve account is active

### Performance Issues

⚠️ **"App is slow"**
- Free tier has limited resources
- Consider upgrading to CPU upgrade ($0.6/hour) or GPU for faster performance
- Reduce concurrent users during testing

---

## 📊 Monitoring Your App

### View Logs
```
https://huggingface.co/spaces/YOUR_USERNAME/Med-AD/logs
```

### Analytics
- Go to Space → "Analytics" tab
- See visitor count, usage stats

### Update Your App

When you make changes:

```powershell
cd "c:\Users\aarav\OneDrive\Desktop\weekend of code\heading"

# Make your changes to files
# Then:

git add .
git commit -m "Description of changes"
git push space main
```

Or use web upload to replace specific files.

---

## 💰 Cost & Limits

### Free Tier (CPU Basic)
- ✅ **Cost**: FREE
- ✅ **CPU**: 2 cores
- ✅ **RAM**: 16 GB
- ✅ **Storage**: 50 GB
- ⚠️ **Sleeping**: App sleeps after 48h of inactivity
- ⚠️ **Build time**: Up to 30min timeout

### Upgrade Options
- **CPU Upgrade**: $0.6/hour - Faster, no sleep
- **GPU**: From $0.9/hour - Much faster inference

### API Costs
- **Hugging Face Inference API**: FREE tier (rate limited)
  - 1000 requests/month free
  - Upgrade available if needed
- **Skininve Cloud AI**: Check their pricing (usually has free tier)

---

## 🔒 Security Best Practices

1. ✅ **Never commit API keys to code**
   - Always use Space Secrets
   - .env file is in .gitignore

2. ✅ **Keep dependencies updated**
   - Check for security updates monthly

3. ✅ **Monitor API usage**
   - Watch for unusual activity
   - Set up billing alerts

---

## 🆘 Need Help?

### Resources
- Hugging Face Docs: https://huggingface.co/docs/hub/spaces
- Dash Documentation: https://dash.plotly.com/
- GitHub Issues: Report problems

### Common Commands

**View Space status:**
```bash
git remote -v
```

**Pull latest changes:**
```bash
git pull space main
```

**Force update:**
```bash
git push --force space main
```

---

## ✅ Deployment Checklist

Before going live:

- [ ] API keys added to Space Secrets
- [ ] All files uploaded successfully
- [ ] Build completed without errors
- [ ] App is running (green status)
- [ ] Medicine search works
- [ ] AI Insights responds
- [ ] Translation works (test with Hindi)
- [ ] Skin analysis works (if using Skininve)
- [ ] Chat interface is responsive
- [ ] No console errors in browser

---

## 🎉 Your App is Live!

Share your Med AD app:

```
🔗 https://huggingface.co/spaces/YOUR_USERNAME/Med-AD
```

Post on:
- Social media
- Developer communities
- Portfolio

---

**Congratulations! You've deployed Med AD with AI capabilities! 🚀**

*Last updated: January 2026*
