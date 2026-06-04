# =============================================================
# LilithOFF.py — Assistente Virtual Local (Offline / Produtividade)
# =============================================================
# Esta versão opera 100% offline, focada em automação de rotinas
# no Windows com memória persistente e visão computacional (OCR).
# =============================================================
import os
import random
import subprocess

from lilith.voz import falar, ouvir
from lilith.memoria import lembrar, recuperar, salvar_ultimo, ja_fez
from lilith.acoes import abrir, abrir_menu_iniciar
from lilith.ocr import ver_tela

# =========================
# EXECUÇÃO DE COMANDOS
# =========================
def executar(cmd: str) -> str | None:
    """Mapeia comandos de voz para ações locais no Windows.

    Retorna uma string de resposta para ser falada, ou None se o
    comando não foi reconhecido.
    """

    # --- Preferências de navegador ---
    if "definir navegador opera" in cmd:
        lembrar("navegador", "opera")
        return "Opera definido como padrão."

    if "abrir navegador" in cmd:
        nav = recuperar("navegador")
        if nav == "opera":
            abrir("opera")
            return "Abrindo Opera padrão."
        abrir("https://www.google.com")
        return "Nenhum navegador específico definido na memória. Abrindo navegador padrão do sistema."

    # --- Aplicativos ---
    if "discord" in cmd:
        abrir(r'"%LOCALAPPDATA%\Discord\Update.exe" --processStart Discord.exe')
        return "Discord aberto."

    if "explorador" in cmd or "arquivos" in cmd:
        abrir("explorer")
        return "Abrindo arquivos."

    if "spotify" in cmd:
        abrir("spotify:")
        return "Spotify aberto."

    if any(x in cmd for x in ["valorant", "valorante", "valoran", "valorent", "vava", "valora"]):
        caminho_riot = r"C:\Riot Games\Riot Client\RiotClientServices.exe"
        if os.path.exists(caminho_riot):
            try:
                subprocess.Popen([caminho_riot, "--launch-product=valorant", "--launch-patchline=live"])
                return "Abrindo o Valorant diretamente pelo cliente da Riot."
            except Exception as e:
                print(f"Erro ao iniciar Valorant diretamente: {e}")
        abrir_menu_iniciar("valorant")
        return "Tentando abrir o Valorant pelo menu Iniciar."

    # --- Visão (OCR) ---
    if "o que esta na tela" in cmd or "o que voce ve" in cmd:
        texto = ver_tela()
        return f"Estou vendo: {texto}"

    return None


# =========================
# LOOP PRINCIPAL
# =========================
def loop() -> None:
    falar("Lilith iniciada.")

    while True:
        cmd = ouvir()

        if not cmd:
            continue

        if "lilith" in cmd or "lili" in cmd:
            # Remove wake words e extrai o comando real
            cmd_limpo = cmd.replace("lilith", "").replace("lili", "").strip()

            if not cmd_limpo:
                falar("Sim?")
                continue

            if ja_fez(cmd_limpo):
                falar("Já executei isso recentemente.")
                continue

            salvar_ultimo(cmd_limpo)

            res = executar(cmd_limpo)

            if res:
                falar(res)
            else:
                falar(random.choice([
                    "Não entendi.",
                    "Pode repetir?",
                    "Ainda não sei fazer isso.",
                ]))


# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    loop()
