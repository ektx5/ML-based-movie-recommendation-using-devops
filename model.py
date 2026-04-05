import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample dataset
data = [
    "fitness workout gym muscle training",
    "healthy food diet nutrition recipes",
    "travel adventure vlog tourism places",
    "yoga meditation mental health",
    "street food cooking recipes",
    "mountain trekking hiking travel"
]

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(data)

def recommend(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, vectors)

    index = similarity.argmax()
    return data[index]