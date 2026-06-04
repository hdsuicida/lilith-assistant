# =============================================================
# lilith/voz.py — Síntese de voz (TTS) e reconhecimento de fala (STT)
# =============================================================
import os
import re
import time
import tempfile
import unicodedata

import pyttsx3
import sounddevice as sd
import speech_recognition as sr
from scipy.io.wavfile import write

from lilith.config import AUDIO_SAMPLE_RATE, AUDIO_DURATION_SEC, AUDIO_LANGUAGE

# =============================================================
# Inicialização do motor de síntese de voz
# =============================================================
_engine = pyttsx3.init()
_engine.setProperty("rate", 175)

_voices = _engine.getProperty("voices")
_voz_pt_encontrada = False
if _voices:
    for voz in _voices:
        lang_str = str(voz.languages).lower() if hasattr(voz, "languages") else ""
        if "pt-br" in lang_str or "pt" in lang_str or "portuguese" in voz.name.lower() or "brazil" in voz.name.lower():
            _engine.setProperty("voice", voz.id)
            _voz_pt_encontrada = True
            break
    if not _voz_pt_encontrada:
        _engine.setProperty("voice", _voices[0].id)


def falar(texto: str, prefixo: str = "Lilith") -> None:
    """Exibe o texto no terminal e o sintetiza em voz alta."""
    print(f"{prefixo}: {texto}")
    _engine.say(texto)
    _engine.runAndWait()
    time.sleep(0.2)


# =============================================================
# Normalização de texto (remove acentos para comparação de comandos)
# =============================================================
def normalizar(texto: str) -> str:
    """Converte para minúsculas, remove acentos e espaços extras."""
    if not texto:
        return ""
    texto = texto.lower()
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto


# =============================================================
# Captura e transcrição de voz
# =============================================================
def ouvir(prefixo: str = "🎤 Ouvindo...") -> str:
    """Grava áudio do microfone e retorna o texto transcrito normalizado.

    Cria um arquivo WAV temporário que é removido automaticamente após o
    processamento (bloco finally), evitando acúmulo de lixo em disco.

    Returns:
        Texto transcrito e normalizado, ou string vazia em caso de falha.
    """
    print(prefixo)
    temp_name: str | None = None

    try:
        audio = sd.rec(
            int(AUDIO_DURATION_SEC * AUDIO_SAMPLE_RATE),
            samplerate=AUDIO_SAMPLE_RATE,
            channels=1,
            dtype="int16",
        )
        sd.wait()

        # Arquivo WAV temporário — criado e fechado antes de escrever
        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        temp_name = temp.name
        temp.close()

        write(temp_name, AUDIO_SAMPLE_RATE, audio)

        recognizer = sr.Recognizer()
        with sr.AudioFile(temp_name) as source:
            audio_data = recognizer.record(source)

        texto = recognizer.recognize_google(audio_data, language=AUDIO_LANGUAGE)
        print("Você:", texto)
        return normalizar(texto)

    except Exception as e:
        print(f"\n[Erro de Áudio] Falha na gravação ou transcrição: {e}")
        time.sleep(2.0)
        return ""

    finally:
        # Garante limpeza do WAV temporário em qualquer cenário
        if temp_name and os.path.exists(temp_name):
            try:
                os.remove(temp_name)
            except OSError:
                pass
