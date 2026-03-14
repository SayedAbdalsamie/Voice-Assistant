import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import ollama
import os

recognizer = sr.Recognizer()


def speak(text):

    print("Assistant:", text)

    tts = gTTS(text=text, lang="en")

    filename = "voice.mp3"

    tts.save(filename)

    playsound(filename)

    os.remove(filename)


def listen():

    with sr.Microphone() as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:

            audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)

            text = recognizer.recognize_google(audio)

            print("You:", text)

            return text.lower()

        except:

            print("Could not understand")

            return ""


def ask_llama(prompt):

    response = ollama.chat(
        model="llama3", messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


speak("Voice assistant started")

while True:

    text = listen()

    if text == "":
        continue

    if "goodbye" in text:
        speak("Goodbye")
        break

    response = ask_llama(text)

    speak(response[:300])
