# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from comparar_destinos import COLECOES, comparar, inventario


class TestDestinos(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.raiz = Path(pasta.name)
        self.gravar(
            "greprefs.js", 'pref("toolkit.telemetry.server", "https://metricas.test");'
        )
        self.gravar(
            "modules/AppConstants.sys.mjs",
            'REMOTE_SETTINGS_SERVER_URLS:\n//@line 217\n["https://config.test/v2"],',
        )
        self.gravar(
            "browser/defaults/preferences/firefox.js",
            'pref("identity.fxaccounts.remote.root", "https://conta.test");\n'
            'pref("app.update.url.manual", "https://atualizador.test");\n'
            'pref("defesa", "https://protecao.test");',
        )
        self.marca = "browser/defaults/preferences/firefox-branding.js"
        self.gravar(self.marca, "")
        for nome in COLECOES:
            self.gravar(
                f"browser/defaults/settings/main/{nome}.json",
                json.dumps({"data": [{"url": "https://catalogo.test"}]}),
            )
        self.base = inventario(self.raiz)

    def gravar(self, nome, dados):
        arquivo = self.raiz / nome
        arquivo.parent.mkdir(exist_ok=True, parents=True)
        arquivo.write_text(dados, encoding="utf-8")

    def verificar(self, esperado):
        saida = io.StringIO()
        with redirect_stdout(saida):
            resultado = comparar(self.base, inventario(self.raiz))
        self.assertEqual(resultado, esperado)
        self.assertNotIn(".test", saida.getvalue())
        self.assertNotIn("sentinela", saida.getvalue())

    def test_ordem_das_preferencias(self):
        self.verificar(0)
        self.gravar(self.marca, 'pref("app.update.url.manual", "");')
        self.verificar(0)

    def test_troca_sem_mudar_total(self):
        self.gravar(self.marca, 'pref("defesa", "https://novo.test/sentinela");')
        self.verificar(1)

    def test_exclusao_de_protecao(self):
        self.gravar(self.marca, 'pref("defesa", "");')
        self.verificar(1)

    def test_servico_local_novo(self):
        self.gravar(self.marca, 'pref("sentinela", "http://127.0.0.1");')
        self.verificar(1)

    def test_catalogo_modificado(self):
        self.gravar(
            "browser/defaults/settings/main/doh-providers.json",
            json.dumps({"data": [{"url": "https://outro.test/sentinela"}]}),
        )
        self.verificar(1)

    def test_catalogo_ausente(self):
        self.gravar("browser/defaults/settings/main/search-config-v3.json", "{}")
        with self.assertRaises(KeyError):
            inventario(self.raiz)


if __name__ == "__main__":
    unittest.main()
