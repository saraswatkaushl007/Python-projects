import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import os
import sys
    
# Initialize the speech engine
engine = pyttsx3.init()

# Set properties for speech engine (optional)
engine.setProperty('rate', 150)  # Speed of speech
engine.setProperty('volume', 1)  # Volume level (0.0 to 1.0)

# Function to make Jarvis speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to listen to the user's command via the microphone
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for commands...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print(f"User said: {command}\n")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand that.")
        return ""
    except sr.RequestError:
        speak("Sorry, I'm having trouble connecting to the speech service.")
        return ""

# Function to get the current time
def tell_time():
    now = datetime.datetime.now()
    time_str = now.strftime("%H:%M:%S")
    speak(f"The current time is {time_str}")

# Function to open a website
def open_website(website):
    webbrowser.open(website)
    speak(f"Opening {website}")

# Function to search Google
def search_google(query):
    query = query.replace("search", "").strip()
    webbrowser.open(f"https://www.google.com/search?q={query}")
    speak(f"Searching for {query} on Google")

# Function to tell a joke
def tell_joke():
    joke = "Why don't scientists trust atoms? Because they make up everything!"
    speak(joke)

# Function to shut down the program
def shutdown():
    speak("Shutting down. Goodbye!")
    sys.exit()

# Main function to process commands
def jarvis():
    speak("Hello, I'm Jarvis. How can I assist you today?")
    speak('''
''')
    
    while True:
        command = listen()
        
        if "time" in command:
            tell_time()
        elif "open" in command:
            if "youtube" in command:
                open_website("https://www.youtube.com")
            elif "google" in command:
                open_website("https://www.google.com")
            else:
                speak("I can open websites like YouTube or Google. Please specify.")
        elif "search" in command:
            search_google(command)
        elif "joke" in command:
            tell_joke()
        elif "shutdown" in command:
            shutdown()
        else:
            speak("I'm sorry, I did not understand that command. Please try again.")

# Run the Jarvis program
if __name__ == "__main__":
    jarvis()