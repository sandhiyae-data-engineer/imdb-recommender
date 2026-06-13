import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from preprocess import load_and_clean_data, clean_text

def build_model(df):
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(df['Cleaned_Storyline'])
    return vectorizer, tfidf_matrix

def recommend_movies(user_input, df, vectorizer, tfidf_matrix, top_n=5):
    cleaned_input = clean_text(user_input)
    input_vector = vectorizer.transform([cleaned_input])
    similarity_scores = cosine_similarity(input_vector, tfidf_matrix).flatten()
    top_indices = similarity_scores.argsort()[::-1][:top_n]
    results = []
    for idx in top_indices:
        results.append({
            'Movie Name': df.iloc[idx]['Movie Name'],
            'Storyline': df.iloc[idx]['Storyline'],
            'Similarity Score': round(float(similarity_scores[idx]), 4)
        })
    return results

if __name__ == '__main__':
    df = load_and_clean_data()
    vectorizer, tfidf_matrix = build_model(df)
    test = "A hero fights monsters and saves the world"
    results = recommend_movies(test, df, vectorizer, tfidf_matrix)
    for i, m in enumerate(results, 1):
        print(f"{i}. {m['Movie Name']} (Score: {m['Similarity Score']})")