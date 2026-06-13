# 🎬 IMDb Movie Recommendation System

A content-based movie recommendation system using NLP and Machine Learning,
built with real IMDb 2024 movie data.

## 📌 Project Overview
This system recommends the top 5 similar movies based on a storyline 
you provide, using TF-IDF vectorization and Cosine Similarity.

## 🛠️ Tech Stack
- **Python** — Core language
- **Selenium** — Web scraping from IMDb
- **Pandas** — Data manipulation
- **NLTK** — Text preprocessing (stopword removal)
- **Scikit-learn** — TF-IDF Vectorizer + Cosine Similarity
- **Streamlit** — Interactive web application

## 📁 Project Structure
## ⚙️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/imdb-recommender.git
cd imdb-recommender
```

### 2. Install dependencies
```bash
pip install selenium webdriver-manager pandas scikit-learn streamlit nltk
```

### 3. Scrape fresh data (optional)
```bash
python scraper.py
```

### 4. Run the app
```bash
streamlit run app.py
```

## 🚀 How It Works
1. **Scraping** — Selenium scrapes movie names and storylines from IMDb
2. **Cleaning** — NLTK removes stopwords and punctuation from storylines
3. **Vectorizing** — TF-IDF converts text into numerical vectors
4. **Similarity** — Cosine Similarity finds the closest matching movies
5. **UI** — Streamlit displays top 5 recommendations interactively

## 💡 Example
Input storyline:
> "A young woman fights against an abusive relationship and finds her strength"

Output: Top 5 movies with similar storylines from IMDb 2024

## 📊 Dataset
- Source: IMDb Advanced Search (2024 movies)
- Size: 50 movies
- Columns: Movie Name, Storyline