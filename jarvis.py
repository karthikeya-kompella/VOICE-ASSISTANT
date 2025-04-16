import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import sys
import psutil

import subprocess


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')


engine.setProperty('voice', voices[1].id)  

def speak(audio):
    """Function to make the assistant speak"""
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    """Function to wish based on the time of the day"""
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning, AGENT!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon, AGENT!")
    else:
        speak("Good Evening, AGENT!")

    speak("I am your ASSISTANT . Please tell me how may I help you")

def takeCommand():
    """Function to take voice input from the user"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        print("Say that again please...")
        return "None"
    return query

def closeApplication(app_name):
    """Function to close applications by name"""
    for proc in psutil.process_iter(attrs=['pid', 'name']):
        if app_name.lower() in proc.info['name'].lower():
            os.kill(proc.info['pid'], 9) 
            speak(f"{app_name} has been closed.")
            return
    speak(f"{app_name} not found.")

def shutdownSystem():
    """Function to shutdown the system"""
    speak("Shutting down the system now.")
    subprocess.run(["shutdown", "/s", "/t", "1"]) 

def openWebsite(query):
    """Function to open a website"""
    if 'youtube' in query:
        webbrowser.open("youtube.com")
    elif 'google' in query:
        webbrowser.open("google.com")
    elif 'stackoverflow' in query:
        webbrowser.open("stackoverflow.com")

def playMusic():
    """Function to play music from the local directory"""
    music_dir = r"C:\music"  
    if os.path.exists(music_dir):
        songs = [song for song in os.listdir(music_dir) if song.endswith(('.mp3', '.wav'))]
        if songs:
            print(f"Playing: {songs[0]}")
            os.startfile(os.path.join(music_dir, songs[0]))
        else:
            speak("No music files found in the directory.")
    else:
        speak("Music directory not found.")

if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()

        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'open youtube' in query:
            openWebsite("youtube")

        elif 'open google' in query:
            openWebsite("google")

        elif 'open stackoverflow' in query:
            openWebsite("stackoverflow")

        elif 'play music' in query:
            playMusic()

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")  
            speak(f"Sir, the time is {strTime}")

        elif 'open code' in query:
            codePath = "C:\\Users\\Haris\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'close notepad' in query:
            closeApplication("notepad")

        elif 'close calculator' in query:
            closeApplication("calculator")

        elif 'shutdown the system' in query:
            shutdownSystem()

        elif 'exit' in query:
            speak("Goodbye!")
            break

        else:
            print("No query matched")
