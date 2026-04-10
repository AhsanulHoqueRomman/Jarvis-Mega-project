import pyttsx3
import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer
import datetime
import webbrowser
import pyjokes
import os
import time


# CREATE SPEECH ENGINE
engine = pyttsx3.init("sapi5")             # pyttsx3 is used for text-to-speech (Jarvis speaks) #Create a speech engine and store it in engine
engine.setProperty('rate', 170)

def speak(text):
    try:
        print("Jarvis:", text)          # Show what jarvis saying on screen
        engine.say(text)                # Tell engine to speak the given text
        engine.runAndWait()             # Start speaking and Wait until speech is finished
        engine.stop()
        time.sleep(0.3) 
    except Exception as e:
        print("Speech error:", e)


# LOAD VOSK SPEECH MODEL
model = Model("vosk-model-small-en-us-0.15")        # This model converts spoken audio to text (offline) 


# CREATE AUDIO QUEUE
q = queue.Queue()                    # Queue stores microphone audio chunks temporarily and Creating a queue to store incoming audio data


def callback(indata, frames, time, status):             # This function is called automatically when microphone captures audio
    q.put(bytes(indata))                                # Convert audio data to bytes and store in queue, put is used for inserting into queue


# TAKE VOICE INPUT FUNCTION
def take_command():

    recognizer = KaldiRecognizer(model, 16000)         # Recognizer converts speech into text, Here model is previusly loaded and 16000 is sample rate or audio quality.

    stream = sd.RawInputStream(             #RawInputStream is class that captures microphone audio
        samplerate=16000,               #amplerate=16000 means audio quality , channels=1 means mono audio , callback=callback is for function to receive data
        blocksize=8000,         
        dtype='int16',
        channels=1,
        callback=callback
    )
        # Start microphone stream
    stream.start()
    print("Listening...")

    while True:
        data = q.get()
        # Get audio data from queue

        if recognizer.AcceptWaveform(data):                    # If speech is complete
            result = json.loads(recognizer.Result())           # Convert JSON string → Python dictionary
            command = result.get("text", "").lower().strip()   # Extract spoken text safely


            if command:
                print("You:", command)

                stream.stop()
                stream.close()
                
                return command
                # Return only if command is not empty



# COMMAND FUNCTIONS


def tell_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    speak("Time is " + now)


def open_youtube():
    webbrowser.open("https://youtube.com")
    speak("Opening YouTube")


def open_chrome():
    os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
    speak("Opening Chrome")


def open_vscode():
    os.startfile("C:\\Users\\User\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")
    speak("Opening Visual Studio Code")


def tell_weather():
    speak("Opening weather information")
    webbrowser.open("https://www.google.com/search?q=weather")


def tell_joke():
    joke = pyjokes.get_joke()
    speak(joke)


# COMMAND MAP (KEYWORDS → FUNCTIONS)
commands = {
    "time": tell_time,
    "open youtube": open_youtube,
    "open chrome": open_chrome,
    "open code": open_vscode,
    "weather": tell_weather,
    "joke": tell_joke,
}


# START JARVIS
speak("Hello, I am Jarvis")


# MAIN LOOP
while True:

    command = take_command()
    # Get voice input

    time.sleep(0.1)
    # Small delay to prevent CPU overload (reduces lag)

    if not command:
        continue
        # Skip if nothing was detected

    # EXIT CONDITION
    if "exit" in command:
        speak("Goodbye")
        break

    matched = False

    # CHECK COMMANDS
    for key in commands:
        if key in command:
            commands[key]()   # Run matched function
            matched = True
            break

    # IF NO COMMAND MATCHED
    if not matched:
        speak("I did not understand")