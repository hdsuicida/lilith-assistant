import os
import time
import tempfile
import subprocess
import unicodedata
import re
import random

import sounddevice as sd
import speech_recognition as sr
from scipy.io.wavfile import write

import pyttsx3
from openai import OpenAI

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# =========================
# CLIENTE OPENAI
# =========================
# Recomendação de Segurança: É melhor utilizar variáveis de ambiente para a sua API Key.
API_KEY = os.getenv("OPENAI_API_KEY", "SUA_CHAVE_API_AQUI")

client = OpenAI(api_key=API_KEY)

# =========================
# VOZ
# =========================
engine = pyttsx3.init()
engine.setProperty('rate', 180)

voices = engine.getProperty('voices')
voz_pt_encontrada = False
if voices:
    for voz in voices:
        lang_str = str(voz.languages).lower() if hasattr(voz, "languages") else ""
        if "pt-br" in lang_str or "pt" in lang_str or "portuguese" in voz.name.lower() or "brazil" in voz.name.lower():
            engine.setProperty('voice', voz.id)
            voz_pt_encontrada = True
            break
    if not voz_pt_encontrada:
        engine.setProperty('voice', voices[0].id)

def falar(texto):
    print("Lilith:", texto)
    engine.say(texto)
    engine.runAndWait()
    time.sleep(0.2)

# =========================
# NORMALIZAÇÃO DE TEXTO
# =========================
def normalizar(texto):
    if not texto:
        return ""
    texto = texto.lower()
    # Remove acentos e caracteres especiais para correspondência robusta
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

    print("🎤 Lilith está ouvindo...")

    try:
        audio = sd.rec(int(segundos * fs), samplerate=fs, channels=1, dtype='int16')
        sd.wait()

        # Criação segura e sem travamentos do arquivo temporário
        temp_wav = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        temp_name = temp_wav.name
        temp_wav.close()  # Fecha o descritor para gravação da biblioteca scipy

        write(temp_name, fs, audio)

        r = sr.Recognizer()
        with sr.AudioFile(temp_name) as source:
            audio_data = r.record(source)

        texto = r.recognize_google(audio_data, language="pt-BR")
        print("Você:", texto)
        return normalizar(texto)  # Retorna o áudio convertido e normalizado
    except Exception as e:
        print(f"\n[Erro de Áudio] Falha na gravação ou transcrição: {e}")
        time.sleep(2.0)
        return ""
    finally:
        # Garante a limpeza do arquivo temporário (.wav) para não encher o disco
        if 'temp_name' in locals() and os.path.exists(temp_name):
            try:
                os.remove(temp_name)
            except:
                pass

# =========================
# EXECUTAR COMANDO
# =========================
def executar(comando):
    if "abrir" in comando or "abre" in comando:
        app = comando.replace("abrir", "").replace("abre", "").strip()

        try:
            # Abre utilizando o comando start do Windows para maior compatibilidade
            subprocess.Popen(f'start "" {app}', shell=True)
            return f"Já estou abrindo {app} para você."
        except Exception:
            return f"Tentei abrir {app}, mas não encontrei."

    return None

# =========================
# RESPOSTA COM PERSONALIDADE
# =========================
def responder(comando):
    try:
        resposta = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Você é Lilith, uma assistente elegante, inteligente e levemente irônica. "
                        "Fala com naturalidade, um toque poético e sagaz, sem exageros. "
                        "Seja útil, direta e responda sempre em português brasileiro."
                    )
                },
                {"role": "user", "content": comando}
            ],
            timeout=10.0  # Impede que a Lilith trave infinitamente caso a API da OpenAI demore a responder
        )
        return resposta.choices[0].message.content
    except Exception as e:
        print(f"Erro na API da OpenAI: {e}")
        return random.choice([
            "Minhas conexões neurais parecem estar instáveis no momento. Verifique sua internet ou minha chave API.",
            "Estou um pouco distraída agora. Pode tentar novamente em alguns instantes?",
            "Não consegui me conectar à minha mente principal na nuvem. Vamos tentar de novo?"
        ])

# =========================
# LOOP PRINCIPAL
# =========================
def loop():
    falar("Lilith iniciada e conectada.")

    while True:
        comando = ouvir()

        if not comando:
            continue

        # Verifica se o comando é direcionado à Lilith
        if "lilith" in comando or "lili" in comando:
            comando_limpo = comando.replace("lilith", "").replace("lili", "").strip()

            if not comando_limpo:
                falar("Sim? Estou ouvindo.")
                continue

            acao = executar(comando_limpo)

            if acao:
                falar(acao)
            else:
                resposta = responder(comando_limpo)
                falar(resposta)

# =========================
# START
# =========================
if __name__ == "__main__":
    loop()
