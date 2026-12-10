
import streamlit as st
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="Organic Farming Detection System",
    page_icon="🌱",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5fff5;
}
.title {
    color: #176b35;
    text-align: center;
    font-size: 36px;
    font-weight: bold;
}
.subtitle {
    color: #555555;
    text-align: center;
    font-size: 17px;
}
.section {
    color: #176b35;
    font-size: 23px;
    font-weight: bold;
}
.stButton > button {
    background-color: #218838;
    color: white;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# Application heading
st.markdown(
    '<p class="title">🌱 Organic Farming Detection System</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">AI-Based Plant Disease and Nutrient Deficiency Detection</p>',
    unsafe_allow_html=True
)

st.divider()

# Project introduction
st.header("🌿 About the Project")

st.write("""
This AI-powered system analyzes plant images to identify
potential plant diseases and nutrient deficiencies.

Based on the detection results, it aims to recommend
suitable organic fertilizers and support sustainable farming.
""")

st.divider()

# Image upload section
st.markdown(
    '<p class="section">📷 Upload Plant Image</p>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Choose a plant leaf image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.success("Image uploaded successfully!")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Uploaded Plant Image")
        st.image(
            image,
            caption="Your uploaded plant image",
            use_container_width=True
        )

    with col2:
        st.subheader("Image Information")
        st.write("**File Name:**", uploaded_file.name)
        st.write("**Image Format:**", uploaded_file.type)
        st.write("**Image Size:**", image.size)

    st.divider()

    # AI detection section
    st.header("🔍 AI Detection")

    if st.button("Analyze Plant Image", use_container_width=True):

        st.info(
            "Image received successfully. "
            "AI detection model integration is coming next!"
        )

        st.warning(
            "Disease and nutrient deficiency predictions "
            "are not available until the trained AI model "
            "is integrated."
        )

else:
    st.info("Please upload a plant image to get started.")

st.divider()

# Recommendation section
st.header("🌱 Organic Fertilizer Recommendations")

st.write("""
The system will provide suitable organic fertilizer
recommendations based on the detected plant condition
after AI model integration.
""")

st.divider()

# Footer
st.markdown(
    "<center>Developed as an AI-Based Sustainable Agriculture Project 🌾</center>",
    unsafe_allow_html=True
)
