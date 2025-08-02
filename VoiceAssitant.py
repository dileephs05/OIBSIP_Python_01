import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading
import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import smtplib
import requests
import wolframalpha

# =================== Configuration - REPLACE WITH YOUR DETAILS ===================
OPENWEATHERMAP_API_KEY = 'YOUR_OPENWEATHERMAP_API_KEY'
WOLFRAMALPHA_APP_ID = 'YOUR_WOLFRAMALPHA_APP_ID'
EMAIL_ADDRESS = 'YOUR_EMAIL@gmail.com'
EMAIL_PASSWORD = 'YOUR_EMAIL_PASSWORD_OR_APP_PASSWORD'  # Use app password if 2FA enabled
# ================================================================================

# Initialize Text-to-Speech engine
engine = pyttsx3.init()

# Initialize WolframAlpha client
wolfram_client = wolframalpha.Client(WOLFRAMALPHA_APP_ID)

# =================== Helper Functions ===================

def speak(text):
    """ Speak out the text using pyttsx3 """
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def fetch_weather(city):
    """ Get weather info from OpenWeatherMap """
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHERMAP_API_KEY}&units=metric"
    try:
        response = requests.get(url).json()
        if response.get("cod") != "404":
            weather_desc = response["weather"][0]["description"]
            temp = response["main"]["temp"]
            return f"The weather in {city} is {weather_desc} with a temperature of {temp}°C."
        else:
            return "City not found."
    except Exception as e:
        print("Weather API error:", e)
        return "Sorry, I couldn't fetch the weather right now."

def send_email(to_address, content):
    """ Send an email using SMTP """
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, to_address, content)
        server.quit()
        return True
    except Exception as e:
        print("Email sending error:", e)
        return False

def take_command():
    """ Listen from microphone and return recognized text """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        update_output("Listening...\n")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source, phrase_time_limit=5)
    try:
        update_output("Recognizing...\n")
        query = recognizer.recognize_google(audio, language='en-in')
        update_output(f"User: {query}\n")
        return query.lower()
    except sr.UnknownValueError:
        update_output("Could not understand audio, please try again.\n")
        speak("Could not understand audio, please try again.")
        return None
    except sr.RequestError:
        update_output("Speech Recognition service is down.\n")
        speak("Speech Recognition service is down.")
        return None
    except Exception as e:
        update_output(f"Error: {e}\n")
        speak("Sorry, an error occurred.")
        return None

def update_output(text):
    """ Update the text area in the GUI """
    output_area.config(state=tk.NORMAL)
    output_area.insert(tk.END, text)
    output_area.see(tk.END)
    output_area.config(state=tk.DISABLED)

def greet():
    """ Greet the user based on time """
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        greet_msg = "Good morning!"
    elif 12 <= hour < 18:
        greet_msg = "Good afternoon!"
    else:
        greet_msg = "Good evening!"
    speak(greet_msg)
    update_output(f"Assistant: {greet_msg}\n")
    speak("I am your assistant. How can I help you?")
    update_output("Assistant: I am your assistant. How can I help you?\n")

# =================== Core command processing ===================

