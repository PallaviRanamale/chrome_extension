# from flask import Flask, request, jsonify
# import joblib
# import re

# # Load saved model and vectorizer
# model = joblib.load("cyberbullying_model.pkl")
# vectorizer = joblib.load("tfidf_vectorizer.pkl")

# # Initialize Flask app
# app = Flask(__name__)

# # Define text cleaning function
# def clean_text(text):
#     text = text.lower()  # Convert to lowercase
#     text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
#     text = re.sub(r'\d+', '', text)  # Remove numbers
#     return text.strip()

# # Define prediction function
# def predict_text(text):
#     cleaned_text = clean_text(text)

#     # Whitelist for clearly positive/non-cyberbullying phrases
#     whitelist = [
#         "i like you", "i am grateful", "you are amazing", "thank you", "you are kind",
#         "you are smart", "have a nice day", "you're wonderful", "i appreciate you"
#     ]

#     # If input text exactly matches a safe phrase, return early
#     if cleaned_text in whitelist:
#         return {"prediction": "not_cyberbullying", "probabilities": {}}

#     # Vectorize and predict
#     vectorized_text = vectorizer.transform([cleaned_text])
#     probabilities = model.predict_proba(vectorized_text)[0]

#     labels = ['toxic', 'obscene', 'insult', 'threat', 'identity_hate']
#     predicted_labels = {labels[i]: probabilities[i] for i in range(len(labels)) if probabilities[i] > 0.9}

#     if not predicted_labels:
#         return {"prediction": "not_cyberbullying", "probabilities": {}}

#     return {"prediction": "cyberbullying", "probabilities": predicted_labels}


# # Define API endpoint
# @app.route("/predict", methods=["POST"])
# def predict():
#     data = request.json
#     text = data.get("text", "")

#     if not text:
#         return jsonify({"error": "No text provided"}), 400

#     result = predict_text(text)
#     return jsonify(result)

# # Run Flask app
# if __name__ == "__main__":
#     app.run(debug=True)
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import re
import os

# Initialize Flask app
app = Flask(__name__)
# Enable CORS for Chrome extension
CORS(app, origins=["chrome-extension://*", "http://localhost:*", "http://127.0.0.1:*"])

# Load saved model and vectorizer with error handling
model = None
vectorizer = None

try:
    if os.path.exists("cyberbullying_model.pkl") and os.path.exists("tfidf_vectorizer.pkl"):
        model = joblib.load("cyberbullying_model.pkl")
        vectorizer = joblib.load("tfidf_vectorizer.pkl")
        print("✅ Model and vectorizer loaded successfully!")
    else:
        print("⚠️ Warning: Model files not found. Please ensure cyberbullying_model.pkl and tfidf_vectorizer.pkl exist.")
except Exception as e:
    print(f"❌ Error loading model files: {str(e)}")

# Define text cleaning function
def clean_text(text):
    text = text.lower()  # Convert to lowercase
    text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
    text = re.sub(r'\d+', '', text)  # Remove numbers
    return text.strip()

# Define prediction function
def predict_text(text):
    # Check if model is loaded
    if model is None or vectorizer is None:
        return {
            "error": "Model not loaded. Please check if model files exist.",
            "prediction": "error"
        }
    
    try:
        cleaned_text = clean_text(text)

        # Whitelist for clearly positive/non-cyberbullying phrases
        whitelist = [
           "i am grateful", "you are amazing", "thank you", "you are kind",
            "you are smart", "have a nice day", "you're wonderful", "i appreciate you"
        ]

        # If input text exactly matches a safe phrase, return early
        if cleaned_text in whitelist:
            return {"prediction": "not_cyberbullying", "probabilities": {}}

        # Vectorize and predict
        vectorized_text = vectorizer.transform([cleaned_text])
        probabilities = model.predict_proba(vectorized_text)[0]

        labels = ['toxic', 'obscene', 'insult', 'threat', 'identity_hate']
        predicted_labels = {labels[i]: float(probabilities[i]) for i in range(len(labels)) if probabilities[i] > 0.5}

        if not predicted_labels:
            return {"prediction": "not_cyberbullying", "probabilities": {}}

        return {"prediction": "cyberbullying", "probabilities": predicted_labels}
    except Exception as e:
        return {
            "error": f"Prediction error: {str(e)}",
            "prediction": "error"
        }


# Health check endpoint
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None and vectorizer is not None
    })

# Define API endpoint
@app.route("/predict", methods=["POST", "OPTIONS"])
def predict():
    # Handle CORS preflight
    if request.method == "OPTIONS":
        response = jsonify({})
        response.headers.add("Access-Control-Allow-Origin", "*")
        response.headers.add("Access-Control-Allow-Headers", "Content-Type")
        response.headers.add("Access-Control-Allow-Methods", "POST")
        return response
    
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No JSON data provided", "prediction": "error"}), 400
        
        text = data.get("text", "")

        if not text or not text.strip():
            return jsonify({"error": "No text provided", "prediction": "error"}), 400

        result = predict_text(text)
        return jsonify(result)
    except Exception as e:
        return jsonify({
            "error": f"Server error: {str(e)}",
            "prediction": "error"
        }), 500

# Run Flask app
if __name__ == "__main__":
    print("\n" + "="*50)
    print("🚀 Cyberbullying Shield API Server")
    print("="*50)
    print(f"📡 Server running on: http://127.0.0.1:5000")
    print(f"🔍 Health check: http://127.0.0.1:5000/health")
    print(f"📊 Predict endpoint: http://127.0.0.1:5000/predict")
    print("="*50 + "\n")
    app.run(debug=True, host='127.0.0.1', port=5000)



