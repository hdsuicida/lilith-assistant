# =============================================================
# lilith/config.py — Configurações globais e carregamento do .env
# =============================================================
import os
from pathlib import Path

# Carrega variáveis do arquivo .env na raiz do projeto (se existir)
# Isso permite que a chave da API fique fora do código-fonte
try:
    from dotenv import load_dotenv
    _env_path = Path(__file__).parent.parent / ".env"
    load_dotenv(dotenv_path=_env_path)
except ImportError:
    # python-dotenv não instalado — variáveis de ambiente do sistema serão usadas
    pass

# =============================================================
# Chave da API OpenAI
# =============================================================
# Prioridade: variável de ambiente > .env > placeholder
OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

# =============================================================
# Caminhos do sistema
# =============================================================
# Caminho do executável do Tesseract OCR.
# Pode ser sobrescrito via variável de ambiente TESSERACT_PATH no .env.
TESSERACT_PATH: str = os.getenv(
    "TESSERACT_PATH",
    r"C:\Users\hd-s2\AppData\Local\Programs\Tesseract-OCR\tesseract.exe",
)

# =============================================================
# Configurações de áudio
# =============================================================
AUDIO_SAMPLE_RATE: int = 44100   # Hz
AUDIO_DURATION_SEC: int = 4      # segundos de escuta por ciclo
AUDIO_LANGUAGE: str = "pt-BR"    # idioma para reconhecimento de fala

# =============================================================
# Arquivo de memória persistente
# =============================================================
MEMORY_FILE: str = "memoria.json"
