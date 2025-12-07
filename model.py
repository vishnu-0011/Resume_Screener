from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class ResumeMatcher:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        print(f'Loading model {model_name}...')
        self.model = SentenceTransformer(model_name)
        print('Model loaded.')

    def get_embedding(self, text):
        return self.model.encode(text)

    def match(self, job_description, resumes):
        # resumes is a list of dicts: {'filename': '...', 'text': '...'}
        if not resumes:
            return []

        jd_embedding = self.get_embedding(job_description)
        resume_texts = [r['text'] for r in resumes]
        resume_embeddings = self.model.encode(resume_texts)

        # Calculate cosine similarity
        # jd_embedding is (384,), resume_embeddings is (N, 384)
        # Reshape jd to (1, 384)
        similarities = cosine_similarity([jd_embedding], resume_embeddings)[0]

        results = []
        for i, score in enumerate(similarities):
            results.append({
                'filename': resumes[i]['filename'],
                'score': float(score),
                'text': resumes[i]['text'] # Optional: return text snippet
            })

        # Sort by score descending
        results.sort(key=lambda x: x['score'], reverse=True)
        return results
