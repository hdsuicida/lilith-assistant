<<<<<<< HEAD
# 🔮 Projeto LILITH: Assistente Virtual de Voz

O **Projeto LILITH** é um assistente virtual de voz inteligente, ágil, altamente resiliente e customizável desenvolvido em Python. Ele possui duas vertentes principais: uma versão integrada com a inteligência artificial da OpenAI para interações naturais e uma versão focada em comandos locais (offline/direct) com memória integrada e visão computacional (OCR).

---

## 🚀 Versões do Projeto

### 1. `GodLilith.py` (Versão Híbrida Suprema / God Mode) 🌟
Esta é a versão definitiva e de nível superior que une **tudo** o que as versões offline e online fazem de melhor. Ela opera no conceito de **Local-First, Cloud-Hybrid**.
*   **Comandos Locais Automatizados:** Executa de forma 100% nativa e rápida todas as tarefas offline da `LilithOFF.py` (abrir softwares, memória persistente local de navegador, visão OCR da tela do computador).
*   **Inteligência Conversacional OpenAI:** Se você falar algo que não coincida com nenhum comando local, ela se conectará automaticamente na nuvem usando `gpt-4o-mini` para bater um papo elegante e sarcástico com você.
*   **Alternância Dinâmica por Voz:** Possui controle persistente por comandos de voz para ativar ou desativar o modo online sob demanda (salvo no seu arquivo de memória).
    *   *"Lilith, desativar modo online"* ➔ Opera estritamente no modo offline sem gastar sua internet ou créditos.
    *   *"Lilith, ativar modo online"* ➔ Liga a mente principal em nuvem para conversas livres.
*   **Super Tolerância a Falhas:** Caso ocorra uma falha de conexão ou sua internet caia enquanto ela tenta responder online, ela entra no modo de redundância local, avisando-o e continuando 100% operacional para os comandos de sistema locais.
*   **Nomes de Chamamento Adicionais:** Responde a *"Lilith"*, *"Lili"*, *"GodLilith"* ou *"God Lili"*.

### 2. `Lilith.py` (Versão Online / Inteligência Artificial)
Esta versão conecta-se diretamente à API da OpenAI para proporcionar conversas fluidas com personalidade própria.
* **Cérebro:** Integração com o modelo `gpt-4o-mini` da OpenAI.
* **Personalidade:** Elegante, inteligente, levemente irônica e perspicaz.
* **Resiliência e Tolerância a Falhas:**
  * **Tratamento de Exceções:** Possui tratamento de erros completo para quedas de internet ou problemas de faturamento na API, respondendo com humor sarcástico em vez de travar o programa.
  * **Controle de Latência:** Timeout de 10 segundos configurado nas requisições para evitar congelamento infinito se a API demorar a responder.
* **Segurança:** Configurada para priorizar chaves de API armazenadas de forma segura em variáveis de ambiente, protegendo seus acessos contra vazamentos em repositórios públicos.

### 3. `LilithOFF.py` (Versão Local / Foco em Produtividade)
Esta versão foi otimizada para funcionar com comandos diretos locais, dispensando chamadas a modelos de linguagem pagos e focando em velocidade de resposta e automação de rotinas no Windows.
* **Memória Persistente (`memoria.json`):** Salva suas preferências (como o navegador preferido) e lembra do histórico de execuções para evitar repetições indesejadas.
* **Visão Computacional (OCR):** Capaz de capturar a tela e "ler" textualmente o que você está vendo no momento através do Tesseract OCR.
* **Controle de Aplicações:** Comandos nativos otimizados para abrir programas como **Discord**, **Spotify**, **Valorant** (via Menu Iniciar do Windows), **Explorador de Arquivos** e navegadores web.

---

## 💎 Recursos de Arquitetura e Otimização (Em ambas as versões)

*   **Limpeza Inteligente de Armazenamento:** Ambas as versões utilizam blocos `try...finally` na captura de voz. O arquivo temporário WAV gerado a cada gravação do microfone é deletado do disco imediatamente após o processamento, prevenindo acúmulo de arquivos inúteis no sistema.
*   **Normalização Textual Robusta:** Implementação da função `normalizar(texto)` para remover acentos, pontuações e limpar espaços extras do áudio transcrito. Isso garante que comandos como *"Lilith, o que está na tela"* ou *"Lilith, o que você vê"* funcionem perfeitamente mesmo com variações de acentuação na transcrição.
*   **Processamento Não Bloqueante:** Abertura de softwares realizada com `subprocess.Popen` rodando em shell do Windows (`start "" {app}`). Isso permite que os programas abram em segundo plano de forma instantânea sem congelar a escuta do assistente.

---

## 🛠️ Tecnologias e Dependências

O projeto utiliza uma série de bibliotecas Python modernas para áudio, voz e automação:

*   **Gravação de Áudio:** `sounddevice`, `scipy`
*   **Reconhecimento de Fala:** `speech_recognition` (com engine do Google Speech em PT-BR)
*   **Síntese de Voz (TTS):** `pyttsx3`
*   **Automação e Screenshots:** `pyautogui`
*   **Visão Computacional / OCR:** `pytesseract` & `Pillow (PIL)`
*   **Integração de IA (Lilith.py):** `openai`

