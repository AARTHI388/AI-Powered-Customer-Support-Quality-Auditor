# AI-Powered Customer Support Quality Auditor

This repository contains a simple quality auditor for customer support dialogs. It evaluates customer sentiment, agent politeness, and resolution language to generate a combined quality score.

## Features

- Customer sentiment scoring using TextBlob
- Agent politeness detection
- Agent resolution wording detection
- Interactive notebook support when `ipywidgets` is installed
- Terminal fallback when running as a standard Python script

## Files

- `model.py` — Main evaluation script
- `requirements.txt` — Python dependency list
- `README.md` — Project documentation

## Installation

Create and activate a Python virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Usage

### Run the CLI auditor

```powershell
python model.py
```

### Run the Streamlit app

```powershell
streamlit run streamlit_app.py
```

Then open the URL shown in the terminal, usually:

- `http://localhost:8501`

### Notes

- The current repository is a minimal proof-of-concept auditor.
- You can extend it with dashboarding, transcript ingestion, or a backend service.
