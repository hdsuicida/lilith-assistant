# =============================================================
# lilith/memoria.py — Memória persistente em JSON
# =============================================================
import json
import time
import lilith.config as config


def carregar_memoria() -> dict:
    """Carrega o arquivo de memória JSON do disco.
    Retorna um dicionário vazio se o arquivo não existir ou estiver corrompido.
    """
    try:
        with open(config.MEMORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Garante que a chave de modo_online exista com valor padrão
            data.setdefault("modo_online", True)
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        return {"modo_online": True}


# Estado global da memória (carregado uma vez na inicialização)
_memoria: dict = carregar_memoria()


def salvar_memoria() -> None:
    """Persiste o estado atual da memória em disco."""
    try:
        with open(config.MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(_memoria, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"[Memória] Erro ao salvar: {e}")


def lembrar(chave: str, valor) -> None:
    """Armazena um valor na memória e persiste imediatamente."""
    _memoria[chave] = valor
    salvar_memoria()


def recuperar(chave: str):
    """Recupera um valor da memória. Retorna None se a chave não existir."""
    return _memoria.get(chave)


# Variáveis voláteis em memória para controle de eco/repetição de comandos
_ultimo_comando: str = ""
_ultimo_tempo: float = 0.0


def salvar_ultimo(cmd: str) -> None:
    """Registra o último comando processado para evitar repetições."""
    global _ultimo_comando, _ultimo_tempo
    _ultimo_comando = cmd
    _ultimo_tempo = time.time()


def ja_fez(cmd: str) -> bool:
    """Verifica se o comando já foi executado recentemente (cooldown de 3 segundos)."""
    global _ultimo_comando, _ultimo_tempo
    agora = time.time()
    return _ultimo_comando == cmd and (agora - _ultimo_tempo) < 3.0


def get_memoria() -> dict:
    """Retorna uma cópia do estado atual da memória (útil para testes)."""
    return dict(_memoria)

