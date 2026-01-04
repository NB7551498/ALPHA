import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from ai_gemini import aiProcess
from gtts import gTTS
import pygame
import os

# pip install pocketsphinx

recognizer = sr.Recognizer()
engine = pyttsx3.init() 
newsapi = os.getenv("NEWS_API_KEY")


def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    print(f"ALPHA: {text}")  # Print to terminal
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
    elif "open telegram" in c.lower():
        webbrowser.open("https://web.telegram.org/a/")    
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().replace("play ", "").strip()
        if song in musicLibrary.music:
            link = musicLibrary.music[song]
            speak(f"Playing {song} from library")
            webbrowser.open(link)
        else:
            # Song not in library - search on YouTube
            speak(f"Song {song} not found in library. Searching on YouTube")
            youtube_search_url = f"https://www.youtube.com/results?search_query={song.replace(' ', '+')}"
            webbrowser.open(youtube_search_url)
            print(f"Opened YouTube search for: {song}")

    elif "news" in c.lower():
        try:
            print("Fetching news...")
            speak("Fetching news from around the world and India")
            
            # Fetch world news
            r_world = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
            # Fetch India news
            r_india = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
            
            all_articles = []
            
            # Process world news
            if r_world.status_code == 200:
                data_world = r_world.json()
                articles_world = data_world.get('articles', [])
                all_articles.extend(articles_world)
                print(f"World news articles found: {len(articles_world)}")
            
            # Process India news
            if r_india.status_code == 200:
                data_india = r_india.json()
                articles_india = data_india.get('articles', [])
                all_articles.extend(articles_india)
                print(f"India news articles found: {len(articles_india)}")
            
            print(f"Total articles: {len(all_articles)}")
            
            if all_articles:
                speak("Here are the top news headlines from around the world and India")
                # Print the headlines (limit to 5)
                for i, article in enumerate(all_articles[:5]):
                    title = article.get('title', 'No title')
                    source = article.get('source', {}).get('name', 'Unknown source')
                    print(f"{i+1}. {title} (Source: {source})")
                    speak(title)
            else:
                speak("No news articles found at this moment. Please try again later.")
                print("No articles found from any source")
                
        except Exception as e:
            error_msg = f"Error fetching news: {str(e)}"
            print(error_msg)
            speak("Sorry, I could not fetch the news right now")

    else:
        # Let OpenAI handle the request
        output = aiProcess(c)
        speak(output) 





if __name__ == "__main__":
    speak("Initializing ALPHA....")
    while True:
        print("\n--- Choose Input Method ---")
        print("1. Speech Recognition (say 'alpha' to activate)")
        print("2. Text Input (type commands)")
        
        choice = input("Enter choice (1/2): ").strip()
        
        if choice == "1":
            # Speech recognition mode - continuous listening
            r = sr.Recognizer()
            print("Listening for 'alpha'...")
            try:
                with sr.Microphone() as source:
                    print("Listening...")
                    audio = r.listen(source, timeout=2, phrase_time_limit=1)
                word = r.recognize_google(audio)
                print(f"You said: {word}")
                if(word.lower() == "alpha"):
                    speak("Ya")
                    # Keep listening for multiple commands
                    while True:
                        try:
                            with sr.Microphone() as source:
                                print("ALPHA Active... Listening for command (say 'stop' to exit)")
                                audio = r.listen(source, timeout=5, phrase_time_limit=4)
                                command = r.recognize_google(audio)
                                print(f"Command: {command}")
                                
                                if command.lower() == "stop":
                                    print("Stopping ALPHA mode...")
                                    break
                                
                                processCommand(command)
                        except sr.UnknownValueError:
                            print("Sorry, I couldn't understand what you said.")
                        except sr.RequestError as e:
                            print(f"Network error: {e}")
                        except Exception as e:
                            print(f"Error: {e}")
                else:
                    print("Wake word not recognized. Please try again.")

            except sr.UnknownValueError:
                print("Sorry, I couldn't understand what you said.")
            except sr.RequestError as e:
                print(f"Network error: {e}")
            except Exception as e:
                print(f"Error: {e}")
        
        elif choice == "2":
            # Text input mode - continuous input
            print("Text Input Mode (type 'exit' to go back to menu)")
            while True:
                command = input("Enter command: ").strip()
                if command.lower() == "exit":
                    print("Exiting text input mode...")
                    break
                elif command:
                    print(f"Processing command: {command}")
                    processCommand(command)
                else:
                    print("No command entered. Try again.")
        
        else:
            print("Invalid choice. Please enter 1 or 2.")


