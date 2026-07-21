import json
from openai import OpenAI
from lilith.tools import LILITH_TOOLS, executar_tool
from lilith.gui import adicionar_log

# Configuração do Motor Cognitivo Local (Ollama)
OLLAMA_API_BASE = "http://localhost:11434/v1"
MODELO_PADRAO = "llama3.1"

def obter_cliente():
    """Tenta instanciar o cliente OpenAI apontando para o Ollama local."""
    try:
        return OpenAI(base_url=OLLAMA_API_BASE, api_key="ollama")
    except Exception as e:
        print(f"[IA Local] Erro ao inicializar cliente Ollama: {e}")
        return None

def processar_comando(comando: str) -> str:
    """Envia o comando para o LLM Local, permitindo que ele chame Tools se necessário."""
    cliente = obter_cliente()
    if not cliente:
        return "Desculpe, meu motor cognitivo local está offline."
        
    try:
        mensagens = [
            {
                "role": "system",
                "content": (
                    "Você é a Lilith, uma assistente virtual on-device local. "
                    "Sua personalidade é elegante, prestativa e direta. "
                    "Sempre que o usuário pedir para abrir um programa, ler a tela, "
                    "ou interagir com o Windows, use as funções (tools) disponíveis. "
                    "Seja concisa nas suas respostas de fala. "
                    "Não invente respostas se não tiver certeza."
                )
            },
            {"role": "user", "content": comando}
        ]
        
        adicionar_log(f"🧠 Consultando motor cognitivo ({MODELO_PADRAO})...")
        resposta = cliente.chat.completions.create(
            model=MODELO_PADRAO,
            messages=mensagens,
            tools=LILITH_TOOLS,
            tool_choice="auto",
        )
        
        mensagem = resposta.choices[0].message
        
        # Se o modelo decidir chamar uma tool
        if mensagem.tool_calls:
            for tool_call in mensagem.tool_calls:
                nome_tool = tool_call.function.name
                args = json.loads(tool_call.function.arguments)
                
                # Executa a tool localmente
                adicionar_log(f"⚙️ Executando Tool: {nome_tool}")
                resultado = executar_tool(nome_tool, args)
                adicionar_log(f"✅ Tool executada: {resultado}")
                
                return f"Ação executada: {resultado}"
        
        # Se não chamou tool, apenas conversa
        if mensagem.content:
            return mensagem.content
            
        return "Comando processado, mas não gerei resposta."
        
    except Exception as e:
        print(f"[IA Local] Erro na inferência: {e}")
        return "Desculpe, não consegui processar esse comando agora."
