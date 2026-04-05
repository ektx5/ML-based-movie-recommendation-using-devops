import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Keep only needed columns
df = df[['title', 'description']].dropna()

# Convert descriptions into vectors
vectorizer = TfidfVectorizer(stop_words='english')
vectors = vectorizer.fit_transform(df['description'])

def recommend(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, vectors)

    # Get top 5 recommendations
    indices = similarity[0].argsort()[-5:][::-1]

    results = df.iloc[indices]['title'].tolist()
    return results