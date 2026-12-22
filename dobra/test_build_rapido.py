# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Exercita o contrato de configuração da D04 sem compilar ou abrir o navegador."""

import shlex
import unittest
from pathlib import Path

from verificar_build import divergencias

PASTA = Path(__file__).resolve().parent
DEV = {
    "OS_ARCH": "Linux",
    "TARGET_CPU": "x86_64",
    "MOZ_DOBRA_DEV": "1",
    "MOZ_APP_NAME": "dobradev",
    "MOZ_APP_BASENAME": "DobraDev",
    "MOZ_APP_DISPLAYNAME": "Dobra Dev",
    "MOZ_APP_VENDOR": "Dobra",
    "MOZ_APP_PROFILE": "DobraDev",
    "MOZ_APP_REMOTINGNAME": "dobradev-dobra-dev",
    "MOZ_DISTRIBUTION_ID": "io.github.personed",
    "MOZ_BRANDING_DIRECTORY": "browser/branding/dobra-dev",
    "MOZ_UPDATE_CHANNEL": "dobra-dev",
    "MOZ_DEDICATED_PROFILES": "1",
    "MOZ_BLOCK_PROFILE_DOWNGRADE": "1",
    "MOZ_SANDBOX": "1",
    "MOZ_REQUIRE_SIGNING": "1",
    "MOZ_SERVICES_SYNC": "1",
    "COMPILE_ENVIRONMENT": "1",
    "CARGO_PROFILE_RELEASE_OPT_LEVEL": "1",
}


class TestBuildRapido(unittest.TestCase):
    def test_mozconfigs(self):
        comum = [
            "ac_add_options --enable-application=browser",
            "ac_add_options --enable-dobra-dev",
        ]
        for variante, extras in (
            (
                "dev",
                [
                    "ac_add_options --disable-optimize",
                    "ac_add_options RUSTC_OPT_LEVEL=1",
                    "ac_add_options --disable-debug-symbols",
                ],
            ),
            ("full", ["ac_add_options --enable-optimize"]),
        ):
            with self.subTest(variante=variante):
                arquivo = PASTA / f"mozconfig.{variante}"
                linhas = arquivo.read_text(encoding="utf-8").splitlines()
                opcoes = [shlex.split(linha, comments=True) for linha in linhas]
                objdir = f"mk_add_options MOZ_OBJDIR=@TOPSRCDIR@/obj-dobra-{variante}"
                previsto = [linha.split() for linha in [objdir, *comum, *extras]]
                if sorted(opcao for opcao in opcoes if opcao) != sorted(previsto):
                    self.fail("O mozconfig diverge da configuração revisada.")

    def test_variantes(self):
        full = dict(DEV, MOZ_OPTIMIZE="1", CARGO_PROFILE_RELEASE_OPT_LEVEL="2")
        for config, otimizado in ((DEV, False), (full, True)):
            self.assertEqual(list(divergencias(config, otimizado)), [])
            self.assertIn("MOZ_OPTIMIZE", divergencias(config, not otimizado))

    def test_campos_obrigatorios(self):
        for chave in DEV.keys() - {"OS_ARCH", "TARGET_CPU"}:
            with self.subTest(chave=chave):
                config = {**DEV, chave: None}
                self.assertIn(chave, divergencias(config, False))

    def test_conflitos(self):
        for chave in (
            "MOZ_ARTIFACT_BUILDS",
            "MOZ_OFFICIAL_BRANDING",
            "MOZ_UPDATER",
            "MOZ_MAINTENANCE_SERVICE",
            "MOZ_UPDATE_AGENT",
            "MOZ_DEFAULT_BROWSER_AGENT",
            "MOZ_STUB_INSTALLER",
        ):
            with self.subTest(chave=chave):
                self.assertIn(chave, divergencias({**DEV, chave: "1"}, False))

    def test_instalador_windows(self):
        config = dict(
            DEV, OS_ARCH="WINNT", PACKAGE_MANIFEST_DEFINES="-DHAVE_MAKENSISU=1"
        )
        self.assertIn("HAVE_MAKENSISU", divergencias(config, False))

    def test_identidade_macos(self):
        config = dict(DEV, OS_ARCH="Darwin", TARGET_CPU="aarch64")
        self.assertEqual(
            set(divergencias(config, False)), {"MOZ_MACBUNDLE_ID", "MOZ_MACBUNDLE_NAME"}
        )
        config.update(
            MOZ_MACBUNDLE_ID="io.github.personed.dobradev",
            MOZ_MACBUNDLE_NAME="Dobra Dev.app",
        )
        self.assertEqual(list(divergencias(config, False)), [])


if __name__ == "__main__":
    unittest.main()
