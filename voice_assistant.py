import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import sounddevice as sd
from scipy.io.wavfile import write
import tempfile
import os

engine = pyttsx3.init()
engine.setProperty('rate', 200)

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    print("Listening... speak now")
    fs = 44100
    seconds = 3
    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()

    # Save to temp file and let SpeechRecognition read it
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        temp_path = f.name
    write(temp_path, fs, recording)

    r = sr.Recognizer()
    try:
        with sr.AudioFile(temp_path) as source:
            audio = r.record(source)
        command = r.recognize_google(audio)
        print(f"You said: {command}")
        os.remove(temp_path)
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand. Please repeat.")
        return ""
    except sr.RequestError:
        speak("Sorry, I am having trouble connecting to the internet.")
        return ""
    finally:
        if os.path.exists(temp_path):
            try: os.remove(temp_path)
            except: pass

def main():
    speak("Hello! I am your voice assistant. Say hello, ask time, date, or search for something. Say exit to stop.")
    while True:
        command = listen()
        if not command:
            continue
        if "hello" in command:
            speak("Hello! How can I help you today?")
        elif "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {now}")
        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {today}")
        elif "search" in command:
            topic = command.replace("search for", "").replace("search", "").strip()
            if topic == "" or topic == "something":
                speak("What do you want to search for?")
                topic = listen()
            if topic:
                speak(f"Searching for {topic}")
                print(f"Searching for {topic}...")
                webbrowser.open(f"https://www.google.com/search?q={topic}")
            if topic:
                speak(f"Searching for {topic}")
                webbrowser.open(f"https://www.google.com/search?q={topic}")
        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")
        elif "exit" in command or "stop" in command or "bye" in command:
            speak("Goodbye! Have a nice day.")
            break
        else:
            speak("Sorry, I did not understand. Please repeat.")

if __name__ == "__main__":
    main()
