
import speech_recognition as sr
import webbrowser
import pyttsx3
import music_library

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def process_command(c):
    print("Command received:", c)
    speak("You said " + c)
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    
    elif c.lower().startswith("play "):

        song = c.lower().replace("play ", "", 1).strip()

        link = music_library.music_lib.get(song)

        if link:
            speak("Playing " + song)
            webbrowser.open(link)

        else:
            speak("Sorry, this song is not in your music library.")
            print("Song not found:", song)

        

if __name__ == "__main__":

    speak("Initializing TARS!")

    recognizer.dynamic_energy_threshold = True
    recognizer.pause_threshold = 0.8

    while True:
        try:
            with sr.Microphone() as source:

                print("\nAdjusting background noise...")
                recognizer.adjust_for_ambient_noise(
                    source, duration=1
                )

                print("Say TARS to activate...")

                audio = recognizer.listen(
                    source,
                    timeout=10,
                    phrase_time_limit=3
                )

            print("Recognizing...")

            word = recognizer.recognize_google(
                audio,
                language="en-IN"
            )

            print("You said:", word)

            if any(w in word.lower().split() for w in ["tars", "stars"]):

                speak("Ya")
                print("TARS Activated!")

                with sr.Microphone() as source:

                    print("TARS Active... Give a command")

                    audio = recognizer.listen(
                        source,
                        timeout=10,
                        phrase_time_limit=5
                    )

                    command = recognizer.recognize_google(
                        audio,
                        language="en-IN"
                    )

                    process_command(command)

        except sr.WaitTimeoutError:
            print("No speech detected. Listening again...")

        except sr.UnknownValueError:
            print("Could not understand audio. Try again.")

        except sr.RequestError as e:
            print("Google API error:", e)
            break