---

## 📋 Pré-requisitos (Windows)

1. **Python 3.8+** instalado em sua máquina.
2. **Tesseract OCR (Necessário para a função de visão):**
   * Baixe e instale o Tesseract OCR para Windows.
   * Certifique-se de que ele esteja instalado em: `C:\Users\hd-s2\AppData\Local\Programs\Tesseract-OCR\tesseract.exe` (ou ajuste o caminho na seção `OCR CONFIG` do `LilithOFF.py`).

---

## 💾 Instalação

1. Clone ou extraia os arquivos no diretório do projeto.
2. Abra o terminal na pasta do projeto e instale as dependências executando o comando abaixo:

```bash
pip install sounddevice speechrecognition scipy pyttsx3 pyautogui pytesseract pillow openai
```

---

## 🎙️ Como Usar

### Configurando a Chave de API da OpenAI (Recomendado)
Para rodar a versão com inteligência artificial de forma segura, crie uma variável de ambiente no seu sistema operacional chamada `OPENAI_API_KEY`:

*   **No Windows (PowerShell):**
    ```powershell
    $env:OPENAI_API_KEY="sua-chave-api-aqui"
    ```
*   **No Windows (CMD):**
    ```cmd
    set OPENAI_API_KEY=sua-chave-api-aqui
    ```

### Executando a God Lilith (Versão Híbrida Suprema) 🌟
```bash
python GodLilith.py
```

### Executando a Lilith (Local / Produtividade)
```bash
python LilithOFF.py
```

### Executando a Lilith (Online / OpenAI)
```bash
python Lilith.py
```

---

## 📦 Compilando o Executável (.exe)

Você pode transformar qualquer versão em um software `.exe` independente no Windows utilizando o **PyInstaller**. Um arquivo `.spec` otimizado foi criado para a versão suprema híbrida: `GodLilith.spec`.

### 1. Compilando a God Lilith (Modo Padrão)
Se o Python e o PyInstaller estiverem configurados no `PATH` global do seu Windows, execute na pasta do projeto:
```bash
pyinstaller --clean GodLilith.spec
```

### 2. Solução de Problemas (Caso dê erro de "Comando não encontrado")
Se o seu terminal Windows informar que o comando `pyinstaller` ou `python` não foi encontrado, é porque as pastas de instalação não estão configuradas nas variáveis de ambiente (`PATH`). Resolva rodando a compilação utilizando o caminho absoluto do interpretador do Windows:
```bash
# Executando o PyInstaller como módulo Python pelo caminho absoluto do interpretador
C:\Users\hd-s2\AppData\Local\Python\pythoncore-3.14-64\python.exe -m PyInstaller --clean GodLilith.spec
```

### 📂 Resultados da Compilação
*   **`dist/GodLilith.exe`**: O executável standalone final estará nesta pasta. Você pode criar um atalho para ele no seu desktop!
*   **`build/`**: Pasta temporária contendo arquivos de compilação do PyInstaller. Pode ser apagada após a conclusão.

---

## 🗣️ Principais Comandos de Voz

Para ativar o assistente, sempre chame-a pelos nomes de ativação **"Lilith"** ou **"Lili"**.

### Comandos de Produtividade (`LilithOFF.py` e `Lilith.py`)
*   **Abertura de Softwares:**
    *   *"Lilith, abrir Spotify"*
    *   *"Lilith, abrir Discord"*
    *   *"Lilith, abrir Valorant"* (Abre pesquisando no Menu Iniciar automaticamente)
    *   *"Lilith, abrir arquivos"* ou *"Lilith, abrir explorador"*
*   **Configuração e Navegação:**
    *   *"Lilith, definir navegador opera"* (Salva na memória que seu navegador padrão é o Opera - Apenas em `LilithOFF.py`)
    *   *"Lilith, abrir navegador"* (Abre o Opera se estiver na memória, caso contrário abre o navegador padrão do sistema)
*   **Visão (OCR - Apenas em `LilithOFF.py`):**
    *   *"Lilith, o que está na tela?"* ou *"Lilith, o que você vê?"* (Ela captura sua tela principal, extrai o texto visível por OCR e fala os primeiros caracteres em voz alta)

---

## 🧠 Como funciona a Inteligência Local (`LilithOFF.py`)

A LilithOFF utiliza um arquivo local chamado `memoria.json` estruturado da seguinte forma:
```json
{
    "navegador": "opera",
    "ultimo_comando": "abrir navegador"
}
```
*   **Prevenção de Repetição:** Se você pedir o mesmo comando consecutivamente em um curto espaço de tempo (ex: repetir *"abrir Spotify"* sem querer), ela detectará através da chave `"ultimo_comando"` e responderá gentilmente *"Já executei isso recentemente."* para evitar abrir múltiplas janelas do mesmo programa.
=======
