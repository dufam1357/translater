import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import random , time
from googletrans import Translator
duration = 5 
sample_rate = 44100
live = 3
c = input('напиши язык = англ-EN,испанский-ES')
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}
a = input('какой УРОВЕНЬ ты выбираешь?')
words = words_by_level[a]
random.shuffle(words)
for word in words:
    if live <= 0:
        print('ты проиграл💀')
        break
    print(f'ваше слово {word}')
    time.sleep(8)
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
            text = recognizer.recognize_google(audio, language=c)
            print("Ты сказал:", text)
            t = Translator()
            trans = t.translate(word, dest=c).text
            print(trans)
            if text.lower() == trans.lower():
                print('все совпадает молодец😁')
            else:
                print('нет не правильно😥')
                live -= 1
                print('у тебя отнялоась 1 жизнь, осталось' , live)
        except sr.UnknownValueError:
            print('не удалось распознать речь')
        except sr.RequestError as e:
            print(f"Ошибка сервиса: {e}")
            