# 🔮 LILITH — Assistente Virtual de Voz Inteligente & Local

> **Assistente virtual de voz on-device para Windows**, desenvolvida em **Python 3.14+**, com arquitetura modular gerenciada pelo `uv`. 
> Combina o poder de IA local com **Ollama (Llama 3.1)**, transcrição com **Faster Whisper (GPU CUDA)**, integração nativa com **Obsidian**, **OCR de tela**, e síntese de voz **ElevenLabs / pyttsx3**.

---

## ✨ Principais Funcionalidades

- 🧠 **Cérebro LLM Local (Ollama + Function Calling)**: Responde dúvidas, executa ações e raciocina localmente com `llama3.1` sem enviar dados para a nuvem.
- 🎤 **Transcrição por Voz Ultra-Rápida (Faster Whisper)**: Reconhecimento de fala preciso acelerado por GPU (CUDA), preparado com *prompting* para evitar erros fonéticos.
- 🗣️ **Síntese de Voz (TTS Híbrido)**: Suporte a voz ultra-realista via **ElevenLabs** com fallback automático para motor offline local (**pyttsx3**).
- 📝 **Integração Automática com Obsidian**: Fala *"anote..."* ou *"guarde..."* e a Lilith salva a nota formatada em Markdown no seu Vault, categorizando automaticamente em *Estudos, Projetos, Ideias, Tarefas* ou *Memória*.
- 🚀 **Automação no Windows & Menu Iniciar**: Abre navegadores, programas (Spotify, Discord, VS Code) e lança jogos instalados (Valorant, CS2, LoL) via atalhos inteligentes e pesquisa no Menu Iniciar.
- 👁️ **Visão Computacional (OCR da Tela)**: Lê e analisa o texto presente na sua tela a qualquer momento usando **Tesseract OCR**.
- 🖥️ **Interface na Bandeja (System Tray GUI)**: Executa discretamente em segundo plano na barra de tarefas do Windows (`pystray`), com menu para silenciar, log ao vivo e configurações.
- 🛡️ **Memória & Antiduplicação**: Guarda preferências e previne a reexecução acidental de comandos consecutivos em um intervalo curto.

---

## ⚡ Como Iniciar Rapidamente

```powershell
uv run lili start
```

### 🩺 Diagnóstico de Ambiente
Verifique a saúde da GPU, Ollama e Tesseract OCR com o comando:
```powershell
uv run lili doctor
```

---

## 🛠️ Stack Técnica

| Categoria | Tecnologia | Descrição |
|---|---|---|
| **Linguagem** | Python 3.14+ | Core da aplicação |
| **Gerenciador** | `uv` | Gerenciamento de dependências e ambiente ultra-rápido |
| **LLM (Cérebro)** | **Ollama (Llama 3.1)** | Motor de linguagem local com Function Calling |
| **STT (Voz → Texto)** | **Faster Whisper (Medium)** | Reconhecimento de voz acelerado via NVIDIA CUDA 12 |
| **TTS (Texto → Voz)** | **ElevenLabs / pyttsx3** | Híbrido (nuvem de alta qualidade + voz offline local) |
| **Anotações** | **Obsidian Vault** | Criação automática de notas `.md` categorizadas |
| **Visão / OCR** | **Tesseract OCR + Pillow** | Leitura de texto na tela |
| **Automação** | `pyautogui` + `subprocess` | Interação com janelas e atalhos do Windows |
| **Interface** | `pystray` + `tkinter` | Ícone na barra de tarefas (System Tray) e janela de logs |
| **Testes** | `pytest` | Suíte de testes automatizados |

---

## 📁 Estrutura do Projeto

```
Projeto LILITH/
├── lilith/                  # Pacote principal da assistente
│   ├── __init__.py
│   ├── acoes.py             # Abertura de apps, URIs e Menu Iniciar
│   ├── config.py            # Configurações globais e variáveis de ambiente (.env)
│   ├── core.py              # Loop principal de áudio e fluxo de execução
│   ├── gui.py               # Interface System Tray (pystray + Tkinter)
│   ├── ia.py                # Integração com Ollama (API OpenAI local + Tools)
│   ├── memoria.py           # Persistência de estado e antiduplicação JSON
│   ├── obsidian.py          # Gerenciamento e categorização de notas no Obsidian Vault
│   ├── ocr.py               # Leitura de tela via Tesseract OCR
│   ├── tools.py             # Registro de ferramentas (Function Calling) para o LLM
│   ├── tray.py              # Auxiliares da bandeja
│   └── voz.py               # Motor de STT (Whisper CUDA) e TTS (ElevenLabs / pyttsx3)
├── tests/                   # Testes automatizados (Pytest)
│   └── test_lilith.py
├── assets/                  # Ícones e recursos visuais (.ico)
├── lili_cli.py              # CLI unificada (entrypoint `lili`)
├── pyproject.toml           # Dependências e configuração do pacote (`uv`)
├── .env                     # Variáveis de ambiente (chaves API e caminhos)
├── iniciar_lilith.vbs       # Script VBS para inicialização silenciosa com o Windows
└── README.md
```

