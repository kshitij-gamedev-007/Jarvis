import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os

# pip install pocketsphinx

recognizer = sr.Recognizer()
engine = pyttsx3.init() 
newsapi = "d20b17e178b8491aa0dbfe26a89b5c5f"

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3') 

    # Initialize Pygame mixer
    pygame.mixer.init()

    # Load the MP3 file
    pygame.mixer.music.load('temp.mp3')

    # Play the MP3 file
    pygame.mixer.music.play()

    # Keep the program running until the music stops playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    os.remove("temp.mp3") 

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open amazon" in c.lower():
        webbrowser.open("https://amazon.com")
    elif c.lower().startswith("play"):
        # FIX: Extracts the full song name by replacing "play" and stripping spaces.
        song = c.lower().replace("play", "", 1).strip()
        # Access the dictionary correctly via the imported module
        if song in musicLibrary.music:
            link = musicLibrary.music[song]
            webbrowser.open(link)
            speak(f"Playing {song}")
        else:
            speak(f"I couldn't find the song {song} in your library.")


    elif "news" in c.lower():
        # Log API call attempt
        print(f"Fetching news from: https://newsapi.org/v2/top-headlines?country=in")
        
        r = requests.get(f"https://newsapi.org/v2/top-headlines?sources=bbc-news&apiKey={newsapi}")
        
        # Log the status code for better debugging
        print(f"News API Status Code: {r.status_code}")
        
        if r.status_code == 200:
            # Parse the JSON response
            data = r.json()
            
            # Extract the articles
            articles = data.get('articles', [])
            
            # Log the number of articles found
            print(f"Articles Found: {len(articles)}")
            
            # FIX: Only speak the headlines if articles were found
            if articles:
                speak("Here are the top headlines:")
                # Print the headlines
                for article in articles:
                    speak(article['title'])
            else:
                # Speak an informative message if no articles were found
                speak("I found no recent articles for India at this time.")

        # Handle API errors specifically
        elif r.status_code == 429:
            speak("I've reached the daily limit for the News service. Please try again later.")
            print("ERROR: News API daily request limit exceeded (Status 429).")
        elif r.status_code == 401:
            speak("There is an issue with the News API key. Please check its validity.")
            print("ERROR: News API Unauthorized (Status 401). Key might be invalid.")
        else:
            speak("I couldn't connect to the news service. Please check your internet connection or try again later.")
            print(f"ERROR: News API failed with status code {r.status_code}.")



if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()
         
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Yes how can i help you")
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)


        except Exception as e:
            print("Error; {0}".format(e))