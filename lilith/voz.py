# =============================================================
# lilith/voz.py — Síntese de voz (TTS) e reconhecimento de fala (STT)
# =============================================================

from elevenlabs.client import ElevenLabs
from playsound3 import playsound


from lilith.config import (
    AUDIO_SAMPLE_RATE,
    AUDIO_DURATION_SEC,
    AUDIO_LANGUAGE,
    ELEVENLABS_API_KEY,
    ELEVENLABS_VOICE_ID,
    VOICE_PROVIDER,
)

import os
import re
import sys
import time
import tempfile
import unicodedata


# ---------------------------------------------------------------
# Carregamento das DLLs NVIDIA antes do faster_whisper
# ---------------------------------------------------------------

if sys.platform == "win32":

    _project_root = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    _nvidia_base = os.path.join(
        _project_root,
        ".venv",
        "Lib",
        "site-packages",
        "nvidia"
    )

    if os.path.isdir(_nvidia_base):

        _extra_paths = []

        for _pkg in os.listdir(_nvidia_base):

            _bin = os.path.join(
                _nvidia_base,
                _pkg,
                "bin"
            )

            if os.path.isdir(_bin):

                _extra_paths.append(_bin)

                if hasattr(os, "add_dll_directory"):
                    os.add_dll_directory(_bin)

        if _extra_paths:

            os.environ["PATH"] = (
                os.pathsep.join(_extra_paths)
                + os.pathsep
                + os.environ.get("PATH", "")
            )


import pyttsx3
import sounddevice as sd

from faster_whisper import WhisperModel
from scipy.io.wavfile import write



# =============================================================
# Motor local de voz
# =============================================================

_engine = pyttsx3.init()

_engine.setProperty(
    "rate",
    175
)


_voices = _engine.getProperty("voices")

_voz_pt_encontrada = False


if _voices:

    for voz in _voices:

        lang_str = str(
            getattr(voz, "languages", "")
        ).lower()

        nome = voz.name.lower()

        if (
            "pt-br" in lang_str
            or "pt" in lang_str
            or "portuguese" in nome
            or "brazil" in nome
        ):

            _engine.setProperty(
                "voice",
                voz.id
            )

            _voz_pt_encontrada = True
            break


    if not _voz_pt_encontrada:

        _engine.setProperty(
            "voice",
            _voices[0].id
        )



# =============================================================
# ElevenLabs
# =============================================================

_client = None


if ELEVENLABS_API_KEY:

    _client = ElevenLabs(
        api_key=ELEVENLABS_API_KEY
    )
    
# =============================================================
# Whisper STT
# =============================================================

print("[LILITH] Inicializando Whisper...")


try:

    _whisper_model = WhisperModel(
        "medium",
        device="cuda",
        compute_type="float16"
    )

    print(
        "[LILITH] Whisper rodando na GPU CUDA."
    )


except Exception as e:

    print(
        f"[LILITH] GPU indisponível: {e}"
    )

    try:

        _whisper_model = WhisperModel(
            "medium",
            device="cpu",
            compute_type="int8"
        )

        print(
            "[LILITH] Whisper rodando na CPU."
        )


    except Exception as e2:

        print(
            f"[LILITH] ERRO Whisper: {e2}"
        )

        _whisper_model = None



# =============================================================
# ElevenLabs TTS
# =============================================================

def falar_elevenlabs(texto: str) -> None:
    """Sintetiza voz usando ElevenLabs."""

    if _client is None:
        raise RuntimeError(
            "Cliente ElevenLabs não inicializado."
        )

    audio = _client.text_to_speech.convert(
        voice_id=ELEVENLABS_VOICE_ID,
        model_id="eleven_multilingual_v2",
        text=texto,
        output_format="mp3_44100_128",
    )


    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp3"
    ) as arquivo:

        caminho = arquivo.name

        for chunk in audio:
            arquivo.write(chunk)


    try:

        playsound(caminho)


    finally:
        time.sleep(0.3)
        try:
            os.remove(caminho)

        except OSError:
            pass


# =============================================================
# Função principal de voz
# =============================================================

def falar(
    texto: str,
    prefixo: str = "Lilith"
) -> None:


    print(
        f"{prefixo}: {texto}"
    )


    try:


        if (
            VOICE_PROVIDER.lower() == "elevenlabs"
            and _client is not None
            and ELEVENLABS_VOICE_ID
        ):

            print(
                "[TTS] Usando ElevenLabs..."
            )

            falar_elevenlabs(texto)


        else:

            print(
                "[TTS] Usando pyttsx3..."
            )

            _engine.say(texto)

            _engine.runAndWait()



    except Exception as e:


        print(
            f"[TTS] Erro: {e}"
        )

        print(
            "[TTS] Usando voz local..."
        )


        _engine.say(texto)

        _engine.runAndWait()


    time.sleep(0.2)



# =============================================================
# Normalização de texto
# =============================================================

def normalizar(texto: str) -> str:


    if not texto:

        return ""


    texto = texto.lower()


    texto = unicodedata.normalize(
        "NFKD",
        texto
    )


    texto = "".join(

        c for c in texto

        if not unicodedata.combining(c)

    )


    texto = re.sub(
        r"\s+",
        " ",
        texto
    ).strip()


    return texto



# =============================================================
# Beep confirmação
# =============================================================

def beep_confirmacao() -> None:


    try:

        import winsound

        winsound.Beep(
            2000,
            150
        )


    except Exception as e:

        print(
            f"[Áudio] Erro beep: {e}"
        )



# =============================================================
# Captura e transcrição
# =============================================================

def ouvir(
    prefixo: str = "🎤 Ouvindo...",
    duracao_seg: float | None = None,
    language: str | None = "pt",
    initial_prompt: str | None = None
) -> str:


    print(prefixo)


    temp_name = None


    try:


        duracao = (
            duracao_seg
            if duracao_seg is not None
            else AUDIO_DURATION_SEC
        )


        audio = sd.rec(

            int(
                duracao * AUDIO_SAMPLE_RATE
            ),

            samplerate=AUDIO_SAMPLE_RATE,

            channels=1,

            dtype="int16",
        )


        sd.wait()



        temp = tempfile.NamedTemporaryFile(

            delete=False,

            suffix=".wav"

        )


        temp_name = temp.name

        temp.close()



        write(

            temp_name,

            AUDIO_SAMPLE_RATE,

            audio

        )



        if _whisper_model is None:

            return ""



        segments, _ = _whisper_model.transcribe(

            temp_name,

            language=language,

            initial_prompt=initial_prompt

        )


        texto = " ".join(

            segment.text

            for segment in segments

        ).strip()



        if texto:

            print(
                "Você:",
                texto
            )



        return normalizar(texto)



    except Exception as e:


        print(
            f"[Whisper] Erro: {e}"
        )

        return ""



    finally:


        if temp_name and os.path.exists(temp_name):

            try:

                os.remove(temp_name)


            except OSError:

                pass