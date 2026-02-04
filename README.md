**PROJECT REPORT: AI-POWERED MULTILINGUAL SPEECH TRANSLATOR**

1. Executive Summary
This project is a functional Artificial Intelligence (AI) application that provides real-time speech-to-speech and speech-to-text translation. The primary goal is to break language barriers by allowing users to record English speech and receive instant translations—both in text and audio—in various international languages and local Nigerian languages, including Hausa, Yoruba, and Nigerian Pidgin.

2. The Core Technology Stack
The application is built using a "Modular AI Pipeline," where different specialized tools handle each part of the process:

Interface (Streamlit): A modern web framework used to build the user interface, buttons, and audio recorders.

Transcription (OpenAI Whisper): A state-of-the-art Speech-to-Text model that converts recorded audio into written words with high precision.

Translation (Google Neural Machine Translation): An engine that understands the context of the sentence and translates it into the chosen target language.

Speech Synthesis (gTTS): A Text-to-Speech system that generates a natural-sounding voice for the translated result.

3. Key Features Developed
Voice-to-Voice Loop: The user records audio, and the system automatically transcribes, translates, and plays back the result.

Nigerian Language Integration: Specific support was added for Hausa (ha) and Yoruba (yo) using 2-letter ISO codes to ensure compatibility with global AI standards.

Smart Error Handling: The app includes a "Safety Logic" (Try-Except block) that allows it to translate Yoruba text even though the voice engine does not yet support spoken Yoruba, preventing the app from crashing.

Persistent History: A sidebar memory keeps track of previous translations during the session, allowing users to scroll back and review their work.

Multi-Format Export: Users can download their results as .txt files for documentation or .mp3 files for audio practice.

4. How the System Works (Process Flow)
Input: The user selects a target language (e.g., 🇳🇬 Hausa) and clicks the record button.

Processing: * Whisper converts the audio to English text.

Deep Translator changes the English text into Hausa.

gTTS creates a Hausa audio file.

Output: The translated text is displayed in a green success box, and the audio plays automatically.

5. Deployment Requirements
To move this project from a local laptop to a live server, the following are required:

Python 3.9+ Environment: The programming language used to run the logic.

FFmpeg Software: A system-level dependency required by Whisper for audio file manipulation.

Library Dependencies: Including streamlit, openai-whisper, deep-translator, and gTTS.

6. Conclusion
This project demonstrates the power of integrating multiple AI models into a single, user-friendly interface. It specifically addresses the need for local language digital tools in Nigeria, providing a solid foundation for further development in education, commerce, and tourism.