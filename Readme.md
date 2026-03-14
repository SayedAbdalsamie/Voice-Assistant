# 🎤 AI Voice Assistant

A real-time **AI Voice Assistant** built with Python that listens to user speech, converts it into text, sends the request to a Large Language Model, and responds with voice.

This project demonstrates how to build a simple voice-based AI system similar to modern assistants like Siri or Alexa.

---

# 🚀 Features

* 🎤 Speech-to-Text using SpeechRecognition
* 🧠 AI responses powered by Llama 3 via Ollama
* 🔊 Text-to-Speech voice output
* 🔄 Continuous conversation loop
* 🖥️ Runs locally on your machine

---

# 🧠 System Architecture

Microphone → Speech Recognition → LLM (Llama3) → Text Response → Text to Speech → Speaker

---

# 🛠️ Technologies Used

* Python
* SpeechRecognition
* gTTS (Google Text-to-Speech)
* Ollama
* Llama 3

---

# 📦 Installation

Clone the repository:

```
git clone https://github.com/SayedAbdalsamie/Voice-Assistant.git
cd Voice-Assistant
```

Create virtual environment:

```
python -m venv venv
```

Activate environment:

Windows:

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# ▶️ Run the Project

Make sure Ollama is installed and the Llama3 model is available:

```
ollama run llama3
```

Then run the assistant:

```
python voice_assistant.py
```

---

# 💬 Example Interaction

User:

```
What is machine learning?
```

Assistant:

```
Machine learning is a field of artificial intelligence that allows computers to learn from data and improve their performance without being explicitly programmed.
```

---

# 📂 Project Structure

```
voice-assistant
│
├── voice_assistant.py
├── requirements.txt
└── README.md
```

---

# ⚠️ Requirements

* Python 3.9+
* Microphone
* Internet connection (for Speech Recognition)

---

# 📹 Demo

A short demo video is included showing the assistant responding to voice commands in real time.

---

# 📌 Future Improvements

* Wake word detection ("Hey Assistant")
* Better speech recognition models
* Conversation memory
* GUI interface
* Faster response pipeline

---

# 👨‍💻 Author

Sayed Mohammed
Machine Learning Engineer
