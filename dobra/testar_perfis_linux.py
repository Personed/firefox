# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Exercita F01 localmente com dois binários Linux e um HOME descartável."""

import argparse
import configparser
import subprocess
import sys
import tempfile
import threading
import zlib
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

CORES = {"firefox": "057365", "dobradev": "922db7"}


class Pagina(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        produto = self.path.removeprefix("/")
        if produto not in CORES:
            self.send_error(404)
            return
        if self.server.barreira:
            try:
                self.server.barreira.wait(timeout=45)
            except threading.BrokenBarrierError:
                self.send_error(503)
                return

        teste = f"localStorage.d04 === '{produto}'"
        if self.server.barreira:
            teste = f"!localStorage.d04 && (localStorage.d04 = '{produto}')"
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(
            f"""<!doctype html><body><script>
            if ({teste}) document.body.style.background = "#{CORES[produto]}";
            </script>""".encode()
        )


def executar(binario, ambiente, *args):
    processo = subprocess.run(
        [binario, "--headless", "--offline", "--no-remote", *args],
        check=False,
        cwd=ambiente["HOME"],
        env=ambiente,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        timeout=90,
    )
    if processo.returncode:
        sys.exit(f"Falha ao executar o navegador (código {processo.returncode}).")


def criar_perfil(binario, ambiente):
    raiz = Path(ambiente["HOME"])
    existentes = set(raiz.rglob("profiles.ini"))
    executar(binario, ambiente, "-CreateProfile", "d04")
    novos = set(raiz.rglob("profiles.ini")) - existentes
    if len(novos) != 1:
        sys.exit("O navegador não criou um registro de perfis independente.")
    registro = novos.pop()
    ini = configparser.ConfigParser(interpolation=None)
    ini.read(registro)
    perfil = (registro.parent / ini["Profile0"]["Path"]).resolve()
    if not perfil.is_relative_to(raiz) or not (perfil / "times.json").is_file():
        sys.exit("Perfil descartável inválido.")
    return perfil


def abrir(produto, binario, ambiente, porta, fase):
    imagem = Path(ambiente["HOME"]) / f"{produto}-{fase}.png"
    executar(
        binario,
        ambiente,
        "-P",
        "d04",
        "--screenshot",
        str(imagem),
        "--window-size",
        "120,80",
        f"http://127.0.0.1:{porta}/{produto}",
    )
    png = imagem.read_bytes()
    # O primeiro pixel da primeira linha tem preditor zero nos cinco filtros PNG.
    dados = zlib.decompress(png[png.index(b"IDAT") + 4 :])
    if dados[1:4].hex() != CORES[produto]:
        sys.exit(f"{produto} falhou na leitura isolada da página em {fase}.")


def testar(raiz, servidor, binarios):
    ambiente = {
        "HOME": str(raiz),
        "PATH": "/usr/bin:/bin",
        "LANG": "C.UTF-8",
        "XDG_CONFIG_HOME": str(raiz / ".config"),
        "XDG_CACHE_HOME": str(raiz / ".cache"),
        "XDG_DATA_HOME": str(raiz / ".local/share"),
        "XDG_STATE_HOME": str(raiz / ".local/state"),
        "XDG_RUNTIME_DIR": str(raiz / "runtime"),
        "MOZ_HEADLESS": "1",
        "MOZ_DISABLE_NONLOCAL_CONNECTIONS": "1",
        "MOZ_CRASHREPORTER_DISABLE": "1",
    }
    (raiz / "runtime").mkdir(mode=0o700)
    atalho = raiz / ".local/share/applications/firefox.desktop"
    atalho.parent.mkdir(parents=True)
    atalho.write_text(
        "[Desktop Entry]\nName=Firefox\nType=Application\nExec=firefox %u\n"
    )
    padrao = raiz / ".config/mimeapps.list"
    padrao.parent.mkdir()
    padrao.write_text(
        "[Default Applications]\nx-scheme-handler/https=firefox.desktop\n"
    )

    def associacoes():
        return {
            p: p.read_bytes()
            for nome in ("*.desktop", "mimeapps.list")
            for p in raiz.rglob(nome)
        }

    antes = associacoes()
    perfis = {p: criar_perfil(b, ambiente) for p, b in binarios.items()}
    print("Registros independentes com o mesmo nome de perfil OK")
    porta = servidor.server_port
    servidor.barreira = threading.Barrier(2)
    with ThreadPoolExecutor(2) as pool:
        tarefas = [
            pool.submit(abrir, p, b, ambiente, porta, "início")
            for p, b in binarios.items()
        ]
        for tarefa in tarefas:
            tarefa.result()
    print("Duas páginas simultâneas em modo offline OK")
    servidor.barreira = None
    for produto, binario in binarios.items():
        outro = perfis["firefox" if produto == "dobradev" else "dobradev"]
        arquivos = [
            outro.parent / "profiles.ini",
            outro / "prefs.js",
            outro / "times.json",
        ]
        copia = [p.read_bytes() for p in arquivos]
        abrir(produto, binario, ambiente, porta, "reinício")
        if copia != [p.read_bytes() for p in arquivos]:
            sys.exit("O reinício alterou arquivos do outro produto.")
        print(produto, "reinício e armazenamento da mesma origem OK")
    if antes != associacoes():
        sys.exit("Atalhos ou associações XDG alterados.")
    print("Atalhos e associações XDG no ambiente de teste OK")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("firefox", type=Path)
    parser.add_argument("dobradev", type=Path)
    args = parser.parse_args()
    if sys.platform != "linux":
        parser.error(
            "Este ensaio usa o modelo de perfis e as associações XDG do Linux."
        )
    binarios = {p: b.resolve(strict=True) for p, b in vars(args).items()}
    with tempfile.TemporaryDirectory() as pasta:
        with ThreadingHTTPServer(("127.0.0.1", 0), Pagina) as servidor:
            threading.Thread(target=servidor.serve_forever, daemon=True).start()
            try:
                testar(Path(pasta).resolve(), servidor, binarios)
            finally:
                servidor.shutdown()


if __name__ == "__main__":
    main()
