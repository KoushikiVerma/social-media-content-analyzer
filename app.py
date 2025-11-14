import os
import re
import pdfplumber
import requests
from flask import Flask, request, render_template, jsonify

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok = True)

OCR_API_KEY = "K84762202888957"

def analyzing_txt(text):
    text = text.strip()
    words = re.findall(r'\w+', text)
    word_count = len(words)

    hashtags = re.findall(r"#\w+", text)
    mentions = re.findall(r"@\w+", text)

    positive_words = {"good", "great", "awesome", "excellent", "love"}
    negative_words = {"bad", "sad", "awful", "hate", "poor"}

    pos_score = sum(1 for w in words if w.lower() in positive_words)
    neg_score = sum(1 for w in words if w.lower() in negative_words)

    if pos_score > neg_score:
        sentiment = "Positive"
    elif neg_score > pos_score:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    
    suggestions = []
    if len(hashtags) == 0:
        suggestions.append("Add 1-3 relevant hashtags for better discoverability")
    if len(mentions) == 0:
        suggestions.append("Mention relevant accounts to increase visibility")
    if word_count < 20:
        suggestions.append("Text is too short - add more details")
    if word_count > 200:
        suggestions.append("Text is too long - shorten for better engagement")
    if sentiment == "Negative":
        suggestions.append("Tone is negative -consider using positive wording")
    if not any(word.lower() in text.lower() for word in ["check", "visit", "follow", "share"]):
        suggestions.append("Add a call-to-action such as 'Chech this out'. ")

    return{
        "word_count":word_count,
        "hastags": hashtags,
        "mentions": mentions,
        "sentiment": sentiment,
        "suggestions": suggestions,
        "excerpt": text[:500] + "..." if len(text) > 500 else text
    }
def extract_pdf_text(path):
    text_parts = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            t = page.extract_text()
            if t:
                text_parts.append(t)
    return "\n".join(text_parts).strip()


def ocr_extract(path):
    url = "https://api.ocr.space/parse/image"
    payload = {"apikey": OCR_API_KEY, "language": "eng"}

    with open(path, "rb") as f:
        result = requests.post(url, files={"file": f}, data=payload).json()

    try:
        return result["ParsedResults"][0]["ParsedText"]
    except:
        return ""

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze_route():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    f = request.files["file"]

    if f.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    path = os.path.join(UPLOAD_FOLDER, f.filename)
    f.save(path)

    text = ""

    if f.filename.lower().endswith(".pdf"):
        text = extract_pdf_text(path)

        if not text:
            text = ocr_extract(path)
    else:
        text = ocr_extract(path)

    if not text:
        return jsonify({"error": "No text found in file."}), 200

    return jsonify({
        "text": text,
        "analysis": analyze_text(text)
    })


if __name__ == "__main__":
    app.run(debug=True)