---

## ⚙️ Instalação Passo a Passo

### 1. Pré-requisitos do Sistema

- **Python 3.14+**
- **uv** (gerenciador de pacotes moderno):
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
- **Ollama** (Motor de IA local):
  ```powershell
  winget install Ollama.Ollama
  ```
  Após instalar, baixe o modelo Llama 3.1:
  ```powershell
  ollama run llama3.1
  ```
- **Tesseract OCR**:
  - Baixe o instalador para Windows em [UB-Mannheim Tesseract Wiki](https://github.com/UB-Mannheim/tesseract/wiki) e instale no caminho padrão.

### 2. Clonar & Configurar

```powershell
git clone https://github.com/heliodlf/lilith-assistant.git
cd lilith-assistant
```

Crie o arquivo `.env` na raiz do projeto:
```ini
# ElevenLabs (Opcional - caso queira a voz ultra-realista)
ELEVENLABS_API_KEY=sua_chave_aqui
ELEVENLABS_VOICE_ID=seu_voice_id_aqui
VOICE_PROVIDER=elevenlabs # Use 'elevenlabs' ou 'local'

# Caminho do Tesseract OCR (se diferente do padrão)
TESSERACT_PATH=C:\Users\SEU_USUARIO\AppData\Local\Programs\Tesseract-OCR\tesseract.exe

# Vault do Obsidian (para anotações por voz)
OBSIDIAN_VAULT=C:\Caminho\Para\Seu\Vault
```

### 3. Sincronizar Dependências

```powershell
uv sync
```

---

## 🗣️ Wake Words & Ativação por Voz

Para ativar a Lilith, diga uma das **wake words** suportadas:

> 🔮 **"Lilith"**, **"Lili"**, **"Ei Lilith"**, **"Oi Lili"**, **"Hey Lilith"**, **"Ei Lili"**

Ao ouvir a ativação, ela emitirá um **bip sonoro** e ficará no aguardo do seu comando.

---

## 💬 Exemplos de Comandos por Voz

| O que dizer | Ação realizada | Categoria |
|---|---|---|
| *"Lilith, abre o Spotify"* | Abre o Spotify instantaneamente via protocolo URI | Automação |
| *"Oi Lili, inicia o Valorant"* | Pesquisa e executa o jogo via Menu Iniciar do Windows | Automação / Jogos |
| *"Anote que preciso estudar Python e FastAPI"* | Cria uma nota Markdown no Obsidian na pasta `Estudos` | Obsidian |
| *"Guarde essa ideia: criar um app de automação"* | Salva uma nota no Obsidian na pasta `Ideias` | Obsidian |
| *"O que está escrito na minha tela?"* | Tira um print e lê o texto visível via OCR | Visão Computacional |
| *"Me explica como funciona o algoritmo QuickSort"* | Responde utilizando o modelo Llama 3.1 rodando 100% offline | LLM / Dúvidas |
| *"Abre o VS Code"* | Lança o executável do Visual Studio Code | Automação |

---

## 🖥️ System Tray (Barra de Tarefas)

A Lilith fica ativa no canto inferior direito do Windows. Clicando com o botão direito no ícone da **Lilith** (🔮):

- 📡 **Modo Online/Offline**: Alterna preferências de execução.
- 🔇 **Silenciar**: Pausa temporariamente o microfone.
- 📋 **Ver Log**: Abre uma janela flutuante em modo escuro exibindo as atividades recentes.
- ⚙️ **Configurações**: Ajusta opções como navegação e bip de confirmação.
- ❌ **Encerrar**: Finaliza a assistente com segurança.

---

## 🚀 Iniciar Automaticamente com o Windows

Para rodar a Lilith automaticamente em segundo plano ao ligar o computador:

1. Pressione `Win + R` e digite `shell:startup`.
2. Copie o arquivo `iniciar_lilith.vbs` para dentro da pasta que se abriu.

---

## 🧪 Testes Automatizados

Para rodar a suíte de testes (cobrindo normalização de áudio, memória e configurações):

```powershell
uv run pytest tests/ -v
```

---

## 👤 Autor

**Helio Lima** — Desenvolvedor Backend Python & AI Systems  
🔗 [LinkedIn](https://linkedin.com/in/limahdev) | 🐙 [GitHub](https://github.com/heliodlf)

---

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar, estudar e contribuir.

