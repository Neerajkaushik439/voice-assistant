import speech_recognition as sr
import pyttsx3
import webbrowser
import time
import random

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()



def processcommand(command):
    command = command.lower()
    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")
    elif "open " in command:
        webbrowser.open(f"https://www.{command.split('open ')[1]}.com")
        speak(f"Opening {command.split('open ')[1]}")
    elif "play music" in command:
        webbrowser.open("https://www.youtube.com/watch?v=BAr-KBVnhfY&list=RDBAr-KBVnhfY&start_radio=1")
        speak("Playing music")
    else:
        speak("Sorry, I didn't understand that.")

if __name__ == "__main__":
    speak("Hello?")

    recognizer = sr.Recognizer()

    while True:
        try:
            # Step 1: Listen for wake word
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                print("listening...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            word = recognizer.recognize_google(audio).lower()
            
            

            if "alexa" in word:
            
                
                print("Wake word detected. Listening for command...")
                time.sleep(0.5)
               

                # Give a small pause to avoid overlap
               

                # Step 2: Listen for command in a NEW microphone session
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=1)
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    command = recognizer.recognize_google(audio)

                print(f"Command: {command}")
                processcommand(command)

        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
        except Exception as e:
            print(f"Error: {e}")
