# =============================================================
# lilith/memoria.py — Memória persistente em JSON
# =============================================================
import json
from lilith.config import MEMORY_FILE


def carregar_memoria() -> dict:
    """Carrega o arquivo de memória JSON do disco.
    Retorna um dicionário vazio se o arquivo não existir ou estiver corrompido.
    """
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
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
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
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


def salvar_ultimo(cmd: str) -> None:
    """Registra o último comando processado para evitar repetições."""
    lembrar("ultimo_comando", cmd)


def ja_fez(cmd: str) -> bool:
    """Verifica se o comando já foi executado recentemente."""
    return _memoria.get("ultimo_comando") == cmd


def get_memoria() -> dict:
    """Retorna uma cópia do estado atual da memória (útil para testes)."""
    return dict(_memoria)
