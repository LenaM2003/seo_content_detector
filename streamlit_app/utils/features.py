import re
from nltk.tokenize import word_tokenize, sent_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
import textstat

def clean_text(text: str) -> str:
    if not text:
        return ""
    return re.sub(r'\s+', ' ', text).strip().lower()

def compute_features_from_text(text: str):
    text_clean = clean_text(text)
    wc = len(word_tokenize(text_clean)) if text_clean else 0
    sc = len(sent_tokenize(text_clean)) if text_clean else 0
    fr = textstat.flesch_reading_ease(text_clean) if text_clean else 0.0

    # Quick TF-IDF for keywords
    vect = TfidfVectorizer(stop_words='english', max_features=1000)
    try:
        vect.fit([text_clean])
        row = vect.transform([text_clean])
        terms = vect.get_feature_names_out()
        top_idx = row.toarray().flatten().argsort()[-5:][::-1]
        top = "|".join([terms[i] for i in top_idx if i < len(terms)])
    except Exception:
        top = ""

    return {"word_count": wc, "sentence_count": sc, "flesch": fr, "top_keywords": top}
