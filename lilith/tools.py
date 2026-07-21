import json
from lilith.acoes import abrir, abrir_menu_iniciar
from lilith.ocr import ver_tela

# =============================================================
# Definição das Primitivas (Tools) para o LLM Local
# =============================================================

LILITH_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "abrir_programa",
            "description": "Abre um programa, aplicativo ou site executando um comando direto no Windows.",
            "parameters": {
                "type": "object",
                "properties": {
                    "comando": {
                        "type": "string",
                        "description": "O comando, URL ou nome do aplicativo (ex: 'spotify:', 'explorer', 'https://google.com', 'discord')."
                    }
                },
                "required": ["comando"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "pesquisar_menu_iniciar",
            "description": "Abre o menu iniciar do Windows e pesquisa por um programa apertando Enter. Útil para jogos ou programas sem atalho direto.",
            "parameters": {
                "type": "object",
                "properties": {
                    "nome": {
                        "type": "string",
                        "description": "O nome do programa para pesquisar (ex: 'valorant', 'calculadora')."
                    }
                },
                "required": ["nome"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "ler_tela",
            "description": "Captura a tela atual do usuário e retorna o texto visível.",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    }
]

def executar_tool(nome_tool: str, argumentos: dict) -> str:
    """Executa a ferramenta solicitada pelo LLM e retorna o resultado."""
    print(f"[Tools] Executando tool '{nome_tool}' com args: {argumentos}")
    
    try:
        if nome_tool == "abrir_programa":
            comando = argumentos.get("comando", "")
            abrir(comando)
            return f"Programa/URL '{comando}' aberto com sucesso."
        
        elif nome_tool == "pesquisar_menu_iniciar":
            nome = argumentos.get("nome", "")
            abrir_menu_iniciar(nome)
            return f"Programa '{nome}' aberto via Menu Iniciar."
        
        elif nome_tool == "ler_tela":
            texto = ver_tela()
            return f"Texto na tela: {texto}"
            
        return f"Erro: Ferramenta '{nome_tool}' não reconhecida."
    except Exception as e:
        return f"Erro ao executar '{nome_tool}': {e}"
