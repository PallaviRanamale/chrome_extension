# 🚀 Quick Setup Guide - Cyberbullying Shield

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.7+ installed
- ✅ pip (Python package manager)
- ✅ Google Chrome browser

## Step-by-Step Setup

### Step 1: Install Python Dependencies

Open terminal/command prompt and navigate to the project:

```bash
cd comments-analyser
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed flask flask-cors joblib scikit-learn streamlit requests numpy
```

### Step 2: Verify Model Files

Check that these files exist in `comments-analyser/` folder:
- ✅ `cyberbullying_model.pkl`
- ✅ `tfidf_vectorizer.pkl`

If missing, the API will show a warning but still start.

### Step 3: Start Flask API Server

In the `comments-analyser` directory, run:

```bash
python app.py
```

**Expected output:**
```
==================================================
🚀 Cyberbullying Shield API Server
==================================================
📡 Server running on: http://127.0.0.1:5000
🔍 Health check: http://127.0.0.1:5000/health
📊 Predict endpoint: http://127.0.0.1:5000/predict
==================================================

✅ Model and vectorizer loaded successfully!
 * Running on http://127.0.0.1:5000
```

**⚠️ KEEP THIS TERMINAL OPEN** - The extension needs this API running!

### Step 4: Test API (Optional)

Open a new browser tab and visit:
- `http://127.0.0.1:5000/health` - Should show `{"status": "healthy", "model_loaded": true}`

You can also test the API with curl:
```bash
curl -X POST http://127.0.0.1:5000/predict -H "Content-Type: application/json" -d "{\"text\": \"test message\"}"
```

### Step 5: Load Chrome Extension

1. Open Google Chrome
2. Go to `chrome://extensions/`
3. **Enable Developer mode** (toggle in top-right corner)
4. Click **"Load unpacked"** button
5. Navigate to and select the **`chrome-extension`** folder
6. You should see "Cyberbullying Shield" in your extensions list

### Step 6: Test the Extension

1. Click the extension icon in Chrome toolbar
2. You should see the popup with text area
3. Enter test text: `"You are amazing!"` (safe text)
4. Click "Check Now"
5. Should show: ✅ "No cyberbullying detected"

Try another test: `"You are stupid"` (should detect as cyberbullying)

### Step 7: Test Automatic Detection

1. Go to any website with a comment field (e.g., YouTube, Reddit)
2. Enable "Enable automatic checking on social media" in extension settings
3. Start typing in a comment field
4. The extension will automatically check every 5 seconds

## ✅ Verification Checklist

- [ ] Flask API is running without errors
- [ ] Model files loaded successfully (check API console)
- [ ] Extension loaded in Chrome without errors
- [ ] Extension popup opens and shows UI
- [ ] Manual text check works (click "Check Now")
- [ ] Results are displayed correctly
- [ ] No CORS errors in browser console (F12)

## 🐛 Common Issues & Fixes

### Issue: "Failed to connect to API"
**Fix:**
- Make sure Flask API is running (`python app.py`)
- Check that port 5000 is not blocked by firewall
- Verify API URL in extension settings

### Issue: CORS errors in console
**Fix:**
- Install flask-cors: `pip install flask-cors`
- Reload the extension in `chrome://extensions/`
- Restart Flask API server

### Issue: Extension not loading
**Fix:**
- Make sure you selected the `chrome-extension` folder (not parent folder)
- Check for errors in `chrome://extensions/` page
- Click "Errors" button next to extension name

### Issue: Model not loading
**Fix:**
- Verify `.pkl` files are in `comments-analyser/` directory
- Check file paths are correct
- Ensure you're running `app.py` from `comments-analyser/` directory

### Issue: "Extension communication error"
**Fix:**
- Reload the extension
- Check browser console for detailed errors
- Verify background script is running (check `chrome://extensions/` → Service Worker)

## 🎯 Next Steps

Once everything is working:
1. ✅ Read `INTERVIEW_GUIDE.md` for interview preparation
2. ✅ Customize extension settings as needed
3. ✅ Test on different websites
4. ✅ Explore the code to understand implementation

## 📞 Need Help?

Check the main `README.md` for detailed documentation and `INTERVIEW_GUIDE.md` for technical explanations.

---

**Happy coding! 🎉**


