# VeriTrust – AI + Blockchain Skill Credibility System

A fully offline-runnable Streamlit app demonstrating AI-based certificate authenticity, simulated blockchain anchoring, and recruiter-ready verification records.

## Run Locally
1. Create venv (Python 3.11 recommended) and install deps:
   - `pip install -r requirements.txt`
2. Start Streamlit:
   - `streamlit run app.py`
3. Use sidebar to open Organization, Employee, and Recruiter pages.

## Features
- Organization uploads 3–10 blueprints → trains model per org.
- Employee uploads certificate → authenticity (model), credibility (OCR/keywords), skill test (MCQ).
- Simulated blockchain: stores tx hash and verification ID in DB.
- Recruiter view: search, view, download PDF, scan QR, summary metrics.

## Tech
- Streamlit, OpenCV, pytesseract, scikit-learn, Pillow, NumPy, pandas
- qrcode, reportlab, SQLite

## Data Paths
- `data/blueprints/` – stored org examples
- `data/uploads/` – stored employee certs
- `data/models/` – trained models `<org>_model.pkl`
- `data/veritrust.db` – SQLite database
