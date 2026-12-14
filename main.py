
import speech_recognition as sr
import webbrowser
import pyttsx3
import youtubeMusic
from openAI import ask_ai
import cv2
from faster_whisper import WhisperModel
import tempfile
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Faster-Whisper model
model = WhisperModel("base", device="cpu", compute_type="int8")


def transcribe_audio(audio):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp:
        temp.write(audio.get_wav_data())
        audio_path = temp.name

    try:
        segments, info = model.transcribe(
            audio_path,
            language="en",
            beam_size=5,
            vad_filter=True
        )
        text = " ".join(segment.text for segment in segments)
        return text.strip()

    finally:
        os.remove(audio_path)


def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 155)
    engine.setProperty('volume', 2.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def open_camera():
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        speak("Sorry, I cannot access your camera.")
        return

    speak("Camera is now open.")

    while True:
        success, frame = camera.read()

        if not success:
            break

        cv2.imshow("Rachel Camera", frame)

        # Press z to close the camera
        if cv2.waitKey(1) & 0xFF == ord('z'):
            break

    camera.release()
    cv2.destroyAllWindows()


def processCommand(c):
    if "open google" in c.lower():
        speak("opening Google")
        webbrowser.open("https://www.google.com/")
        
    elif "open youtube" in c.lower():
        speak("opening Youtube")
        webbrowser.open("https://www.youtube.com/")
        
    elif "open linkedin" in c.lower():
        webbrowser.open("https://www.linkedin.com/feed/foryou/")
        speak("opening Linkedin")
        
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = youtubeMusic.songs[song]
        speak(f"Playing {song} song on youtube")
        webbrowser.open(link)
        
    elif "open camera" in c.lower():
        open_camera()

    else:
        try:
            print(c)
            speak("Let me think")

            answer = ask_ai(c)

            print("Rachel:", answer)
            speak(answer)

        except Exception as e:
            print("OpenAI Error:", e)
            speak("Sorry, I am having trouble connecting.")


if __name__ == "__main__":
    speak("Activating Rachel")
    # obtain audio from the microphone
    while True:
        r = sr.Recognizer()

        # recognize speech using Faster-Whisper
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source)

            word = transcribe_audio(audio)
            print(word)

            if (word.lower() == "rachel"):
                print("Rachel Activated...")
                speak("Yes boss")
                with sr.Microphone() as source:
                    audio = r.listen(source)
                    comment = transcribe_audio(audio)

                    processCommand(comment)

        except sr.UnknownValueError:
            print("Speech could not be understood")
        except sr.RequestError as e:
            print("Speech recognition error; {0}".format(e))
            