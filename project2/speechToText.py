import speech_recognition as sr
r = sr.Recognizer()

with sr.Microphone() as source:
    print('듣고있어요.')
    audio = r.listen(source)

text = r.recognize_google(audio, language='ko')
print(text)