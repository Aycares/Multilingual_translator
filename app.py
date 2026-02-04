import streamlit as st
import whisper
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

# --- 1. UI & STYLING ---
st.set_page_config(page_title="AI Translator Pro", page_icon="🌐", layout="wide")

# --- 2. INITIALIZE HISTORY & STATE ---
if "history" not in st.session_state:
    st.session_state.history = []
if "voice_supported" not in st.session_state:
    st.session_state.voice_supported = False

# --- 3. LOAD AI MODEL ---
@st.cache_resource
def load_model():
    return whisper.load_model("tiny")
model = load_model()

# --- 4. SIDEBAR: LANGUAGE SETTINGS ---
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Corrected 2-letter codes for Nigeria
    lang_map = {
        "🇳🇬 Hausa": "ha",
        "🇳🇬 Yoruba": "yo",
        "🇳🇬 Nigerian Pidgin": "en",
        "🇮🇳 Hindi": "hi",
        "🇫🇷 French": "fr",
        "🇪🇸 Spanish": "es",
        "🇯🇵 Japanese": "ja"
    }
    
    selection = st.selectbox("Translate to:", list(lang_map.keys()), index=0)
    target_lang = lang_map[selection]
    
    st.divider()
    st.header("📜 History")
    for item in reversed(st.session_state.history[-5:]):
        st.caption(f"**{item['lang'].upper()}**: {item['orig'][:30]}...")

# --- 5. MAIN INTERFACE ---
st.title("🌐 Multilingual AI Hub")
st.write("---")

col_input, col_output = st.columns(2)

with col_input:
    st.subheader("🎤 Input")
    audio_input = st.audio_input("Record your message")

if audio_input:
    with open("temp_audio.wav", "wb") as f:
        f.write(audio_input.getbuffer())

    with st.status("AI is processing...", expanded=True) as status:
        # A. Transcription
        st.write("👂 Transcribing...")
        result = model.transcribe("temp_audio.wav")
        user_text = result["text"]
        
        # B. Translation
        st.write("🌍 Translating...")
        translated_text = GoogleTranslator(source='auto', target=target_lang).translate(user_text)
        
        # C. Text-to-Speech (THE FIX FOR YORUBA)
        st.write("🔊 Attempting voice generation...")
        try:
            tts = gTTS(text=translated_text, lang=target_lang)
            tts.save("output_speech.mp3")
            st.session_state.voice_supported = True
        except Exception:
            # This catches the "Language not supported" error for Yoruba
            st.session_state.voice_supported = False
        
        # Save to memory
        st.session_state.history.append({"orig": user_text, "trans": translated_text, "lang": target_lang})
        status.update(label="Complete!", state="complete")

    with col_output:
        st.subheader("🔊 Result")
        st.success(f"**{selection}**: {translated_text}")
        
        # Only play audio if it was successfully created
        if st.session_state.voice_supported:
            st.audio("output_speech.mp3", autoplay=True)
        else:
            st.warning("Voice output is not yet supported for this language, but your translation is above!")

    # --- 6. EXPORT ---
    st.divider()
    d1, d2 = st.columns(2)
    with d1:
        st.download_button("📄 Save Text", data=translated_text, file_name="trans.txt")
    if st.session_state.voice_supported:
        with d2:
            with open("output_speech.mp3", "rb") as f:
                st.download_button("🎵 Save Audio", data=f, file_name="speech.mp3")