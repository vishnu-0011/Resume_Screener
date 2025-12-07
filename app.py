import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from utils import ResumeParser, TextCleaner
from model import ResumeMatcher

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

matcher = ResumeMatcher()
cleaner = TextCleaner()

ALLOWED_EXTENSIONS = {'pdf', 'docx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        job_description = request.form['job_description']
        if not job_description:
            return render_template('index.html', error='Please enter a job description.')

        if 'resumes' not in request.files:
            return render_template('index.html', error='No file part')
        
        files = request.files.getlist('resumes')
        
        processed_resumes = []
        for file in files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                # Extract and clean text
                raw_text = ResumeParser.extract_text(filepath)
                cleaned_text = cleaner.clean_text(raw_text)
                
                processed_resumes.append({
                    'filename': filename,
                    'text': cleaned_text,
                    'raw_text': raw_text # Keep raw for display if needed
                })

        if not processed_resumes:
            return render_template('index.html', error='No valid resumes uploaded.')

        # Match
        results = matcher.match(cleaner.clean_text(job_description), processed_resumes)
        
        return render_template('results.html', results=results, job_description=job_description)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
