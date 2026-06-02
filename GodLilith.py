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
from openai import OpenAI

# =========================
# OCR CONFIG
# =========================
# Caminho padrão do Tesseract OCR no Windows
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\hd-s2\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

# =========================
# CLIENTE OPENAI
# =========================
# Prioriza a variável de ambiente (Recomendado!). 
# Caso queira usar hardcoded, substitua o texto abaixo pela sua chave API "sk-...".
API_KEY = os.getenv("OPENAI_API_KEY", "SUA_CHAVE_API_AQUI")

client = None
if API_KEY and not API_KEY.startswith("SUA_CHAVE"):
    try:
        client = OpenAI(api_key=API_KEY)
    except:
        client = None

# =========================
# VOZ
# =========================
engine = pyttsx3.init()
engine.setProperty('rate', 175)

voices = engine.getProperty('voices')
if voices:
    engine.setProperty('voice', voices[0].id)

def falar(texto):
    print("God Lilith:", texto)
    engine.say(texto)
    engine.runAndWait()
    time.sleep(0.2)

# =========================
# MEMÓRIA E CONFIGURAÇÕES
# =========================
MEMORIA_ARQ = "memoria.json"

def carregar_memoria():
    try:
        with open(MEMORIA_ARQ, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Define o modo online como True por padrão na memória se não existir
            if "modo_online" not in data:
                data["modo_online"] = True
            return data
    except:
        return {"modo_online": True}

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
# NORMALIZAÇÃO DE TEXTO
# =========================
def normalizar(texto):
    if not texto:
        return ""
    texto = texto.lower()
    # Remove acentuações e caracteres diacríticos para correspondência exata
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

    print("🎤 God Lilith está ouvindo...")

    try:
        audio = sd.rec(int(segundos * fs), samplerate=fs, channels=1, dtype='int16')
        sd.wait()

        # Criação segura do arquivo WAV temporário
        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        temp_name = temp.name
        temp.close()

        write(temp_name, fs, audio)

        r = sr.Recognizer()
        with sr.AudioFile(temp_name) as source:
            audio_data = r.record(source)

        texto = r.recognize_google(audio_data, language="pt-BR")
        print("Você:", texto)
        return normalizar(texto)
    except Exception:
        return ""
    finally:
        # Garante a limpeza do arquivo temporário do sistema de arquivos
        if 'temp_name' in locals() and os.path.exists(temp_name):
            try:
                os.remove(temp_name)
            except:
                pass

# =========================
# AÇÕES LOCAIS
# =========================
def abrir(comando):
    subprocess.Popen(f'start "" {comando}', shell=True)

def abrir_menu_iniciar(nome):
    pyautogui.press("win")
    time.sleep(0.8)
    pyautogui.write(nome, interval=0.05)
    time.sleep(0.8)
    pyautogui.press("enter")

def ver_tela():
    try:
        img = pyautogui.screenshot()
        texto = pytesseract.image_to_string(img, config="--psm 6")
        return texto.strip() if texto.strip() else "Não há texto legível visível na tela."
    except Exception as e:
        return f"Não consegui ler a tela. Erro: {e}"

# =========================
# PROCESSADOR DE COMANDOS LOCAIS
# =========================
def executar_local(cmd):

    # Alternar Modo Online
    if "ativar modo online" in cmd or "ligar modo online" in cmd:
        lembrar("modo_online", True)
        return "Modo online ativado. Agora posso me conectar à nuvem para conversar!"

    if "desativar modo online" in cmd or "desligar modo online" in cmd:
        lembrar("modo_online", False)
        return "Modo online desativado. Executando apenas rotinas locais offline."

    # Definição e abertura de navegador
    if "definir navegador opera" in cmd:
        lembrar("navegador", "opera")
        return "Opera definido como seu navegador padrão."

    if "abrir navegador" in cmd:
        nav = recuperar("navegador")
        if nav == "opera":
            abrir("opera")
            return "Abrindo navegador Opera padrão."
        abrir("https://www.google.com")
        return "Nenhum navegador registrado. Abrindo navegador padrão do Windows."

    # Abertura de programas
    if "discord" in cmd:
        abrir(r'"%LOCALAPPDATA%\Discord\Update.exe" --processStart Discord.exe')
        return "Abrindo Discord."

    if "explorador" in cmd or "arquivos" in cmd:
        abrir("explorer")
        return "Abrindo explorador de arquivos."

    if "spotify" in cmd:
        abrir("spotify:")
        return "Abrindo Spotify."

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
        return "Abrindo Valorant pelo Menu Iniciar."

    # OCR / Visão
    if "o que esta na tela" in cmd or "o que voce ve" in cmd:
        texto = ver_tela()
        return f"Estou vendo o seguinte texto na tela: {texto[:250]}"

    return None

# =========================
# CHAT ONLINE (OpenAI Fallback)
# =========================
def responder_online(comando):
    if not client:
        return None

    try:
        resposta = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Você é a God Lilith, uma assistente virtual híbrida de nível superior. "
                        "Você possui o poder de executar comandos locais no computador do usuário e também de conversar. "
                        "Sua personalidade é elegante, inteligente, madura e levemente irônica. "
                        "Seja útil, direta, refinada e fale sempre em português brasileiro."
                    )
                },
                {"role": "user", "content": comando}
            ],
            timeout=8.0
        )
        return resposta.choices[0].message.content
    except Exception as e:
        print(f"Erro na conexão OpenAI: {e}")
        return None

# =========================
# LOOP PRINCIPAL HÍBRIDO
# =========================
def loop():
    falar("God Lilith iniciada. Modo híbrido ativo.")

    while True:
        cmd = ouvir()

        if not cmd:
            continue

        # Aceita múltiplos nomes de chamada
        if any(name in cmd for name in ["lilith", "lili", "godlilith", "god lili"]):
            
            # Limpa o comando removendo as wake words
            cmd_limpo = cmd
            for name in ["godlilith", "god lili", "lilith", "lili"]:
                cmd_limpo = cmd_limpo.replace(name, "")
            cmd_limpo = cmd_limpo.strip()

            if not cmd_limpo:
                falar("Sim? Sou todo ouvidos.")
                continue

            # Evita disparos acidentais seguidos
            if ja_fez(cmd_limpo):
                falar("Já executei esse comando recentemente.")
                continue

            salvar_ultimo(cmd_limpo)

            # 1. Tenta rodar localmente primeiro
            resposta_local = executar_local(cmd_limpo)

            if resposta_local:
                falar(resposta_local)
                continue

            # 2. Se não for comando local, tenta conversar usando IA Online se o modo estiver ativo
            modo_online = recuperar("modo_online")

            if modo_online and client:
                resposta_ia = responder_online(cmd_limpo)
                if resposta_ia:
                    falar(resposta_ia)
                    continue

            # 3. Fallback offline se modo online estiver desligado, sem chave API ou sem internet
            falar(random.choice([
                "Desculpe, não consegui entender o comando local ou me conectar à nuvem.",
                "Não encontrei nenhuma ação local para isso e meu modo online está indisponível.",
                "Comando não reconhecido offline. Ligue meu modo online para conversarmos sobre qualquer assunto!"
            ]))

# =========================
# START
# =========================
if __name__ == "__main__":
    loop()
