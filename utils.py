import re
import docx
from pdfminer.high_level import extract_text
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

try:
    nltk.data.find('tokenizers/punkt_tab')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('punkt_tab')
    nltk.download('stopwords')
    nltk.download('wordnet')

class ResumeParser:
    @staticmethod
    def extract_text_from_pdf(pdf_path):
        try:
            return extract_text(pdf_path)
        except Exception as e:
            print(f'Error reading PDF {pdf_path}: {e}')
            return ''

    @staticmethod
    def extract_text_from_docx(docx_path):
        try:
            doc = docx.Document(docx_path)
            return '\n'.join([para.text for para in doc.paragraphs])
        except Exception as e:
            print(f'Error reading DOCX {docx_path}: {e}')
            return ''

    @staticmethod
    def extract_text(file_path):
        if file_path.lower().endswith('.pdf'):
            return ResumeParser.extract_text_from_pdf(file_path)
        elif file_path.lower().endswith('.docx'):
            return ResumeParser.extract_text_from_docx(file_path)
        else:
            return ''

class TextCleaner:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()

    def clean_text(self, text):
        text = text.lower()
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        text = re.sub(r'\S+@\S+', '', text)
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        tokens = nltk.word_tokenize(text)
        tokens = [self.lemmatizer.lemmatize(word) for word in tokens if word not in self.stop_words]
        return ' '.join(tokens)
