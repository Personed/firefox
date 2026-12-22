#!/usr/bin/env bash
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

set -euo pipefail

imagem=docker.io/library/python@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2
GIT_NO_LAZY_FETCH=1 git archive --format=tar --prefix=dobra/ HEAD:dobra -- \
    mozconfig.dev mozconfig.full verificar_build.py test_build_rapido.py |
    docker run --rm -i --network=none --read-only --user=65534:65534 \
        --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=64 \
        --memory=256m --cpus=1 --tmpfs=/tmp:rw,noexec,nosuid,nodev,size=16m,mode=1777 \
        "$imagem" sh -ec '
            cd /tmp
            tar -xf -
            test -s dobra/test_build_rapido.py
            python3 -I -B -c "import socket, sys; sys.exit(any(n != \"lo\" for _, n in socket.if_nameindex()))"
            exec env -i PATH=/usr/local/bin:/usr/bin:/bin HOME=/tmp \
                python3 -I -B -m unittest discover -s dobra -p test_build_rapido.py -v
        '
