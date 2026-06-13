import pandas as pd
import re
import nltk
from nltk.corpus import stopwords

nltk.download('stopwords', quiet=True)

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    stop_words = set(stopwords.words('english'))
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return ' '.join(words)

def load_and_clean_data(filepath='movies.csv'):
    df = pd.read_csv(filepath)
    df.dropna(inplace=True)
    df['Cleaned_Storyline'] = df['Storyline'].apply(clean_text)
    print(f"✅ Loaded {len(df)} movies successfully!")
    return df

if __name__ == '__main__':
    df = load_and_clean_data()
    print(df[['Movie Name', 'Cleaned_Storyline']].head(3))
    