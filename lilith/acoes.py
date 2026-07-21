# =============================================================
# lilith/acoes.py — Ações de automação local no Windows
# =============================================================
import subprocess
import time

import pyautogui


# Mapa de aliases de aplicativos conhecidos.
# Permite que o LLM use nomes naturais ("discord", "spotify") sem precisar
# saber o protocolo URI ou o caminho real do executável.
_APP_ALIASES: dict[str, str] = {
    "discord":          "discord://",
    "spotify":          "spotify:",
    "steam":            "steam://open/main",
    "valorant":         "valorant://",
    "epic":             "com.epicgames.launcher://",
    "epic games":       "com.epicgames.launcher://",
    "chrome":           "chrome",
    "google chrome":    "chrome",
    "firefox":          "firefox",
    "opera":            "opera",
    "edge":             "msedge",
    "notepad":          "notepad",
    "bloco de notas":   "notepad",
    "calculadora":      "calc",
    "explorer":         "explorer",
    "arquivos":         "explorer",
    "tarefa":           "taskmgr",
    "gerenciador de tarefas": "taskmgr",
    "word":             "winword",
    "excel":            "excel",
    "powerpoint":       "powerpnt",
    "vscode":           "code",
    "vs code":          "code",
    "obs":              "obs64",
}


# Apps que NÃO têm protocolo URI registrado e precisam do Menu Iniciar.
# Geralmente jogos instalados via launchers (Riot, Epic, etc.)
_MENU_INICIAR_APPS: set[str] = {
    "valorant", "league of legends", "lol",
    "fortnite", "apex", "apex legends",
    "overwatch", "overwatch 2",
    "cs2", "cs go", "counter strike",
    "rainbow six", "r6",
    "warzone", "call of duty",
    "minecraft",
}


def abrir(comando: str) -> None:
    """Abre um programa ou URL usando o comando 'start' do Windows.

    Primeiro verifica se é um app que exige o Menu Iniciar (jogos sem URI).
    Depois resolve pelo mapa de aliases (ex: "discord" → "discord://").
    Caso contrário, usa o comando diretamente via shell.
    """
    chave = comando.lower().strip()

    # Jogos sem URI registrada → usa Menu Iniciar
    if chave in _MENU_INICIAR_APPS:
        abrir_menu_iniciar(chave)
        return

    cmd_resolvido = _APP_ALIASES.get(chave, comando)
    subprocess.Popen(f'start "" {cmd_resolvido}', shell=True)


def abrir_menu_iniciar(nome: str) -> None:
    """Aciona o Menu Iniciar do Windows e pesquisa por um programa.

    Útil para abrir apps que não possuem um executável direto acessível
    ou cuja localização pode variar entre instalações.
    """
    pyautogui.press("win")
    time.sleep(0.8)
    pyautogui.write(nome, interval=0.05)
    time.sleep(0.8)
    pyautogui.press("enter")
