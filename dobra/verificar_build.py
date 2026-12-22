# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Verifica a saída do configure de D04 sem expor o ambiente do desenvolvedor."""

import argparse
import json
from pathlib import Path


def divergencias(config, otimizado):
    esperado = {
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
        "CARGO_PROFILE_RELEASE_OPT_LEVEL": "2" if otimizado else "1",
    }
    if config.get("OS_ARCH") == "Darwin":
        esperado["MOZ_MACBUNDLE_ID"] = "io.github.personed.dobradev"
        esperado["MOZ_MACBUNDLE_NAME"] = "Dobra Dev.app"

    proibidos = (
        "MOZ_ARTIFACT_BUILDS",
        "MOZ_OFFICIAL_BRANDING",
        "MOZ_UPDATER",
        "MOZ_MAINTENANCE_SERVICE",
        "MOZ_UPDATE_AGENT",
        "MOZ_DEFAULT_BROWSER_AGENT",
        "MOZ_STUB_INSTALLER",
    )
    for chave, valor in esperado.items():
        if config.get(chave) != valor:
            yield chave
    for chave in proibidos:
        if config.get(chave):
            yield chave
    if bool(config.get("MOZ_OPTIMIZE")) != otimizado:
        yield "MOZ_OPTIMIZE"
    if "-DHAVE_MAKENSISU=1" in config.get("PACKAGE_MANIFEST_DEFINES", ""):
        yield "HAVE_MAKENSISU"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("objdir", type=Path)
    parser.add_argument("--otimizado", action="store_true", help="Usar mozconfig.full")
    args = parser.parse_args()
    try:
        arquivo = args.objdir / "config.status.json"
        config = json.loads(arquivo.read_text(encoding="utf-8"))["substs"]
        alvo = config["OS_ARCH"], config["TARGET_CPU"]
    except (KeyError, OSError, ValueError, TypeError):
        parser.error(
            "config.status.json ausente ou inválido. Execute ./mach configure."
        )

    erros = list(divergencias(config, args.otimizado))
    if erros:
        parser.exit(1, "Configuração incompatível em " + ", ".join(erros) + "\n")
    print(
        "Dobra Dev", *alvo, "otimizado" if args.otimizado else "desenvolvimento", "OK"
    )


if __name__ == "__main__":
    main()
