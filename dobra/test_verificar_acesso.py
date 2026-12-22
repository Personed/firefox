# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

import unittest
from datetime import date
from unittest.mock import patch

import verificar_acesso as acesso


class TestDecisao(unittest.TestCase):
    hoje = date(2026, 12, 22)
    sha = "a" * 40
    exemplo = {
        "estado": "permitido",
        "revisao_firefox": sha,
        "avaliado_em": "2026-12-22",
        "rever_ate": "2027-01-08",
        "parecer_revisado": "exemplo fictício",
        "cliente_autorizado": "cliente fictício",
        "retorno_autorizado": "retorno fictício",
    }

    def test_exemplo_completo(self):
        self.assertIsNone(acesso.impedimento(self.exemplo, self.sha, self.hoje))

    def test_estado_sem_permissao(self):
        for estado in ("pendente", "incompativel", "desconhecido", None, True):
            with self.subTest(estado=estado):
                registro = dict(self.exemplo, estado=estado)
                self.assertTrue(acesso.impedimento(registro, self.sha, self.hoje))

    def test_incompleto(self):
        for campo in self.exemplo:
            with self.subTest(campo=campo):
                registro = self.exemplo.copy()
                del registro[campo]
                self.assertTrue(acesso.impedimento(registro, self.sha, self.hoje))

    def test_parecer_inaplicavel(self):
        for campo, valor in [
            ("revisao_firefox", "b" * 40),
            ("avaliado_em", "2026-12-23"),
            ("rever_ate", "2026-12-22"),
            ("rever_ate", "data inválida"),
            ("parecer_revisado", "  "),
            ("cliente_autorizado", False),
        ]:
            with self.subTest(campo=campo):
                registro = dict(self.exemplo, **{campo: valor})
                self.assertTrue(acesso.impedimento(registro, self.sha, self.hoje))

    def test_arquivo_indisponivel(self):
        with (
            patch("sys.argv", ["verificar_acesso.py", self.sha]),
            patch.object(acesso, "REGISTRO") as arquivo,
            patch("sys.stderr"),
        ):
            for falha in (FileNotFoundError(), ValueError()):
                arquivo.read_text.side_effect = falha
                self.assertEqual(acesso.main(), 1)
