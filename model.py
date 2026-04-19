import pandas as pd
import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Keep only required columns
df = df[['title', 'description']].dropna()

# Convert text to vectors
vectorizer = TfidfVectorizer(stop_words='english')
vectors = vectorizer.fit_transform(df['description'])

# OMDb API Key
API_KEY = "bad32de0"

# Function to fetch poster
def get_poster(title):
    url = "http://www.omdbapi.com/"
    params = {"t": title, "apikey": API_KEY}
    try:
        res = requests.get(url, params=params).json()
        return res.get("Poster", "")
    except:
        return ""

# Recommendation function
def recommend(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, vectors)

    # Top 10 results
    indices = similarity[0].argsort()[-10:][::-1]

    results = []
    for i in indices:
        title = df.iloc[i]['title']
        poster = get_poster(title)
        results.append({
            "title": title,
            "poster": poster
        })

    return results