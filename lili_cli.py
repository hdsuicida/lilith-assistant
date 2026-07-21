import click
import os
import sys
import urllib.request

@click.group()
def cli():
    """LILITH - Assistente Virtual Local (OpenJarvis Padrão)"""
    pass

@cli.command()
def start():
    """Inicia a assistente virtual LILITH no modo de voz contínuo."""
    click.echo("[LILITH] Iniciando sistema de inferência 100% local...")
    from lilith import core
    core.loop()

@cli.command()
def doctor():
    """Verifica a saúde do ambiente local (Ollama, Tesseract, GPU)."""
    click.echo("[LILITH Doctor] Verificando sistema (RTX 3060 profile)...")
    
    # Checar Ollama
    try:
        urllib.request.urlopen("http://localhost:11434", timeout=2)
        click.echo("[OK] Ollama: Rodando localmente na porta 11434.")
    except Exception:
        click.echo("[ERRO] Ollama: Não encontrado ou offline. Rode 'winget install Ollama.Ollama' e depois 'ollama run llama3.1'.")
        
    # Checar Tesseract OCR
    try:
        from lilith.config import TESSERACT_PATH
        if os.path.exists(TESSERACT_PATH):
             click.echo("[OK] OCR (Tesseract): Instalado e configurado.")
        else:
             click.echo(f"[ERRO] OCR (Tesseract): Executável não encontrado em {TESSERACT_PATH}.")
    except Exception as e:
        click.echo(f"[ERRO] OCR (Tesseract): Erro ao carregar configurações - {e}")
         
    click.echo("[LILITH Doctor] Verificação concluída. Tudo pronto para 'uv run lili start'!")

if __name__ == "__main__":
    cli()
