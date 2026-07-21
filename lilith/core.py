import time


from lilith.voz import falar, ouvir, beep_confirmacao
from lilith.memoria import salvar_ultimo, ja_fez
from lilith.gui import iniciar_tray, state, adicionar_log
from lilith.ia import processar_comando
from lilith.obsidian import salvar_nota

_WAKE_WORDS = [
    # Variações naturais
    "ei lilith", "oi lilith", "hey lilith", "godlilith", "god lili",
    "hey lili", "oi lili", "ei lili", "lilith", "lili",
    # Erros fonéticos comuns do Whisper ao transcrever 'Lilith'/'Lili' em PT:
    "lindy", "nini", "nimich", "lilit", "lilis", "lílith", "lilí",
    "lilin", "linit", "linith", "lilite", "oi lini", "oi lilit",
]

def loop() -> None:
    # Inicializa a GUI System Tray (se houver/quando houver)
    
    
    adicionar_log("LILITH (Motor Local) iniciada.")
    falar("LILITH iniciada e rodando no motor local.", prefixo="LILITH")

    while True:
        # Checa se deve encerrar via GUI
        if state.encerrar:
            adicionar_log("Encerrando loop de eventos.")
            break

        # Checa se está silenciada via GUI
        if state.silenciado:
            time.sleep(0.5)
            continue

        # Ciclo 1: PT com initial_prompt para Whisper reconhecer 'Lilith' como nome próprio
        # O initial_prompt "vicia" o modelo a esperar o nome, evitando alucinações em inglês
        cmd = ouvir(
            prefixo="🎤 Aguardando wake word...",
            duracao_seg=2.0,
            language="pt",
            initial_prompt="Lilith, Lili, Oi Lilith, Ei Lili, Hey Lilith."
        )

        if not cmd:
            continue

        # Checa se alguma wake word foi falada
        if any(name in cmd for name in _WAKE_WORDS):
            # Limpa a wake word do comando inicial
            import re
            cmd_limpo = cmd
            for name in _WAKE_WORDS:
                cmd_limpo = cmd_limpo.replace(name, "")
            # Remove pontuação e espaços residuais que sobraram após o strip
            cmd_limpo = re.sub(r"[^\w\s]", "", cmd_limpo).strip()

            # Se o usuário falou apenas a wake word, pede o comando completo
            if len(cmd_limpo) < 3:  # menos de 3 chars = só lixo residual
                beep_confirmacao()
                cmd_limpo = ouvir(prefixo="🎤 Ouvindo comando...", duracao_seg=8.0, language="pt")
                if not cmd_limpo:
                    continue
            else:
                # Se falou tudo junto, dá o beep de confirmação rápido
                beep_confirmacao()


            adicionar_log(f"Comando capturado: '{cmd_limpo}'")

            if ja_fez(cmd_limpo):
                msg_ja_fez = "Já executei esse comando recentemente."
                adicionar_log(msg_ja_fez)
                falar(msg_ja_fez, prefixo="LILITH")
                continue

            salvar_ultimo(cmd_limpo)


           # ==========================================
           # Obsidian
           # ==========================================

            gatilhos_nota = [
                "anote",
                "anotar",
                "nota",
                "salvar",
                "guarde"
            ]

            cmd_sem_pontuacao = cmd_limpo.replace(",", "")

            texto = None

            for gatilho in gatilhos_nota:

                if cmd_sem_pontuacao.startswith(gatilho):

                    texto = cmd_sem_pontuacao.replace(
                        gatilho,
                        "",
                        1
                    ).strip()

            if texto:

                salvar_nota(texto)

                resposta = "Pronto. Já anotei isso no meu cérebro."

                adicionar_log(resposta)

                falar(resposta, prefixo="LILITH")

                continue
            # ==========================================
            # IA + Tools
            # ==========================================

            resposta = processar_comando(cmd_limpo)

            adicionar_log(f"LILITH: {resposta}")

            falar(resposta, prefixo="LILITH")