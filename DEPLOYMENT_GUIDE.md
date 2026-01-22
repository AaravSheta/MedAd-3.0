# MedAd - Hugging Face Deployment Guide

## 🚀 Deploy to Hugging Face Spaces

### Prerequisites
- Hugging Face account (free): https://huggingface.co/join
- Git installed on your computer

### Step-by-Step Deployment

#### 1. Create a New Space on Hugging Face

1. Go to https://huggingface.co/spaces
2. Click "Create new Space"
3. Fill in the details:
   - **Space name**: `heading` (or your preferred name)
   - **License**: MIT
   - **Select SDK**: Docker
   - **Space hardware**: CPU basic (free tier)
4. Click "Create Space"

#### 2. Prepare Your Files

Make sure you have these files in the `heading` folder:
- ✅ `app.py` - Main application
- ✅ `models.py` - Database models
- ✅ `requirements.txt` - Python dependencies
- ✅ `Dockerfile` - Docker configuration
- ✅ `README.md` - Documentation
- ✅ `all_medicine databased.csv` - Medicine database
- ✅ `medicine_dataset.csv` - Additional medicine data
- ✅ `.gitignore` - Git ignore rules

#### 3. Initialize Git Repository (if not already)

```bash
cd "c:\\Users\\aarav\\OneDrive\\Desktop\\weekend of code\\heading"
git init
git add .
git commit -m "Initial commit: MedAd v4.0 HF"
```

#### 4. Connect to Hugging Face

```bash
# Add Hugging Face remote (replace YOUR_USERNAME and YOUR_SPACE_NAME)
git remote add origin https://huggingface.co/spaces/YOUR_USERNAME/heading

# Push to Hugging Face
git push -u origin main
```

**Note**: You'll be prompted for your Hugging Face username and access token.
- Token: Get from https://huggingface.co/settings/tokens

#### 5. Wait for Build

- Hugging Face will automatically build your Docker container
- This takes 5-10 minutes for first deployment
- Check the "Building" tab for progress
- Once complete, your app will be live at: `https://huggingface.co/spaces/YOUR_USERNAME/heading`

---

## 🔄 Update Your Deployment

When you make changes:

```bash
cd "c:\\Users\\aarav\\OneDrive\\Desktop\\weekend of code\\heading"
git add .
git commit -m "Description of changes"
git push
```

Hugging Face will automatically rebuild and redeploy.

---

## ⚡ Alternative: Quick Upload Method

If Git is too complex:

1. Go to your Space on Hugging Face
2. Click "Files" tab
3. Click "Add file" → "Upload files"
4. Drag and drop all files from the `heading` folder
5. Click "Commit changes to main"

---

## 🐛 Troubleshooting

### Build Fails
- Check the "Building" logs for errors
- Ensure all CSV files are uploaded
- Verify `requirements.txt` has no typos

### App Won't Start
- Check if port 7860 is correctly set in `app.py`
- Ensure `models.py` exists and is correct
- Check logs in the "Logs" tab

### Database Errors
- Make sure `instance/` folder is created (Dockerfile handles this)
- SQLite should work without additional setup

### Out of Memory
- Reduce dataset size if needed
- Upgrade to paid Hugging Face hardware tier

---

## 📊 Expected Features After Deployment

✅ **Working**:
- Medicine search (248K+ medicines)
- TF-IDF-based recommendations
- AI health insights (local rules)
- Disease analytics & graphs
- Hinglish translation (local)
- User authentication
- Chat interface
- Emergency contacts
- Pharmacy finder

❌ **Disabled** (no external APIs needed):
- Image analysis (was using vision API)
- Gemini AI translation (replaced with local)
- MedAd 2.0 advanced features (optional)

---

## 💰 Cost

**FREE TIER** is sufficient for this app:
- CPU basic (free)
- No API costs (all local processing)
- 16GB persistent storage

---

## 🔗 Your Deployed App

After deployment, share your link:
`https://huggingface.co/spaces/YOUR_USERNAME/heading`

---

## 🆘 Need Help?

- Hugging Face Docs: https://huggingface.co/docs/hub/spaces
- Dash Documentation: https://dash.plotly.com/
- GitHub Issues: (your repository if you have one)

---

**Good luck with your deployment! 🚀**
