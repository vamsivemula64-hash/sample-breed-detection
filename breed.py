import streamlit as st
from PIL import Image
import time
import random

# Example labels (replace with real breed labels)
BREEDS = ["Sahiwal", "Gir", "Tharparkar", "Red Sindhi",
          "Murrah", "Surti", "Jaffarabadi", "Jersey", "Holstein"]

st.set_page_config(page_title="Breed Recognition", layout="centered")
st.title("🐄 Breed Recognition Demo")
st.markdown("Upload an image or video of cattle/buffalo and get predicted breeds.")

uploaded = st.file_uploader("📁 Upload image or video", type=["jpg", "jpeg", "png", "mp4"])

# CSS for prediction boxes
st.markdown("""
    <style>
        .prediction-box {
            background-color: #e6f7ff;
            border-left: 6px solid #007acc;
            padding: 16px;
            margin-top: 12px;
            border-radius: 8px;
            font-size: 18px;
        }
        .prediction-header {
            font-weight: bold;
            color: #004a99;
            margin-bottom: 10px;
        }
    </style>
""", unsafe_allow_html=True)

def generate_predictions(n=3):
    preds = random.sample(BREEDS, n)
    confidences = [round(random.uniform(80, 99.9), 2) for _ in range(n)]
    return list(zip(preds, confidences))

if uploaded:
    file_type = uploaded.type

    if "image" in file_type:
        img = Image.open(uploaded)
        st.image(img, caption="📷 Uploaded Image", use_column_width=True)

        st.info("🔍 Analyzing image...")
        time.sleep(1)  # simulate delay

        st.markdown('<div class="prediction-header">Top Predictions:</div>', unsafe_allow_html=True)

        top_preds = generate_predictions(3)
        for breed, conf in top_preds:
            st.markdown(f"""
                <div class="prediction-box">
                    <strong>✅ Breed:</strong> {breed}<br>
                    <strong>🎯 Confidence:</strong> {conf}%
                </div>
            """, unsafe_allow_html=True)

    elif "video" in file_type:
        st.video(uploaded)
        st.info("🔍 Analyzing video...")
        time.sleep(2)  # simulate delay

        st.markdown('<div class="prediction-header">Top Predictions:</div>', unsafe_allow_html=True)

        top_preds = generate_predictions(3)
        for breed, conf in top_preds:
            st.markdown(f"""
                <div class="prediction-box">
                    <strong>✅ Breed:</strong> {breed}<br>
                    <strong>🎯 Confidence:</strong> {conf}%
                </div>
            """, unsafe_allow_html=True)

    else:
        st.error("❌ Unsupported file format.")
