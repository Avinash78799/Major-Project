import speech_recognition as sr

# Initialize the recognizer
recognizer = sr.Recognizer()

# Capture audio from the microphone
with sr.Microphone() as source:
    print("Please start speaking...")
    audio = recognizer.listen(source)

    print("Audio capture complete.")

# Recognize speech using Google Web Speech API
try:
    print("Transcription: " + recognizer.recognize_google(audio))
except sr.UnknownValueError:
    print("Google Web Speech API could not understand the audio")
except sr.RequestError as e:
    print("Could not request results from Google Web Speech API; {0}".format(e))
