# =============================================================
# lilith/gui.py — Interface Gráfica / System Tray para LILITH
# =============================================================
import os
import sys
import time
import threading
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from PIL import Image
import pystray
from pystray import MenuItem as item

from lilith.memoria import lembrar, recuperar

# Estado global da GUI e logs
class LilithState:
    def __init__(self):
        self.silenciado = False
        self.encerrar = False

state = LilithState()
_icon = None
_logs = []

def adicionar_log(msg: str):
    """Adiciona uma mensagem aos logs em memória e imprime no console."""
    timestamp = time.strftime("[%H:%M:%S]")
    full_msg = f"{timestamp} {msg}"
    _logs.append(full_msg)
    print(full_msg)

def get_asset_path(filename: str) -> str:
    """Retorna o caminho correto para arquivos de assets, suportando empacotamento PyInstaller."""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, "assets", filename)
    base_dir = Path(__file__).parent.parent
    return str(base_dir / "assets" / filename)

def get_modo_online(item):
    return recuperar("modo_online")

def toggle_modo_online(icon, item):
    novo_estado = not recuperar("modo_online")
    lembrar("modo_online", novo_estado)
    adicionar_log(f"Modo online alterado para: {novo_estado}")
    icon.update_menu()

def get_silenciado(item):
    return state.silenciado

def toggle_silenciado(icon, item):
    state.silenciado = not state.silenciado
    adicionar_log(f"Silenciar alterado para: {state.silenciado}")
    icon.update_menu()

def abrir_log():
    """Abre uma janela Tkinter com o log de comandos."""
    def run():
        root = tk.Tk()
        root.title("LILITH — Logs de Atividade")
        root.geometry("600x450")
        root.configure(bg="#121212")
        
        ico_path = get_asset_path("lilith_icon.ico")
        if os.path.exists(ico_path):
            try:
                root.iconbitmap(ico_path)
            except Exception:
                pass

        # Estilo escuro elegante (Glassmorphism inspired dark colors)
        label = tk.Label(
            root, 
            text="Histórico de Atividades da LILITH", 
            bg="#121212", 
            fg="#8a2be2", 
            font=("Arial", 12, "bold")
        )
        label.pack(pady=10)

        # Container do Texto com Scrollbar
        frame = tk.Frame(root, bg="#121212")
        frame.pack(expand=True, fill=tk.BOTH, padx=15, pady=5)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        txt = tk.Text(
            frame, 
            wrap=tk.WORD, 
            bg="#1e1e1e", 
            fg="#e0e0e0", 
            insertbackground="white", 
            font=("Consolas", 10),
            yscrollcommand=scrollbar.set
        )
        txt.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)
        scrollbar.config(command=txt.yview)
        
        # Insere logs
        for log in _logs:
            txt.insert(tk.END, log + "\n")
        txt.config(state=tk.DISABLED)
        
        # Scroll para o fim do log
        txt.see(tk.END)
        
        root.mainloop()

    # Roda em thread separada para não travar o loop do tray
    t = threading.Thread(target=run, daemon=True)
    t.start()

def abrir_configuracoes():
    """Abre uma janela Tkinter para editar configurações de forma amigável."""
    def run():
        root = tk.Tk()
        root.title("LILITH — Configurações")
        root.geometry("400x320")
        root.configure(bg="#121212")
        root.resizable(False, False)
        
        ico_path = get_asset_path("lilith_icon.ico")
        if os.path.exists(ico_path):
            try:
                root.iconbitmap(ico_path)
            except Exception:
                pass

        # Título
        tk.Label(
            root, 
            text="Configurações da LILITH", 
            bg="#121212", 
            fg="#8a2be2", 
            font=("Arial", 14, "bold")
        ).pack(pady=15)
        
        # Layout centralizado
        tk.Label(root, text="Navegador Padrão:", bg="#121212", fg="#b0b0b0", font=("Arial", 10, "bold")).pack(anchor="w", padx=30, pady=5)
        
        nav_var = tk.StringVar(value=recuperar("navegador") or "padrao")
        
        frame_nav = tk.Frame(root, bg="#121212")
        frame_nav.pack(anchor="w", padx=45, pady=5)
        
        r1 = tk.Radiobutton(frame_nav, text="Padrão Windows", variable=nav_var, value="padrao", bg="#121212", fg="#a0a0a0", selectcolor="#222222", activebackground="#121212", activeforeground="#ffffff")
        r2 = tk.Radiobutton(frame_nav, text="Opera", variable=nav_var, value="opera", bg="#121212", fg="#a0a0a0", selectcolor="#222222", activebackground="#121212", activeforeground="#ffffff")
        r1.pack(side=tk.LEFT, padx=10)
        r2.pack(side=tk.LEFT, padx=10)

        # Beep de confirmação
        beep_var = tk.BooleanVar(value=recuperar("beep_confirmacao") is not False)
        c_beep = tk.Checkbutton(root, text="Emitir bip ao detectar wake word", variable=beep_var, bg="#121212", fg="#a0a0a0", selectcolor="#222222", activebackground="#121212", activeforeground="#ffffff")
        c_beep.pack(anchor="w", padx=30, pady=15)

        # Salvar configurações
        def salvar():
            lembrar("navegador", nav_var.get())
            lembrar("beep_confirmacao", beep_var.get())
            adicionar_log("Configurações atualizadas e salvas no disco.")
            messagebox.showinfo("Sucesso", "Configurações salvas!", parent=root)
            root.destroy()

        btn = tk.Button(
            root, 
            text="Salvar", 
            command=salvar, 
            bg="#8a2be2", 
            fg="white", 
            font=("Arial", 10, "bold"), 
            bd=0, 
            padx=25, 
            pady=6, 
            activebackground="#9932cc", 
            activeforeground="white"
        )
        btn.pack(pady=25)
        
        root.mainloop()

    # Roda em thread separada para não travar o loop do tray
    t = threading.Thread(target=run, daemon=True)
    t.start()

def encerrar_app(icon, item):
    adicionar_log("Encerrando LILITH via tray icon...")
    state.encerrar = True
    icon.stop()

def setup_tray():
    global _icon
    ico_path = get_asset_path("lilith_icon.ico")
    if os.path.exists(ico_path):
        img = Image.open(ico_path)
    else:
        # Fallback se ícone sumir
        img = Image.new("RGB", (64, 64), color=(138, 43, 226))
        
    menu = pystray.Menu(
        item("🤖 LILITH — Ativa", lambda: None, enabled=False),
        pystray.Menu.SEPARATOR,
        item("📡 Modo Online", toggle_modo_online, checked=get_modo_online),
        item("🔇 Silenciar", toggle_silenciado, checked=get_silenciado),
        item("📋 Ver Log", abrir_log),
        item("⚙️ Configurações", abrir_configuracoes),
        pystray.Menu.SEPARATOR,
        item("❌ Encerrar Lilith", encerrar_app)
    )
    
    _icon = pystray.Icon("LILITH", img, "LILITH Assistente", menu)
    _icon.run()

def iniciar_tray():
    """Inicializa a interface tray da LILITH em uma thread separada."""
    t = threading.Thread(target=setup_tray, daemon=True)
    t.start()
