# ML-Based Movie Recommendation using DevOps

This project is an end-to-end Machine Learning web application that provides movie recommendations based on user interest using Natural Language Processing (TF-IDF & Cosine Similarity) and fetches movie posters dynamically via the OMDB API. The application is built with Python & Flask, and it is containerized and orchestrated using Docker & Kubernetes. A Jenkins declarative pipeline is also provided for automated CI/CD.

## Tech Stack
* **Backend:** Python, Flask
* **Machine Learning:** Pandas, scikit-learn (TF-IDF vectorizer, Cosine Similarity)
* **Frontend:** HTML, Vanilla CSS
* **API Integration:** OMDB API (Movie Posters)
* **DevOps / Deployment:** Docker, Kubernetes, Jenkins

## Features
* **ML recommendation:** Recommends top 10 movies based on text descriptions from the Netflix dataset corresponding to user's favorite genre.
* **Dynamic Poster Retrieval:** Automatically fetches authentic movie posters using the OMDB API. 
* **Container Ready:** A `Dockerfile` is provided for full virtualization.
* **Kubernetes Ready:** Contains Kubernetes Deployment and NodePort Service (`deployment.yaml`).
* **CI/CD:** `Jenkinsfile` is included for a declarative Jenkins build/deploy pipeline.

## Setup & Running Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the application:**
   ```bash
   python app.py
   ```
3. **Access:** Open your browser and navigate to `http://127.0.0.1:5000`

## Deployment

**With Docker:**
```bash
docker build -t ai-app .
docker run -p 5000:5000 ai-app
```

**With Kubernetes:**
```bash
kubectl apply -f deployment.yaml
```
