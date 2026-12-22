#!/usr/bin/env bash
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

set -euo pipefail

case "${1:-}" in
    --configurar|--compilar) ;;
    *) echo "Uso: bash dobra/ci/completa.sh --configurar|--compilar" >&2; exit 2 ;;
esac

cd "$(git rev-parse --show-toplevel)"
export RUSTUP_TOOLCHAIN=1.95.0
export MOZCONFIG="$PWD/dobra/mozconfig.full"
export MACH_NO_TELEMETRY=1
export MOZ_CRASHREPORTER_DISABLE=1

printf 'Revisão %s, host %s %s\n' "$(git rev-parse HEAD)" "$(uname -s)" "$(uname -m)"
rustc --version
./mach --no-interactive configure
python3 dobra/verificar_build.py obj-dobra-full --otimizado

if [[ "$1" == --configurar ]]; then
    echo "Configuração verificada. Compilação completa não validada."
    exit 0
fi

./mach --no-interactive build -j"${DOBRA_JOBS:-4}"
du -sh obj-dobra-full
echo "Compilação completa concluída. Execução do navegador não validada."
