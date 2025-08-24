# Voice Assistant (Wake Word + Commands)

This is a simple **Python voice assistant** that listens for a wake word (default: `alexa`) and performs basic commands like opening websites or playing music.  
It uses `speechrecognition` for speech-to-text and `pyttsx3` for text-to-speech.

---

## Features
- Wake word detection (`alexa`)
- Voice commands:
  - "open youtube"
  - "open <'any website'>"
  - "play music"
- Text-to-speech responses

---

## Requirements
- Python 3.8 or higher
- Microphone and working internet connection

---

## Dependencies
This project uses the following Python libraries:
- [speechrecognition](https://pypi.org/project/SpeechRecognition/)  
- [pyttsx3](https://pypi.org/project/pyttsx3/)  
- [pyaudio](https://pypi.org/project/PyAudio/)  
- [random] *(built-in with Python)*  
- [time] *(built-in with Python)*  
- [webbrowser] *(built-in with Python)*  

You can install all required packages at once using:
```bash
pip install -r requirements.txt
