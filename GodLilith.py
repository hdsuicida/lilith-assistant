# =============================================================
# GodLilith.py — Assistente Virtual Híbrida (Local + IA Online)
# =============================================================
# Modo Local-First, Cloud-Hybrid:
#   1. Tenta executar comandos locais (offline, instantâneo)
#   2. Se não for comando local, consulta OpenAI (modo online)
#   3. Fallback offline elegante se sem chave/internet
# A chave da API é carregada do arquivo .env via lilith/config.py
# =============================================================
import os
import random
import subprocess

from lilith.config import OPENAI_API_KEY
from lilith.voz import falar, ouvir
from lilith.memoria import lembrar, recuperar, salvar_ultimo, ja_fez
from lilith.acoes import abrir, abrir_menu_iniciar
from lilith.ocr import ver_tela

# =========================
# CLIENTE OPENAI
# =========================
_client = None
if OPENAI_API_KEY and not OPENAI_API_KEY.startswith("sua-chave"):
    try:
        from openai import OpenAI
        _client = OpenAI(api_key=OPENAI_API_KEY)
    except Exception as e:
        print(f"[God Lilith] Aviso: não foi possível inicializar o cliente OpenAI — {e}")

# =========================
# COMANDOS LOCAIS
# =========================
def executar_local(cmd: str) -> str | None:
    """Mapeia comandos de voz para ações locais no Windows.

    Retorna uma string de resposta para ser falada, ou None se o
    comando não foi reconhecido localmente.
    """

    # --- Controle do modo online ---
    if "ativar modo online" in cmd or "ligar modo online" in cmd:
        lembrar("modo_online", True)
        return "Modo online ativado. Agora posso me conectar à nuvem para conversar!"

    if "desativar modo online" in cmd or "desligar modo online" in cmd:
        lembrar("modo_online", False)
        return "Modo online desativado. Executando apenas rotinas locais offline."

    # --- Preferências de navegador ---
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

    # --- Aplicativos ---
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
        abrir_menu_iniciar("valorant")
        return "Abrindo Valorant pelo Menu Iniciar."

    # --- Visão (OCR) ---
    if "o que esta na tela" in cmd or "o que voce ve" in cmd:
        texto = ver_tela()
        return f"Estou vendo o seguinte texto na tela: {texto}"

    return None


# =========================
# CHAT ONLINE (OpenAI)
# =========================
def responder_online(comando: str) -> str | None:
    """Envia o comando para a OpenAI e retorna a resposta da God Lilith.

    Retorna None se o cliente não estiver disponível ou ocorrer erro.
    """
    if not _client:
        return None

    try:
        resposta = _client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Você é a God Lilith, uma assistente virtual híbrida de nível superior. "
                        "Você possui o poder de executar comandos locais no computador do usuário e também de conversar. "
                        "Sua personalidade é elegante, inteligente, madura e levemente irônica. "
                        "Seja útil, direta, refinada e fale sempre em português brasileiro."
                    ),
                },
                {"role": "user", "content": comando},
            ],
            timeout=8.0,
        )
        return resposta.choices[0].message.content
    except Exception as e:
        print(f"[God Lilith] Erro na conexão OpenAI: {e}")
        return None


# =========================
# LOOP PRINCIPAL HÍBRIDO
# =========================
_WAKE_WORDS = ["godlilith", "god lili", "lilith", "lili"]

def loop() -> None:
    falar("God Lilith iniciada. Modo híbrido ativo.", prefixo="God Lilith")

    while True:
        cmd = ouvir(prefixo="🎤 God Lilith está ouvindo...")

        if not cmd:
            continue

        if any(name in cmd for name in _WAKE_WORDS):
            # Remove todas as wake words do comando
            cmd_limpo = cmd
            for name in _WAKE_WORDS:
                cmd_limpo = cmd_limpo.replace(name, "")
            cmd_limpo = cmd_limpo.strip()

            if not cmd_limpo:
                falar("Sim? Sou todo ouvidos.", prefixo="God Lilith")
                continue

            if ja_fez(cmd_limpo):
                falar("Já executei esse comando recentemente.", prefixo="God Lilith")
                continue

            salvar_ultimo(cmd_limpo)

            # 1. Tenta executar localmente (rápido, sem internet)
            resposta_local = executar_local(cmd_limpo)
            if resposta_local:
                falar(resposta_local, prefixo="God Lilith")
                continue

            # 2. Consulta IA online se modo estiver ativo
            modo_online = recuperar("modo_online")
            if modo_online and _client:
                resposta_ia = responder_online(cmd_limpo)
                if resposta_ia:
                    falar(resposta_ia, prefixo="God Lilith")
                    continue

            # 3. Fallback offline
            falar(
                random.choice([
                    "Desculpe, não consegui entender o comando local ou me conectar à nuvem.",
                    "Não encontrei nenhuma ação local para isso e meu modo online está indisponível.",
                    "Comando não reconhecido offline. Ligue meu modo online para conversarmos sobre qualquer assunto!",
                ]),
                prefixo="God Lilith",
            )


# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    loop()