def handle_query(query):
    if not query:
        update_output("Assistant: Sorry, I did not get that. Please try again.\n")
        return

    # Exit commands
    if any(phrase in query for phrase in ['exit', 'bye', 'quit', 'stop']):
        speak('Goodbye! Have a nice day!')
        update_output("Assistant: Goodbye! Have a nice day!\n")
        root.quit()
        return

    # Wikipedia search triggers
    if 'wikipedia' in query or query.startswith('tell me about'):
        if 'wikipedia' in query:
            topic = query.replace('wikipedia', '').strip()
        else:
            topic = query.replace('tell me about', '').strip()
        if topic:
            speak(f"Searching Wikipedia for {topic}")
            update_output(f"Assistant: Searching Wikipedia for {topic}\n")
            try:
                results = wikipedia.summary(topic, sentences=2)
                speak(results)
                update_output(f"Assistant: {results}\n")
            except Exception:
                speak("Sorry, I could not find any information on Wikipedia.")
                update_output("Assistant: No Wikipedia results found.\n")
        else:
            speak("Please tell me what you want to search on Wikipedia.")
            update_output("Assistant: Please specify a topic for Wikipedia search.\n")
        return

    # Open websites
    if any(phrase in query for phrase in ['open youtube', 'youtube']):
        speak("Opening YouTube.")
        update_output("Assistant: Opening YouTube.\n")
        webbrowser.open('https://www.youtube.com')
        return

    if any(phrase in query for phrase in ['open google', 'google']):
        speak("Opening Google.")
        update_output("Assistant: Opening Google.\n")
        webbrowser.open('https://www.google.com')
        return

    if 'open stackoverflow' in query:
        speak("Opening Stack Overflow.")
        update_output("Assistant: Opening Stack Overflow.\n")
        webbrowser.open('https://stackoverflow.com')
        return

    # Time request
    if "time" in query:
        str_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The current time is {str_time}")
        update_output(f"Assistant: The current time is {str_time}\n")
        return

    # Date request
    if "date" in query:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {today}")
        update_output(f"Assistant: Today is {today}\n")
        return

    # Weather information
    if "weather" in query:
        speak("Please tell me the city name.")
        update_output("Assistant: Please tell me the city name.\n")
        city = take_command()
        if city:
            weather_report = fetch_weather(city)
            speak(weather_report)
            update_output(f"Assistant: {weather_report}\n")
        else:
            speak("I did not understand the city name.")
            update_output("Assistant: City name not understood.\n")
        return

    # Send email
    if "send email" in query:
        try:
            speak("What should I say in the email?")
            update_output("Assistant: What should I say in the email?\n")
            content = take_command()
            speak("Please provide the recipient email address.")
            update_output("Assistant: Please provide the recipient email address.\n")
            to = take_command()
            if to and content:
                success = send_email(to, content)
                if success:
                    speak("Email sent successfully.")
                    update_output("Assistant: Email sent successfully.\n")
                else:
                    speak("Sorry, I was unable to send the email.")
                    update_output("Assistant: Failed to send email.\n")
            else:
                speak("Invalid email or content.")
                update_output("Assistant: Invalid email or content.\n")
        except Exception:
            speak("Sorry, I couldn't send the email.")
            update_output("Assistant: An error occurred while sending email.\n")
        return

    # WolframAlpha queries for calculations and factual questions
    if any(phrase in query for phrase in ['calculate', 'what is', 'who is', 'question']):
        try:
            res = wolfram_client.query(query)
            answer = next(res.results).text
            speak(f"The answer is {answer}")
            update_output(f"Assistant: The answer is {answer}\n")
        except Exception:
            speak("Sorry, I couldn't compute the answer. Should I search the web instead?")
            update_output("Assistant: Couldn't compute answer. Search the web instead? (yes/no)\n")

            ans = take_command()
            if ans and 'yes' in ans:
                webbrowser.open(f"https://www.google.com/search?q={query}")
                update_output(f"Assistant: Searching web for {query}\n")
            else:
                speak("Okay, let me know how else I can help you.")
                update_output("Assistant: Okay, let me know how else I can help you.\n")
        return

    # Default fallback: Ask user if they want web search
    speak("I didn't understand your request. Do you want me to search the web for you?")
    update_output("Assistant: I didn't understand your request. Search web? (yes/no)\n")
    ans = take_command()
    if ans and 'yes' in ans:
        webbrowser.open(f"https://www.google.com/search?q={query}")
        update_output(f"Assistant: Searching web for {query}\n")
    else:
        speak("Okay, please try another command.")
        update_output("Assistant: Okay, please try another command.\n")

# =================== GUI and Threading ===================

def start_voice_command():
    """ Run the voice input and handling in a separate thread """
    threading.Thread(target=listen_and_process, daemon=True).start()

def listen_and_process():
    query = take_command()
    if query:
        handle_query(query)
    else:
        # No recognition
        update_output("Assistant: Could not understand audio. Please try again or type your command below.\n")
        speak("Could not understand audio. Please try again or type your command below.")

def on_text_enter(event=None):
    """ Handle the typed command on pressing Enter or Send """
    query = text_entry.get().strip()
    if query == '':
        return
    text_entry.delete(0, tk.END)
    update_output(f"User: {query}\n")
    handle_query(query)

def on_closing():
    if messagebox.askokcancel("Quit", "Do you want to quit?"):
        root.destroy()

# =================== Build GUI ===================

root = tk.Tk()
root.title("Advanced Voice Assistant")
root.geometry("700x550")

frame = tk.Frame(root)
frame.pack(pady=10)

start_btn = tk.Button(frame, text="Start Listening", font=("Arial", 12), command=start_voice_command)
start_btn.grid(row=0, column=0, padx=5)

text_entry = tk.Entry(frame, font=("Arial", 14), width=50)
text_entry.grid(row=0, column=1, padx=5)
text_entry.bind("<Return>", on_text_enter)

send_btn = tk.Button(frame, text="Send", font=("Arial", 12), command=on_text_enter)
send_btn.grid(row=0, column=2, padx=5)

output_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=85, height=25, state=tk.DISABLED, font=("Arial", 12))
output_area.pack(padx=10, pady=10)

root.protocol("WM_DELETE_WINDOW", on_closing)

# Start with greeting and instructions
greet()

root.mainloop()
