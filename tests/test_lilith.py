# =============================================================
# tests/test_lilith.py — Testes automatizados com pytest
# =============================================================
# Execute com: py -3 -m pytest tests/ -v
# =============================================================
import json
import os
import tempfile

import pytest


# =============================================================
# Testes — lilith.voz (normalização de texto)
# =============================================================
class TestNormalizar:
    """Garante que a normalização de texto funciona corretamente
    para que comandos com acentos, maiúsculas ou espaços extras
    sejam sempre reconhecidos.
    """

    def setup_method(self):
        from lilith.voz import normalizar
        self.normalizar = normalizar

    def test_remove_acentos(self):
        assert self.normalizar("abrir Spotify") == "abrir spotify"

    def test_remove_acento_agudo(self):
        assert self.normalizar("você") == "voce"

    def test_remove_acento_til(self):
        assert self.normalizar("atenção") == "atencao"

    def test_minusculas(self):
        assert self.normalizar("LILITH") == "lilith"

    def test_espaco_extra(self):
        assert self.normalizar("  lilith   abrir   discord  ") == "lilith abrir discord"

    def test_string_vazia(self):
        assert self.normalizar("") == ""

    def test_none_retorna_vazio(self):
        assert self.normalizar(None) == ""

    def test_comando_completo(self):
        resultado = self.normalizar("Lilith, o que está na tela?")
        assert "lilith" in resultado
        assert "esta" in resultado
        assert "tela" in resultado


# =============================================================
# Testes — lilith.memoria
# =============================================================
class TestMemoria:
    """Verifica persistência, leitura e comparação de comandos na memória."""

    def setup_method(self):
        """Usa um arquivo temporário para não poluir o memoria.json real."""
        import importlib
        import lilith.config as cfg
        import lilith.memoria as mem_module

        self._mem_module = mem_module
        self._original_cfg = cfg.MEMORY_FILE
        self._tmp = tempfile.NamedTemporaryFile(
            delete=False, suffix=".json", mode="w", encoding="utf-8"
        )
        json.dump({"modo_online": True}, self._tmp)
        self._tmp.close()

        # Redireciona o módulo para o arquivo temporário
        cfg.MEMORY_FILE = self._tmp.name
        importlib.reload(mem_module)

    def teardown_method(self):
        """Restaura o arquivo original e remove o temporário."""
        import importlib
        import lilith.config as cfg
        import lilith.memoria as mem_module

        cfg.MEMORY_FILE = self._original_cfg
        importlib.reload(mem_module)

        if os.path.exists(self._tmp.name):
            os.unlink(self._tmp.name)

    def test_lembrar_e_recuperar(self):
        from lilith.memoria import lembrar, recuperar
        lembrar("test_chave", "test_valor")
        assert recuperar("test_chave") == "test_valor"

    def test_recuperar_inexistente_retorna_none(self):
        from lilith.memoria import recuperar
        assert recuperar("chave_que_nao_existe") is None

    def test_salvar_ultimo_e_ja_fez(self):
        from lilith.memoria import salvar_ultimo, ja_fez
        salvar_ultimo("abrir spotify")
        assert ja_fez("abrir spotify") is True
        assert ja_fez("abrir discord") is False

    def test_ja_fez_cooldown_expirado(self):
        from lilith.memoria import salvar_ultimo, ja_fez
        salvar_ultimo("abrir spotify")
        assert ja_fez("abrir spotify") is True

        # Simula a passagem do tempo
        import lilith.memoria as mem_module
        mem_module._ultimo_tempo -= 4.0  # subtrai 4 segundos do timestamp

        assert ja_fez("abrir spotify") is False

    def test_ja_fez_falso_inicialmente(self):
        from lilith.memoria import ja_fez
        assert ja_fez("comando_nunca_executado") is False


# =============================================================
# Testes — lilith.config
# =============================================================
class TestConfig:
    """Verifica que as configurações são carregadas corretamente."""

    def test_tesseract_path_definido(self):
        from lilith.config import TESSERACT_PATH
        assert isinstance(TESSERACT_PATH, str)
        assert len(TESSERACT_PATH) > 0

    def test_audio_sample_rate_positivo(self):
        from lilith.config import AUDIO_SAMPLE_RATE
        assert AUDIO_SAMPLE_RATE > 0

    def test_audio_duration_positivo(self):
        from lilith.config import AUDIO_DURATION_SEC
        assert AUDIO_DURATION_SEC > 0

    def test_memory_file_definido(self):
        from lilith.config import MEMORY_FILE
        assert isinstance(MEMORY_FILE, str)
        assert MEMORY_FILE.endswith(".json")

    def test_openai_key_e_string(self):
        from lilith.config import OPENAI_API_KEY
        # Pode ser vazia, mas deve ser string
        assert isinstance(OPENAI_API_KEY, str)
