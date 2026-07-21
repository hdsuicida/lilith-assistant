from pathlib import Path
from datetime import datetime

from lilith.config import OBSIDIAN_VAULT


VAULT = Path(OBSIDIAN_VAULT)


def criar_pasta(nome: str) -> Path:
    """Cria uma pasta dentro do Vault."""

    pasta = VAULT / nome
    pasta.mkdir(parents=True, exist_ok=True)

    return pasta



def criar_nota(
    pasta: str,
    titulo: str,
    conteudo: str
) -> Path:
    """Cria uma nota Markdown."""

    destino = criar_pasta(pasta)

    arquivo = destino / f"{titulo}.md"

    texto = f"""# {titulo}

{conteudo}

---

Criado pela Lilith

Data: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}
"""

    arquivo.write_text(
        texto,
        encoding="utf-8"
    )

    return arquivo



def identificar_categoria(texto: str) -> str:
    """
    Decide onde salvar a memória.
    """

    texto = texto.lower()


    estudos = [
        "estudar",
        "curso",
        "bootcamp",
        "java",
        "python",
        "spring",
        "programação",
        "programacao",
        "aula"
    ]


    projetos = [
        "projeto",
        "lilith",
        "api",
        "sistema",
        "aplicação",
        "aplicacao"
    ]


    ideias = [
        "ideia",
        "imagino",
        "poderia",
        "melhorar",
        "criar"
    ]


    tarefas = [
        "fazer",
        "comprar",
        "resolver",
        "lembrar",
        "marcar"
    ]


    if any(palavra in texto for palavra in estudos):
        return "Estudos"


    if any(palavra in texto for palavra in projetos):
        return "Projetos"


    if any(palavra in texto for palavra in ideias):
        return "Ideias"


    if any(palavra in texto for palavra in tarefas):
        return "Tarefas"


    return "Memoria"



def salvar_nota(texto: str) -> str:
    """
    Salva uma anotação automaticamente
    na categoria correta.
    """

    categoria = identificar_categoria(texto)


    titulo = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )


    arquivo = criar_nota(
        pasta=categoria,
        titulo=titulo,
        conteudo=texto
    )


    return str(arquivo)