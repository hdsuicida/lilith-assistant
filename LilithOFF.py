import os
import time
import random
import json
import tempfile
import unicodedata
import re
import subprocess

import sounddevice as sd
import speech_recognition as sr
from scipy.io.wavfile import write

import pyttsx3
import pyautogui
import pytesseract
from PIL import Image

# =========================
# OCR CONFIG
# =========================
# Configura o caminho do executável do Tesseract no Windows (trazido do backup do usuário)
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\hd-s2\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

# =========================
# VOZ
# =========================
engine = pyttsx3.init()
engine.setProperty('rate', 175)

voices = engine.getProperty('voices')
if voices:
    engine.setProperty('voice', voices[0].id)

def falar(texto):
    print("Lilith:", texto)
    engine.say(texto)
    engine.runAndWait()
    time.sleep(0.2)

# =========================
# MEMÓRIA
# =========================
MEMORIA_ARQ = "memoria.json"

def carregar_memoria():
    try:
        with open(MEMORIA_ARQ, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def salvar_memoria():
    try:
        with open(MEMORIA_ARQ, "w", encoding="utf-8") as f:
            json.dump(memoria, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Erro ao salvar memória: {e}")

memoria = carregar_memoria()

def lembrar(chave, valor):
    memoria[chave] = valor
    salvar_memoria()

def recuperar(chave):
    return memoria.get(chave)

def salvar_ultimo(cmd):
    lembrar("ultimo_comando", cmd)

def ja_fez(cmd):
    return memoria.get("ultimo_comando") == cmd

# =========================
# NORMALIZAÇÃO
# =========================
def normalizar(texto):
    if not texto:
        return ""
    texto = texto.lower()
    # Remove acentos e caracteres especiais para facilitar o reconhecimento de comandos
    texto = unicodedata.normalize('NFKD', texto)
    texto = ''.join([c for c in texto if not unicodedata.combining(c)])
    texto = re.sub(r'\s+', ' ', texto).strip()
    return texto

# =========================
# OUVIR
# =========================
def ouvir():
    fs = 44100
    segundos = 4

    print("🎤 Ouvindo...")

    try:
        audio = sd.rec(int(segundos * fs), samplerate=fs, channels=1, dtype='int16')
        sd.wait()

        # Cria um arquivo WAV temporário de forma segura
        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        temp_name = temp.name
        temp.close()  # Fecha o descritor para que a biblioteca scipy possa escrever nele sem bloqueios

        write(temp_name, fs, audio)

        r = sr.Recognizer()
        with sr.AudioFile(temp_name) as source:
            audio_data = r.record(source)

        texto = r.recognize_google(audio_data, language="pt-BR")
        print("Você:", texto)
        return normalizar(texto)  # Retorna o texto do comando normalizado
    except Exception as e:
        return ""
    finally:
        # Garante a limpeza do arquivo WAV para evitar acumular gigabytes de lixo na pasta temp
        if 'temp_name' in locals() and os.path.exists(temp_name):
            try:
                os.remove(temp_name)
            except:
                pass

# =========================
# AÇÕES
# =========================
def abrir(comando):
    # Usando subprocess.Popen para maior compatibilidade e não travar o script principal
    subprocess.Popen(f'start "" {comando}', shell=True)

def abrir_menu_iniciar(nome):
    # Método inteligente do backup para acionar atalhos difíceis via pyautogui
    pyautogui.press("win")
    time.sleep(0.8)
    pyautogui.write(nome, interval=0.05)
    time.sleep(0.8)
    pyautogui.press("enter")

def ver_tela():
    try:
        img = pyautogui.screenshot()
        texto = pytesseract.image_to_string(img, config="--psm 6")
        return texto.strip() if texto.strip() else "Não há texto legível na tela."
    except Exception as e:
        return f"Não consegui ver a tela. Erro: {e}"

# =========================
# EXECUÇÃO
# =========================
def executar(cmd):

    # Memória navegador
    if "definir navegador opera" in cmd:
        lembrar("navegador", "opera")
        return "Opera definido como padrão."

    if "abrir navegador" in cmd:
        nav = recuperar("navegador")

        if nav == "opera":
            abrir("opera")
            return "Abrindo Opera padrão."
        
        # Se não configurado, abre o navegador padrão do sistema abrindo uma URL de fallback
        abrir("https://www.google.com")
        return "Nenhum navegador específico definido na memória. Abrindo navegador padrão do sistema."

    # Discord
    if "discord" in cmd:
        abrir(r'"%LOCALAPPDATA%\Discord\Update.exe" --processStart Discord.exe')
        return "Discord aberto."

    # Explorador de arquivos
    if "explorador" in cmd or "arquivos" in cmd:
        abrir("explorer")
        return "Abrindo arquivos."

    # Spotify
    if "spotify" in cmd:
        abrir("spotify:")
        return "Spotify aberto."

    # Valorant
    if any(x in cmd for x in ["valorant", "valorante", "valoran", "valorent", "vava", "valora"]):
        caminho_riot = r"C:\Riot Games\Riot Client\RiotClientServices.exe"
        if os.path.exists(caminho_riot):
            try:
                subprocess.Popen([caminho_riot, "--launch-product=valorant", "--launch-patchline=live"])
                return "Abrindo o Valorant diretamente pelo cliente da Riot."
            except Exception as e:
                print(f"Erro ao iniciar Valorant diretamente: {e}")
        
        # Fallback pelo Menu Iniciar caso o executável não esteja no local padrão
        abrir_menu_iniciar("valorant")
        return "Tentando abrir o Valorant pelo menu Iniciar."

    # Visão (OCR)
    if "o que esta na tela" in cmd or "o que voce ve" in cmd:
        texto = ver_tela()
        return f"Estou vendo: {texto[:250]}"

    return None

# =========================
# LOOP
# =========================
def loop():
    falar("Lilith iniciada.")

    while True:
        cmd = ouvir()

        if not cmd:
            continue

        # Verifica se fomos chamados
        if "lilith" in cmd or "lili" in cmd:
            # Limpa e extrai o comando real (removendo wake words)
            cmd_limpo = cmd.replace("lilith", "").replace("lili", "").strip()

            if not cmd_limpo:
                falar("Sim?")
                continue

            # Agora sim a lógica de comando repetido funciona!
            # ja_fez compara cmd_limpo com o ultimo cmd_limpo armazenado
            if ja_fez(cmd_limpo):
                falar("Já executei isso recentemente.")
                continue

            # Salva o comando processado limpo
            salvar_ultimo(cmd_limpo)

            res = executar(cmd_limpo)

            if res:
                falar(res)
            else:
                falar(random.choice([
                    "Não entendi.",
                    "Pode repetir?",
                    "Ainda não sei fazer isso."
                ]))

# =========================
# START
# =========================
if __name__ == "__main__":
    loop()
