import os
import time
import random
import threading
import sounddevice as sd
import speech_recognition as sr
from scipy.io.wavfile import write
import tempfile
import pyttsx3
import pyautogui
import pytesseract
from PIL import Image
import unicodedata
import re
import subprocess

# =========================
# OCR CONFIG
# =========================
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\hd-s2\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

# =========================
# VOZ
# =========================
engine = pyttsx3.init()
engine.setProperty('rate', 180)

def falar(texto):
    print("Lilith:", texto)
    engine.say(texto)
    engine.runAndWait()
    time.sleep(0.2)

# =========================
# NORMALIZAÇÃO
# =========================
def normalizar(texto):
    texto = texto.lower()
    texto = unicodedata.normalize('NFKD', texto)
    texto = ''.join([c for c in texto if not unicodedata.combining(c)])
    texto = re.sub(r'\s+', ' ', texto).strip()
    return texto

# =========================
# OUVIR
# =========================
def ouvir():
    try:
        fs = 44100
        segundos = 4

        print("🎤 Ouvindo...")

        audio = sd.rec(int(segundos * fs), samplerate=fs, channels=1, dtype='int16')
        sd.wait()

        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        write(temp.name, fs, audio)

        r = sr.Recognizer()
        with sr.AudioFile(temp.name) as source:
            audio_data = r.record(source)

        texto = r.recognize_google(audio_data, language="pt-BR")
        print("Você:", texto)
        return normalizar(texto)

    except:
        return ""

# =========================
# VISÃO (OCR)
# =========================
def ver_tela():
    try:
        imagem = pyautogui.screenshot()
        texto = pytesseract.image_to_string(imagem, config="--psm 6")
        return texto.strip()
    except:
        return "Erro ao analisar tela."

# =========================
# ABRIR MENU INICIAR
# =========================
def abrir_menu_iniciar(nome):
    pyautogui.press("win")
    time.sleep(0.8)
    pyautogui.write(nome, interval=0.05)
    time.sleep(0.8)
    pyautogui.press("enter")

# =========================
# ABRIR VIA CMD
# =========================
def abrir(comando):
    subprocess.run(f'start "" {comando}', shell=True)

# =========================
# EXECUÇÃO DE COMANDOS
# =========================
def executar(comando):

    # VISÃO
    if "o que esta na tela" in comando:
        texto = ver_tela()
        return f"Estou vendo: {texto[:250]}"

    # DISCORD
    if "discord" in comando:
        abrir(r"%LOCALAPPDATA%\Discord\Update.exe --processStart Discord.exe")
        return "Abrindo Discord."

    # OPERA (PATH)
    if "navegador" in comando or "opera" in comando:
        abrir("opera")
        return "Abrindo Opera."

    # EXPLORADOR
    if "explorador" in comando or "arquivos" in comando:
        abrir("explorer")
        return "Abrindo arquivos."

    # SPOTIFY
    if "spotify" in comando:
        abrir("spotify:")
        return "Abrindo Spotify."

    # VALORANT (MENU INICIAR)
    if "valorant" in comando:
        abrir_menu_iniciar("valorant")
        return "Abrindo Valorant pelo Menu Iniciar."

    return None

# =========================
# RESPOSTA ALEATÓRIA
# =========================
def responder():
    return random.choice([
        "Entendi.",
        "Continuo observando.",
        "Certo.",
        "Estou aqui."
    ])

# =========================
# LOOP PRINCIPAL
# =========================
def loop_lilith():
    falar("Lilith iniciada.")

    while True:
        comando = ouvir()

        if not comando:
            continue

        if "lilith" in comando or "lili" in comando:

            comando = comando.replace("lilith", "").replace("lili", "").strip()

            if not comando:
                falar("Sim?")
                continue

            resposta = executar(comando)

            if resposta:
                falar(resposta)
            else:
                falar(responder())

# =========================
# START
# =========================
if __name__ == "__main__":
    loop_lilith()
