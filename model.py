import pickle
import os

class SpamModel:
    def __init__(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Paths for model and vectorizer (saved by train.py in backend/)
        model_path = os.path.join(current_dir, "spam_model.pkl")
        vectorizer_path = os.path.join(current_dir, "vectorizer.pkl")

        # Load Model
        try:
            with open(model_path, "rb") as f:
                self.model = pickle.load(f)
            print(f"Successfully loaded model from: {model_path}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Could not find 'spam_model.pkl' at {model_path}. Did you run train.py?")
        except Exception as e:
            raise Exception(f"Failed to load model: {e}")

        # Load Vectorizer
        try:
            with open(vectorizer_path, "rb") as f:
                self.vectorizer = pickle.load(f)
            print(f"Successfully loaded vectorizer from: {vectorizer_path}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Could not find 'vectorizer.pkl' at {vectorizer_path}. Did you run train.py?")
        except Exception as e:
            raise Exception(f"Failed to load vectorizer: {e}")

    def predict(self, text):
        # Transform text using vectorizer
        # scikit-learn vectorizers typically expect an iterable of strings
        text_vectorized = self.vectorizer.transform([text])
        prediction = self.model.predict(text_vectorized)[0]
        return prediction
