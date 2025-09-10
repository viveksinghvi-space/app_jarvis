import speech_recognition as sr
import webbrowser # For opening a web browser
import pyttsx3 # For text to speech 
import musicLibrary
import requests
from openai import OpenAI

recognizer = sr.Recognizer() # recognizer object to help program take and recognize whatever we speak.
engine = pyttsx3.init()
newsapi = "66de5cda533149d38d1cb62e6a0456b6"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def aiProcess(command):
    client = OpenAI(
    api_key= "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")


    completion =  client.chat.completions.create(
        model= "gpt-4",
        messages= [
        { "role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google cloud. Give short responses please." },
        {
            "role": "user",
            "content": command,
        },
    ],
)

    return completion.choices[0].message.content

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        if r.status_code == 200:
            #parse the Json response
            data = r.json()
            #extract the articles
            articles = data.get('articles', [])
            #print the headlines
            for article in articles:
                speak(article['title'])
    else:
        # Let open Ai handle the request
        output = aiProcess(c)
        speak(output)



if __name__ == "__main__":
    speak("Intializing Jarvis...")
    
    while True:
        # Listen for the wake word "Jarvis"
        # Obtain audio from microphone
        r = sr.Recognizer()
       

        print("Listening...")
        try:
             with sr.Microphone() as source:
                 print("recognizing...")
                 audio = r.listen(source, timeout=2,phrase_time_limit=1)
             word = r.recognize_google(audio) # type: ignore
             if(word.lower()== "jarvis"):
                 speak("Ya")
                 # Listen for command
                 with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio) # type: ignore


                    processCommand(command)
        
        except Exception as e:
            print("Error; {0}".format(e))