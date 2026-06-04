# =============================================================
# lilith/acoes.py — Ações de automação local no Windows
# =============================================================
import subprocess
import time

import pyautogui


def abrir(comando: str) -> None:
    """Abre um programa ou URL usando o comando 'start' do Windows.

    Usa subprocess.Popen em modo shell para não bloquear o loop principal.
    Exemplo: abrir("spotify:"), abrir("https://google.com"), abrir("explorer")
    """
    subprocess.Popen(f'start "" {comando}', shell=True)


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
