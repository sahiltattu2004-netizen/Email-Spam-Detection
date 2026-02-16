import pickle
import os
import sys

def inspect_pkl(path):
    print(f"--- Inspecting {path} ---")
    try:
        with open(path, "rb") as f:
            obj = pickle.load(f)
        print(f"Type: {type(obj)}")
        print(f"Dir: {dir(obj)}")
        if hasattr(obj, 'classes_'):
            print(f"Classes: {obj.classes_}")
        else:
            print("No 'classes_' attribute (likely not fitted).")
        
        if hasattr(obj, 'feature_count_'):
             print(f"Feature count shape: {obj.feature_count_.shape}")
        
    except Exception as e:
        print(f"Error loading {path}: {e}")

inspect_pkl("model (1).pkl")
inspect_pkl("vectorizer.pkl")
