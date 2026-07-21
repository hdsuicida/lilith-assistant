from pystray import Icon, MenuItem, Menu
from PIL import Image
import threading
import sys


def abrir_lilith(icon, item):
    print("Abrindo Lilith...")


def encerrar(icon, item):
    icon.stop()
    sys.exit()


def criar_tray():

    imagem = Image.new(
        "RGB",
        (64, 64),
        (20, 20, 20)
    )

    menu = Menu(
        MenuItem(
            "Abrir Lilith",
            abrir_lilith
        ),
        MenuItem(
            "Encerrar",
            encerrar
        )
    )

    tray = Icon(
        "Lilith",
        imagem,
        "Lilith Assistente",
        menu
    )

    tray.run()


def iniciar_tray():

    thread = threading.Thread(
        target=criar_tray,
        daemon=True
    )

    thread.start()