import streamlit as st
from ai import generate_text

# ------------------------------
# Page Configuration
# ------------------------------
st.set_page_config(
    page_title="AI Automated Copywriter",
    page_icon="🤖",
    layout="wide"
)
st.sidebar.title("🤖 AI Copywriter")

st.sidebar.write("Powered by Google Gemini")

st.sidebar.divider()

st.sidebar.info(
"""
This AI tool generates marketing copy for

• Instagram

• LinkedIn

• Facebook

• Email

using Google's Gemini AI.
"""
)
# ------------------------------
# Title
# ------------------------------
st.title("🤖 AI Automated Copywriter")
st.write("Generate professional marketing copy using Google Gemini AI.")

st.divider()

# ------------------------------
# Product Information
# ------------------------------

product = st.text_input(
    "Product Name",
    placeholder="Example: SmartFit X"
)

description = st.text_area(
    "Product Description",
    placeholder="Describe your product..."
)

platform = st.selectbox(
    "Platform",
    [
        "Instagram",
        "LinkedIn",
        "Facebook",
        "Email"
    ]
)
tone = st.selectbox(
    "Tone",
    [
        "Professional",
        "Friendly",
        "Luxury",
        "Funny",
        "Persuasive"
    ]
)
temperature = st.slider(
    "Temperature",
    min_value=0.0,
    max_value=2.0,
    value=0.7,
    step=0.1
)
top_p = st.slider(
    "Top P",
    min_value=0.0,
    max_value=1.0,
    value=0.9,
    step=0.1
)
# ------------------------------
# Generate Button
# ------------------------------

# ------------------------------
# Generate Button
# ------------------------------

if st.button("🚀 Generate Marketing Copy"):

    prompt = f"""
You are an expert digital marketing copywriter.

Create engaging marketing content.

Product Name:
{product}

Description:
{description}

Platform:
{platform}

Tone:
{tone}

Requirements:
- Write according to the selected platform.
- Use the selected tone.
- Make the content engaging.
- Use emojis if appropriate.
- Add hashtags if suitable.
- End with a strong Call To Action.
"""

    with st.spinner("Generating..."):
        response = generate_text(prompt)

    st.success("Done!")

    st.subheader("✨ Generated Marketing Copy")

    st.markdown(response)