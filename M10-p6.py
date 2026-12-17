
import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser

# Initialize Jarvis
engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except:
        speak("Sorry, I did not understand.")
        return ""

# Welcome message
speak("Hello! I am Jarvis. How can I help you?")

while True:
    command = listen()

    if "hello" in command:
        speak("Hello! Nice to meet you.")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is " + time)

    elif "date" in command:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + date)

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "stop" in command or "exit" in command:
        speak("Goodbye! Have a nice day.")
        break

    elif command:
        speak("Sorry, I don't know that command.")
