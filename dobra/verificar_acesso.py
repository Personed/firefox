# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

"""Confere o registro de D02, sem acessar serviços externos."""

import argparse
import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

REGISTRO = Path(__file__).with_name("acesso-mozilla.json")


def impedimento(registro, revisao, hoje):
    if not isinstance(registro, dict):
        return "registro inválido"
    if registro.get("estado") != "permitido":
        return "acesso pendente, incompatível ou sem decisão"
    if (
        not re.fullmatch(r"[0-9a-f]{40}", revisao)
        or registro.get("revisao_firefox") != revisao
    ):
        return "revisão do Firefox sem aprovação"
    try:
        inicio = date.fromisoformat(registro["avaliado_em"])
        limite = date.fromisoformat(registro["rever_ate"])
    except (KeyError, TypeError, ValueError):
        return "datas inválidas"
    if not inicio <= hoje < limite:
        return "parecer fora da validade"
    for campo in ("parecer_revisado", "cliente_autorizado", "retorno_autorizado"):
        valor = registro.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return f"falta documentar {campo}"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revisao", help="SHA completo da base Mozilla")
    args = parser.parse_args()
    try:
        registro = json.loads(REGISTRO.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        motivo = "registro ausente ou ilegível"
    else:
        motivo = impedimento(registro, args.revisao, datetime.now(timezone.utc).date())
    if motivo:
        print(f"D02 bloqueada — {motivo}. Consulte dobra/SERVICOS.md.", file=sys.stderr)
        return 1
    print("D02 documentada. A autorização do ensaio real é separada.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
