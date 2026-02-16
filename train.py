import pandas as pd
import requests
import zipfile
import io
import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Configuration
DATA_URL = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"
DATA_FILENAME = "SMSSpamCollection"
MODEL_PATH = "spam_model.pkl"
VECTORIZER_PATH = "vectorizer.pkl"

def download_and_load_data():
    import tempfile
    print("Downloading dataset...")
    
    response = requests.get(DATA_URL)
    
    # Use system temp directory
    with tempfile.TemporaryDirectory() as temp_dir:
        print(f"Extracting to temp dir: {temp_dir}")
        z = zipfile.ZipFile(io.BytesIO(response.content))
        z.extractall(temp_dir)
        
        file_path = os.path.join(temp_dir, DATA_FILENAME)
        
        print("Loading data...")
        # The dataset is tab-separated: label \t message
        df = pd.read_csv(file_path, sep='\t', names=["label", "message"])
        
        # We need to return a copy or something that persists after temp dir is cleaned?
        # pd.read_csv loads into memory so it's fine.
        return df

def train(model_path, vectorizer_path):
    df = download_and_load_data()
    
    print(f"Data loaded. Shape: {df.shape}")
    print(df.head())

    # Preprocessing
    df['label_num'] = df.label.map({'ham': 0, 'spam': 1})
    
    X = df.message
    y = df.label_num

    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Vectorization
    print("Vectorizing text...")
    vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # Model Training
    print("Training Naive Bayes model...")
    model = MultinomialNB()
    model.fit(X_train_vec, y_train)

    # Evaluation
    predictions = model.predict(X_test_vec)
    print(f"Accuracy: {accuracy_score(y_test, predictions)}")
    print("Classification Report:")
    print(classification_report(y_test, predictions))

    # Save artifacts
    print(f"Saving model to {model_path}...")
    with open(model_path, "wb") as f:
        pickle.dump(model, f)
    
    print(f"Saving vectorizer to {vectorizer_path}...")
    with open(vectorizer_path, "wb") as f:
        pickle.dump(vectorizer, f)
        
    print("Done! Model saved.")

if __name__ == "__main__":
    import tempfile
    tmp = tempfile.gettempdir()
    m_path = os.path.join(tmp, "spam_model.pkl")
    v_path = os.path.join(tmp, "vectorizer.pkl")
    
    print(f"DEBUG: Saving to {m_path} and {v_path}")
    train(m_path, v_path)
