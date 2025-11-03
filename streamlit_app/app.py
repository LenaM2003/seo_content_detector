import streamlit as st
import json
from pathlib import Path
from utils.parser import fetch_and_parse
from utils.features import compute_features_from_text
from utils.scorer import predict_quality

# Define paths
DATA_DIR = Path(__file__).resolve().parents[2] / "data"

# Streamlit page setup
st.set_page_config(page_title="SEO Content Detector", layout="centered")

st.title("🔍 SEO Content Quality & Duplicate Detector")

url_input = st.text_input("Enter a webpage URL")

if st.button("Analyze"):
    if not url_input.strip():
        st.warning("Please enter a valid URL.")
    else:
        with st.spinner("Fetching and analyzing... Please wait."):
            parsed = fetch_and_parse(url_input)
            if parsed.get("error"):
                st.error(parsed["error"])
            else:
                feats = compute_features_from_text(parsed['body_text'])
                quality = predict_quality(feats)

                st.subheader("✅ Analysis Results")
                st.markdown(f"**Title:** {parsed.get('title')}")
                st.markdown(f"**Word Count:** {feats['word_count']}")
                st.markdown(f"**Readability (Flesch):** {feats['flesch']:.2f}")
                st.markdown(f"**Predicted Quality:** :blue[{quality}]")
                st.markdown(f"**Top Keywords:** {feats['top_keywords']}")
                st.text_area("Body Preview", parsed.get('body_text')[:1000], height=200)
