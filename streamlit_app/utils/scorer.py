import joblib
import pandas as pd
from pathlib import Path

MODELS_DIR = Path(__file__).resolve().parents[2] / "models"

def predict_quality(features: dict) -> str:
    try:
        clf = joblib.load(MODELS_DIR / "quality_model.pkl")
        le = joblib.load(MODELS_DIR / "label_encoder.pkl")

        X = pd.DataFrame([{
            "word_count": features['word_count'],
            "sentence_count": features['sentence_count'],
            "flesch_reading_ease": features.get('flesch', 0),
            "duplicate_count": 0.0,
            "is_thin": float(features['word_count'] < 500)
        }])

        pred = clf.predict(X)[0]
        return le.inverse_transform([pred])[0]
    except Exception as e:
        return f"Error: {e}"