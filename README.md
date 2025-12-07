# AI Resume Screener

An updated and efficient AI-based tool for screening resumes against job descriptions using Semantic Search (Sentence Transformers).

## Features
- **Semantic Matching**: Uses sentence-transformers (BERT-based) for deep semantic understanding, not just keyword matching.
- **Modern UI**: Clean, responsive Flask web interface.
- **PDF & DOCX Support**: robust parsing using pdfminer.six and python-docx.
- **Efficient**: Vectorized similarity calculation.

## Setup

1. Install dependencies:
   `ash
   pip install -r requirements.txt
   `

2. Run the application:
   `ash
   python app.py
   `

3. Open your browser at http://127.0.0.1:5000.

## Usage
1. Paste the Job Description.
2. Upload one or more resumes (PDF or DOCX).
3. Click "Analyze Resumes" to see the ranked list based on relevance.
