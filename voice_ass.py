import pyttsx3
import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer
import datetime
import webbrowser
import pyjokes
import os

# ----------- TEXT TO SPEECH -----------
engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# ----------- LOAD MODEL -----------
model = Model("vosk-model-small-en-us-0.15")

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

# ----------- TAKE VOICE INPUT -----------
def take_command():
    recognizer = KaldiRecognizer(model, 16000)

    with sd.RawInputStream(samplerate=16000, blocksize=8000,
                           dtype='int16', channels=1, callback=callback):

        print("Listening...")

        while True:
            data = q.get()

            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                command = result.get("text", "")
                print("You:", command)
                return command

# ----------- START -----------
speak("Hello, I am Jarvis")

while True:
    command = take_command()

    # TIME
    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak("Time is " + now)

    # OPEN YOUTUBE
    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    # OPEN CHROME
    elif "open chrome" in command:
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
        speak("Opening Chrome")

    # OPEN VS CODE
    elif "open code" in command:
        os.startfile("C:\\Users\\User\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")
        speak("Opening Visual Studio Code")

    # WEATHER
    elif "weather" in command:
        speak("Opening weather information")
        webbrowser.open("https://www.google.com/search?q=weather")

    # JOKE
    elif "joke" in command:
        speak(pyjokes.get_joke())

    # EXIT
    elif "exit" in command:
        speak("Goodbye")
        break

    else:
        speak("I did not understand")