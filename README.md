# Social Media Content Analyzer

This project is a web-based tool that allows users to upload PDF or image files and analyzes the extracted text to provide engagement improvement suggestions for social media content. It is built using **Python (Flask)** and uses the **OCR.Space API** for OCR, so no local installation of Tesseract or Poppler is required.

---

##  Features
- Upload PDF, PNG, JPG, JPEG files
- Extract text using:
  - pdfplumber (for normal PDFs)
  - OCR.Space API (for images or scanned PDFs)
- Analyze text for:
  - Word count
  - Hashtags and mentions
  - Sentiment (simple rule-based)
  - Engagement suggestions
  - Extracted text preview
- Clean UI with instant results


## Installation & Running Locally

### 1. Install dependencies
```bash
pip install -r requirements.txt
``