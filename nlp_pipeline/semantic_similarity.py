# Lightweight semantic similarity using TF-IDF (fallback)
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def similarity_matrix(texts):
    vec = TfidfVectorizer().fit_transform(texts)
    sim = cosine_similarity(vec)
    return sim
