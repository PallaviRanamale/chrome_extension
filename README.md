# Cyberbullying Shield - Chrome Extension

A Chrome browser extension that detects and prevents cyberbullying content in real-time on web pages and social media platforms. The extension uses machine learning models to analyze text and provide instant feedback to users.

## 🎯 Project Overview

**Cyberbullying Shield** is a full-stack web application that combines:
- **Chrome Extension** (Frontend): Real-time text analysis on any webpage
- **Flask API** (Backend): Machine learning-powered text classification service
- **Streamlit Web App** (Alternative Interface): Web-based interface for text analysis

### Key Features

- ✅ Real-time cyberbullying detection on web pages
- ✅ Automatic monitoring of text input fields (comments, posts, etc.)
- ✅ Manual text analysis through extension popup
- ✅ Category-based detection (toxic, obscene, insult, threat, identity_hate)
- ✅ Visual warnings when harmful content is detected
- ✅ Configurable settings (auto-check, notifications)
- ✅ Context menu integration (right-click to analyze selected text)

## 🛠️ Technologies Used

- **Frontend**: HTML, CSS, JavaScript (Chrome Extension API)
- **Backend**: Python, Flask (REST API)
- **Machine Learning**: scikit-learn, joblib (TF-IDF Vectorizer + Classification Model)
- **Web Interface**: Streamlit
- **Data Processing**: Regular expressions, text preprocessing

## 📋 Prerequisites

Before running this project, make sure you have:

- Python 3.7 or higher
- Google Chrome browser
- pip (Python package manager)

## 🚀 Installation & Setup

### Step 1: Install Python Dependencies

Navigate to the `comments-analyser` directory and install required packages:

```bash
cd comments-analyser
pip install -r requirements.txt
```

### Step 2: Start the Flask API Server

The Chrome extension needs the Flask API to be running. Start it with:

```bash
python app.py
```

The API will run on `http://127.0.0.1:5000` by default.

**Keep this terminal window open** - the extension needs this API to function.

### Step 3: Load the Chrome Extension

1. Open Google Chrome
2. Navigate to `chrome://extensions/`
3. Enable **Developer mode** (toggle in the top-right corner)
4. Click **Load unpacked**
5. Select the `chrome-extension` folder from this project
6. The extension should now appear in your extensions list

### Step 4: Verify Installation

1. Click the extension icon in Chrome toolbar
2. You should see the "Cyberbullying Shield" popup
3. Try entering some text and clicking "Check Now"
4. The extension should connect to the Flask API and show results

## 💻 How to Use

### Method 1: Extension Popup
1. Click the extension icon in Chrome toolbar
2. Enter or paste text in the text area
3. Click "Check Now" to analyze
4. View results (safe content or cyberbullying categories with percentages)

### Method 2: Automatic Detection
1. Enable "Enable automatic checking on social media" in extension settings
2. Start typing in comment/post fields on websites
3. The extension automatically monitors and warns if cyberbullying is detected

### Method 3: Right-Click Menu
1. Select any text on a webpage
2. Right-click and choose "Check for cyberbullying"
3. Results will appear in an overlay

### Method 4: Streamlit Web Interface (Alternative)
1. Make sure Flask API is running (`python app.py`)
2. In a new terminal, navigate to `comments-analyser` directory
3. Run: `streamlit run streamlit_app.py`
4. Open the URL shown (usually `http://localhost:8501`)
5. Enter text and click "Analyze Text"

## 📁 Project Structure

```
chromeExtension/
├── chrome-extension/          # Chrome extension files
│   ├── manifest.json          # Extension configuration
│   ├── popup.html             # Extension popup UI
│   ├── popup.js               # Popup functionality
│   ├── content.js             # Content script (runs on web pages)
│   ├── background.js          # Background service worker
│   ├── style.css              # Styling
│   ├── icon.png               # Extension icon
│   └── images/                # Icon images (16px, 48px, 128px)
│
└── comments-analyser/         # Backend ML service
    ├── app.py                 # Flask API server
    ├── streamlit_app.py       # Streamlit web interface
    ├── cyberbullying_model.pkl # Trained ML model
    └── tfidf_vectorizer.pkl   # Text vectorizer
```

## 🔧 How It Works

1. **Text Input**: User enters text through extension popup or types in webpage fields
2. **API Request**: Extension sends text to Flask API via HTTP POST request
3. **Text Processing**: API cleans and preprocesses the text (lowercase, remove punctuation/numbers)
4. **ML Classification**: Text is vectorized using TF-IDF and classified using trained model
5. **Category Detection**: Model identifies cyberbullying categories (toxic, obscene, insult, threat, identity_hate)
6. **Response**: API returns prediction and probability scores
7. **Display**: Extension shows results with visual indicators and warnings

## 📊 Machine Learning Model

The project uses a pre-trained machine learning model that:
- Uses TF-IDF (Term Frequency-Inverse Document Frequency) vectorization
- Classifies text into 5 categories: toxic, obscene, insult, threat, identity_hate
- Returns probability scores for each category
- Threshold: 0.9 (90%) for category detection

## 🎓 Skills Demonstrated

This project showcases:

- **Frontend Development**: Chrome Extension development, JavaScript, HTML/CSS
- **Backend Development**: RESTful API design with Flask, Python
- **Machine Learning**: Text classification, NLP, model deployment
- **Full-Stack Integration**: Connecting frontend and backend services
- **User Experience**: Real-time feedback, notifications, visual indicators
- **Browser APIs**: Chrome Extension APIs, content scripts, background workers

## 📝 Notes for Resume

When adding this project to your resume, you can highlight:

- Built a Chrome extension with real-time cyberbullying detection
- Developed a Flask REST API for text classification
- Integrated machine learning models for natural language processing
- Implemented real-time web monitoring and user notifications
- Created a full-stack application connecting browser extension with backend services

## ⚠️ Troubleshooting

**Extension not working?**
- Make sure Flask API is running (`python app.py`)
- Check browser console for errors (F12 → Console tab)
- Verify extension is enabled in `chrome://extensions/`
- Reload the extension after making changes (click reload icon in `chrome://extensions/`)

**API connection errors?**
- Ensure Flask server is running on port 5000
- Check that you've installed `flask-cors`: `pip install flask-cors`
- Verify CORS is properly configured (check Flask console output)
- Try accessing `http://127.0.0.1:5000/health` in browser to test API
- Check firewall settings

**Model files missing?**
- Ensure `cyberbullying_model.pkl` and `tfidf_vectorizer.pkl` are in `comments-analyser/` directory
- The API will show a warning if model files are not found

**CORS errors?**
- Make sure `flask-cors` is installed: `pip install flask-cors`
- Verify `host_permissions` in `manifest.json` includes `http://127.0.0.1:5000/*`
- Check browser console for specific CORS error messages

## 🔒 Permissions

The extension requires these permissions:
- `activeTab`: To analyze text on current webpage
- `storage`: To save user settings
- `scripting`: To inject content scripts
- `notifications`: To show alerts
- `contextMenus`: For right-click menu option

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

---

**Made with ❤️ for a safer internet**

