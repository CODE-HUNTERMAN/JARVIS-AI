# JARVIS AI - FINAL FULL CODE
# ===========================

import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import pywhatkit
import pyjokes
import requests
import json
import openai
import random
import pyautogui
from googletrans import Translator

# Set your API keys here
OPENWEATHER_API = "your_openweather_api"
NEWS_API = "your_newsapi_key"
OPENAI_API = "your_openai_key"
openai.api_key = OPENAI_API

engine = pyttsx3.init()
engine.setProperty('rate', 175)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# Speak Function
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# Wish Function
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am Jarvis. How can I assist you today?")

# Take Command
def takeCommand():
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
    return query.lower()

# ChatGPT Integration
def chat_with_gpt(prompt):
    try:
        completion = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=100
        )
        response = completion.choices[0].text.strip()
        speak(response)
    except Exception as e:
        speak("Sorry, I could not connect to ChatGPT.")

# NewsAPI
def read_news():
    try:
        url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API}"
        news = requests.get(url).json()
        articles = news['articles'][:5]
        for article in articles:
            speak(article['title'])
    except:
        speak("Sorry, I couldn't fetch news.")

# Weather Report
def get_weather(city="Delhi"):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API}&units=metric"
        response = requests.get(url).json()
        temp = response['main']['temp']
        description = response['weather'][0]['description']
        speak(f"It is {temp} degrees Celsius with {description} in {city}.")
    except:
        speak("Weather service is unavailable.")

# To-do List
TODO_FILE = "todo.txt"
def add_todo(task):
    with open(TODO_FILE, "a") as file:
        file.write(task + "\n")
    speak("Task added.")

def read_todo():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as file:
            tasks = file.readlines()
        for task in tasks:
            speak(task.strip())
    else:
        speak("You have no tasks.")

# Dictionary Meaning
from PyDictionary import PyDictionary
dictionary = PyDictionary()
def get_meaning(word):
    try:
        meaning = dictionary.meaning(word)
        if meaning:
            for key in meaning:
                speak(f"As a {key}, {word} means: {meaning[key][0]}")
                break
        else:
            speak("No meaning found.")
    except:
        speak("Error in dictionary.")

# Translator
translator = Translator()
def translate_text(text, dest='hi'):
    try:
        translated = translator.translate(text, dest=dest)
        speak(translated.text)
    except:
        speak("Sorry, translation failed.")

# GPT Memory Feature (very basic)
memory_file = "jarvis_memory.txt"
def remember_this(fact):
    with open(memory_file, "a") as f:
        f.write(fact + "\n")
    speak("I will remember that.")

def recall_memory():
    if os.path.exists(memory_file):
        with open(memory_file, "r") as f:
            facts = f.readlines()
        speak("Here's what I remember:")
        for fact in facts:
            speak(fact.strip())
    else:
        speak("I don't remember anything yet.")

# Launch Game
def launch_game(path):
    if os.path.exists(path):
        os.startfile(path)
    else:
        speak("Game path not found.")

# MAIN LOOP
if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand()
        if query == "none":
            continue

        elif "wikipedia" in query:
            speak("Searching Wikipedia...")
            result = wikipedia.summary(query.replace("wikipedia", ""), sentences=2)
            speak("According to Wikipedia")
            speak(result)

        elif "open youtube" in query:
            webbrowser.open("https://youtube.com")

        elif "open google" in query:
            webbrowser.open("https://google.com")

        elif "play on youtube" in query:
            song = query.replace("play on youtube", "")
            pywhatkit.playonyt(song)

        elif "joke" in query:
            speak(pyjokes.get_joke())

        elif "news" in query:
            read_news()

        elif "weather" in query:
            get_weather()

        elif "add task" in query:
            task = query.replace("add task", "")
            add_todo(task)

        elif "read tasks" in query:
            read_todo()

        elif "chat" in query:
            prompt = query.replace("chat", "")
            chat_with_gpt(prompt)

        elif "meaning of" in query:
            word = query.replace("meaning of", "").strip()
            get_meaning(word)

        elif "translate" in query:
            text = query.replace("translate", "").strip()
            translate_text(text)

        elif "remember that" in query:
            fact = query.replace("remember that", "").strip()
            remember_this(fact)

        elif "what do you remember" in query:
            recall_memory()

        elif "launch game" in query:
            # Example: launch_game("C:\\Games\\GTA5\\GTAVLauncher.exe")
            launch_game("your_game_path_here")

        elif "exit" in query or "quit" in query:
            speak("Goodbye!")
            break

        else:
            speak("Do you want me to search this on Google?")
