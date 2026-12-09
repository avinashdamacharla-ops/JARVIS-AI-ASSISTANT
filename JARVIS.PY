
import speech_recognition as sr
import pyttsx3
import webbrowser
import subprocess
import urllib.parse
import time

engine = pyttsx3.init()
engine.setProperty("rate", 175)
recognizer = sr.Recognizer()

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def handle_command(command):
    command = command.lower().strip()

    if "open notepad" in command:
        subprocess.Popen(["notepad.exe"])
        speak("Opening Notepad.")

    elif "open calculator" in command:
        subprocess.Popen(["calc.exe"])
        speak("Opening Calculator.")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google.")

    elif command.startswith("search for "):
        query = command[len("search for "):]
        url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
        webbrowser.open(url)
        speak("Here are your search results.")

    elif "what time" in command:
        speak("The time is " + time.strftime("%I:%M %p"))

    elif "stop jarvis" in command or "goodbye" in command:
        speak("Goodbye. JARVIS shutting down.")
        return False

    else:
        speak("I don't know that command yet.")

    return True

def main():
    speak("JARVIS online. Say Jarvis followed by a command.")

    with sr.Microphone() as source:
        speak("Calibrating microphone.")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        while True:
            try:
                print("Listening...")
                audio = recognizer.listen(
                    source, timeout=5, phrase_time_limit=7
                )
                text = recognizer.recognize_google(audio)
                print("You:", text)

                if "jarvis" in text.lower():
                    command = text.lower().split("jarvis", 1)[1].strip()
                    if not command:
                        speak("Yes? What can I do for you?")
                        continue
                    if not handle_command(command):
                        break

            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except sr.RequestError:
                speak("Speech recognition needs internet.")
                time.sleep(2)
            except KeyboardInterrupt:
                break

    speak("JARVIS offline.")

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("Error:", error)
