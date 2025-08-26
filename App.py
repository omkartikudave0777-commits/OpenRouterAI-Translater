from implementation import prompt_main as obj_1
import streamlit as st

# Page setup
st.set_page_config(page_title="Translator App", page_icon="🌍", layout="centered")

# Sidebar
st.sidebar.title("⚙️ Settings")
languages = [
    "English", "Hindi", "Marathi", "French", "German",
    "Japanese", "Chinese", "Spanish"
]
target_lang = st.sidebar.selectbox("🌐 Select target language:", languages)

# Main UI
st.title("🌍 AI Translator App")

# Input text
text = st.text_area("✍️ Enter (English) text to translate:")

# Translate button
if st.button("🚀 Translate"):
    if not text.strip():
        st.warning("⚠️ Please enter some text to translate.")
    else:
        with st.spinner("🔄 Translating..."):
            # 👉 Place your translation logic here
            output_message = obj_1.run_prompt(target_lang,text)
            st.success(f"**Translated Text ({target_lang}):**\n\n{output_message}")
