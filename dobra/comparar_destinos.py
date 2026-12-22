# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Compara domínios empacotados, sem iniciar o navegador ou ler perfis."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from mozpack.mozjar import JarReader, JarReaderError

PREF = re.compile(
    r'^\s*(?:pref|sticky_pref|defaultPref)\s*\(\s*"([^"]+)"\s*,\s*"([^"]*)"',
    re.MULTILINE,
)
URL = re.compile(r"""(?:https?|wss?)://[^\s"'<>]+""", re.IGNORECASE)
REMOVIDAS_D04 = {
    "app.releaseNotesURL",
    "app.releaseNotesURL.aboutDialog",
    "app.releaseNotesURL.prompt",
    "app.update.url.details",
    "app.update.url.manual",
}
COLECOES = ("search-config-v2", "search-config-v3", "doh-providers")


def dominios(texto):
    resultado = set()
    for url in URL.findall(texto):
        partes = urlsplit(url)
        if not partes.hostname or partes.username is not None:
            raise ValueError
        resultado.add(partes.hostname.rstrip("."))
    return resultado


def ler(pasta, arquivos):
    pacote = pasta / "omni.ja"
    jar = JarReader(data=pacote.read_bytes()) if pacote.is_file() else None
    for nome in arquivos:
        dados = jar[nome].read() if jar else (pasta / nome).read_bytes()
        yield dados.decode("utf-8")


def inventario(raiz):
    geral, constantes = ler(raiz, ["greprefs.js", "modules/AppConstants.sys.mjs"])
    padrao, marca, *colecoes = ler(
        raiz / "browser",
        [
            "defaults/preferences/firefox.js",
            "defaults/preferences/firefox-branding.js",
            *(f"defaults/settings/main/{nome}.json" for nome in COLECOES),
        ],
    )
    preferencias = {}
    for arquivo in (geral, padrao, marca):
        for chave, valor in PREF.findall(arquivo):
            if chave.startswith(
                "extensions.webextensions.base-content-security-policy"
            ):
                continue
            preferencias[chave] = dominios(valor)
    preferencias = {k: v for k, v in preferencias.items() if v}
    if (
        not {"identity.fxaccounts.remote.root", "toolkit.telemetry.server"}
        <= preferencias.keys()
    ):
        raise ValueError

    constantes = re.sub(r"^//@line .*", "", constantes, flags=re.MULTILINE)
    servidores = re.search(r"REMOTE_SETTINGS_SERVER_URLS:\s*\[([^]]+)\]", constantes)
    if not servidores or not dominios(servidores[1]):
        raise ValueError
    catalogos = {"remote-settings": dominios(servidores[1])}
    for nome, texto in zip(COLECOES, colecoes, strict=True):
        registros = json.loads(texto)["data"]
        catalogos[nome] = dominios(json.dumps(registros))
        if not isinstance(registros, list) or not catalogos[nome]:
            raise ValueError
    return preferencias, catalogos


def comparar(referencia, variante):
    base, catalogos_base = referencia
    atual, catalogos = variante
    alteradas = {chave for chave in atual if atual[chave] != base.get(chave)}
    ausentes = base.keys() - atual.keys()
    divergencias = len(alteradas) + len(ausentes - REMOVIDAS_D04)

    def contar(prefs):
        hosts = set.union(*prefs.values())
        modelos = sum("%" in h for h in hosts)
        return len(hosts) - modelos, modelos

    print("Preferências com destinos (referência / variante)", len(base), len(atual))
    print("Domínios literais e modelos", contar(base), contar(atual))
    print("Remoções previstas em D04", len(ausentes & REMOVIDAS_D04))
    for nome in ("remote-settings", *COLECOES):
        antes, depois = catalogos_base[nome], catalogos[nome]
        print(nome, len(antes), len(depois))
        divergencias += int(antes != depois)
    print("Divergências para revisão", divergencias)
    return divergencias


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("referencia", type=Path)
    parser.add_argument("variante", type=Path)
    args = parser.parse_args()
    try:
        referencia = inventario(args.referencia)
        variante = inventario(args.variante)
    except (OSError, KeyError, TypeError, ValueError, JarReaderError):
        parser.error("Não foi possível ler os recursos necessários de ambos os builds.")
    return int(bool(comparar(referencia, variante)))


if __name__ == "__main__":
    raise SystemExit(main())
