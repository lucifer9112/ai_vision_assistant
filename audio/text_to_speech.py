import pyttsx3

engine = None

def speak_text(text):
    global engine
    if engine is None:
        engine = pyttsx3.init()

    engine.say(text)
    engine.runAndWait()