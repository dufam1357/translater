import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
duration = 5 
sample_rate = 44100
c = input('напиши язык = англ-EN,испанский-ES')
print('говорите')
recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate, # частота дискретизации
    channels=1, # 1 — это моно
    dtype="int16") # формат аудиоданных
sd.wait() # ждём завершения записи
wav.write("output.wav", sample_rate, recording)
print("Запись завершена, теперь распознаём...")

with sr.AudioFile("output.wav") as source:
    recognizer = sr.Recognizer()
    audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="ru-RU")
        print("Ты сказал:", text)
        t = Translator()
        trans = t.translate(text, dest=c).text
        print(trans)
    except sr.UnknownValueError:
        print('не удалось распзнать речь')
    except sr.RequestError as e:
        print(f"Ошибка сервиса: {e}")