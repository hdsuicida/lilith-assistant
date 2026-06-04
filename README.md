# 🔮 Projeto LILITH — Assistente Virtual com IA e Automação Local

> Assistente de voz inteligente desenvolvido em **Python**, com arquitetura modular, memória persistente, visão computacional (OCR) e integração com OpenAI GPT.

---

## 🎯 O que é a Lilith?

A **Lilith** é um assistente virtual de voz que roda no Windows. Você fala, ela ouve, interpreta e age — abrindo programas, lendo a tela, lembrando preferências e até conversando com inteligência artificial. O projeto evoluiu em três versões, cada uma com um foco diferente.

---

## 🚀 Versões do Projeto

### 🌟 `GodLilith.py` — Modo Híbrido (Local + IA)
A versão definitiva. Funciona **offline por padrão** e conecta à IA da OpenAI apenas quando necessário.

- ✅ Executa comandos locais instantaneamente (sem gastar créditos de API)
- ✅ Conversa livremente via `gpt-4o-mini` quando ativado
- ✅ Modo online pode ser ligado/desligado **por comando de voz**
- ✅ Fallback elegante se não houver internet
- ✅ Chave de API carregada do `.env` — sem segredos no código

### 💻 `LilithOFF.py` — Modo Local (Offline)
Foco em velocidade e automação pura, sem depender de internet.

- ✅ Memória persistente de preferências (`memoria.json`)
- ✅ Abertura de programas: Discord, Spotify, Valorant, Explorador de Arquivos
- ✅ Visão computacional: lê texto da tela via OCR (Tesseract)
- ✅ Proteção contra comandos repetidos acidentais

### 🤖 `Lilith.py` — Modo Online (OpenAI)
Conversação pura com personalidade via API OpenAI.

- ✅ Personalidade elegante, inteligente e levemente irônica
- ✅ Timeout configurado (não trava se a API demorar)
- ✅ Tratamento de erros com respostas de humor sarcástico

---

## 🛠️ Stack Técnica

| Categoria | Tecnologia |
|---|---|
| Linguagem | Python 3.8+ |
| Reconhecimento de Fala | `speech_recognition` (Google Speech, PT-BR) |
| Gravação de Áudio | `sounddevice` + `scipy` |
| Síntese de Voz (TTS) | `pyttsx3` |
| Automação de Interface | `pyautogui` |
| Visão Computacional | `pytesseract` + `Pillow` |
| Inteligência Artificial | `openai` (gpt-4o-mini) |
| Variáveis de Ambiente | `python-dotenv` |
| Testes | `pytest` |
| Compilação .exe | `PyInstaller` |

---

## 📁 Estrutura do Projeto

```
Projeto LILITH/
├── lilith/                  # Pacote de módulos internos
│   ├── __init__.py
│   ├── config.py            # Carrega .env, constantes globais
│   ├── voz.py               # falar() + ouvir() + normalizar()
│   ├── memoria.py           # Memória persistente em JSON
│   ├── acoes.py             # abrir(), abrir_menu_iniciar()
│   └── ocr.py               # ver_tela() via Tesseract
├── tests/                   # Testes automatizados
│   ├── __init__.py
│   └── test_lilith.py       # Suite pytest
├── GodLilith.py             # Versão híbrida (Local + IA)
├── LilithOFF.py             # Versão local/offline
├── Lilith.py                # Versão online (OpenAI)
├── .env.example             # Modelo de configuração (seguro para o GitHub)
├── .env                     # Suas chaves reais (NÃO vai para o GitHub)
├── requirements.txt         # Dependências do projeto
└── README.md
```

---

## ⚙️ Instalação

### 1. Pré-requisitos

- **Python 3.8+** instalado
- **Tesseract OCR** para Windows:
  - Baixe em: [github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)
  - Instale e anote o caminho (padrão: `C:\Users\SEU_USUARIO\AppData\Local\Programs\Tesseract-OCR\tesseract.exe`)

### 2. Clone o repositório

```bash
git clone https://github.com/limahdev/lilith-assistant.git
cd lilith-assistant
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a chave da API (necessário para GodLilith e Lilith.py)

Copie o arquivo de exemplo e preencha com sua chave:

```bash
# Windows (PowerShell)
Copy-Item .env.example .env
```

Abra o `.env` e substitua `sua-chave-api-aqui` pela sua chave real:
```env
OPENAI_API_KEY=sk-...sua-chave-real...
```

> 🔒 O arquivo `.env` está no `.gitignore` — sua chave **nunca** será enviada ao GitHub.

---

## ▶️ Como Usar

### Rodar a God Lilith (recomendado)
```bash
python GodLilith.py
```

### Rodar a versão offline
```bash
python LilithOFF.py
```

### Rodar a versão online (OpenAI)
```bash
python Lilith.py
```

---

## 🗣️ Comandos de Voz

Para ativar, sempre chame pelo nome: **"Lilith"** ou **"Lili"**

| Comando | Ação |
|---|---|
| `"Lilith, abrir Spotify"` | Abre o Spotify |
| `"Lilith, abrir Discord"` | Abre o Discord |
| `"Lilith, abrir Valorant"` | Abre o Valorant (via Riot Client) |
| `"Lilith, abrir arquivos"` | Abre o Explorador de Arquivos |
| `"Lilith, abrir navegador"` | Abre o navegador configurado |
| `"Lilith, definir navegador opera"` | Salva Opera como padrão na memória |
| `"Lilith, o que está na tela?"` | Lê o texto visível na tela via OCR |
| `"Lilith, ativar modo online"` | Liga a IA da OpenAI *(God Lilith)* |
| `"Lilith, desativar modo online"` | Desliga a IA *(God Lilith)* |

---

## 🧪 Testes

```bash
py -3 -m pytest tests/ -v
```

A suite de testes cobre:
- Normalização de texto (remoção de acentos, espaços extras, maiúsculas)
- Memória persistente (lembrar, recuperar, ja_fez)
- Carregamento de configurações

---

## 📦 Compilando para .exe

Para gerar um executável standalone no Windows:

```bash
pyinstaller --clean GodLilith.spec
```

O executável será gerado em `dist/GodLilith.exe`.

> Se o comando `pyinstaller` não for encontrado, use o caminho completo:
> ```bash
> C:\Users\hd-s2\AppData\Local\Python\pythoncore-3.14-64\python.exe -m PyInstaller --clean GodLilith.spec
> ```

---

## 🗺️ Próximas Features

- [ ] Endpoint REST com Flask para a Lilith responder via API (integração back-end)
- [ ] Integração com agenda/calendário para lembretes por voz
- [ ] Suporte a múltiplos idiomas (EN, ES)
- [ ] Interface gráfica (GUI) com indicador visual de escuta
- [ ] Histórico de conversas com resumo diário

---

## 👤 Autor

**Helio Lima** — Dev Back-End em formação  
🔗 [linkedin.com/in/limahdev](https://linkedin.com/in/limahdev)  
🐙 [github.com/limahdev](https://github.com/limahdev)

---

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar, estudar e contribuir.
