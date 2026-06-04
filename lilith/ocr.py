# =============================================================
# lilith/ocr.py — Visão computacional: leitura de texto na tela
# =============================================================
import pyautogui
import pytesseract

from lilith.config import TESSERACT_PATH

# Define o caminho do executável do Tesseract a partir das configurações
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

# Limite de caracteres retornados para síntese de voz (evita textos enormes)
_MAX_CHARS = 250


def ver_tela() -> str:
    """Captura a tela atual e extrai o texto visível via OCR (Tesseract).

    Returns:
        Texto extraído da tela (até _MAX_CHARS caracteres),
        ou uma mensagem de erro em caso de falha.
    """
    try:
        img = pyautogui.screenshot()
        texto = pytesseract.image_to_string(img, config="--psm 6")
        texto = texto.strip()
        return texto[:_MAX_CHARS] if texto else "Não há texto legível visível na tela."
    except Exception as e:
        return f"Não consegui ler a tela. Erro: {e}"
