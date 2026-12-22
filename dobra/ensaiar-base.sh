#!/usr/bin/env bash
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.

set -euo pipefail

if (( $# > 1 )) || [[ $# == 1 && ${1:-} != --pacotes ]]; then
  echo "Uso: bash dobra/ensaiar-base.sh [--pacotes]" >&2
  exit 2
fi

anterior=ce6adfe35a9021167733ceda961c17a59df8928b
atual=240969af5975604545e2a230c17bcb3868808f45
marca=browser/branding/unofficial/configure.sh
dir=$(mktemp -d "${TMPDIR:-/tmp}/dobra.XXXXXXXX")
dir=$(cd "$dir" && pwd)
trap 'rm -rf -- "$dir"' EXIT
export GNUPGHOME="$dir/gnupg"
mkdir -m 700 "$GNUPGHOME"
mkdir "$dir/repo"
cd "$dir/repo"
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_COMMON_DIR GIT_OBJECT_DIRECTORY
git init -q
git config user.name "Dobra Test"
git config user.email "test@example.invalid"
git config commit.gpgSign false
git remote add upstream https://github.com/mozilla-firefox/firefox.git
git remote set-url --push upstream DISABLED
git fetch -q --no-tags --depth=40 --filter=blob:none upstream \
  tag FIREFOX_162_0_1_RELEASE tag FIREFOX_162_0_2_RELEASE
git sparse-checkout set --no-cone "/$marca" '/browser/config/version*.txt'

conferir() {
  if [[ $1 != "$2" ]]; then
    printf 'Esperado %s, obtido %s\n' "$2" "$1" >&2
    exit 1
  fi
}

pacote() (
  local versao=$1 sha=$2 hg=$3
  local arquivo="linux-x86_64/en-US/firefox-$versao.tar.xz"
  local chave=14F26682D0916CDD81E37B6D61B7B526D98F0353
  mkdir -p "$dir/$versao/linux-x86_64/en-US"
  cd "$dir/$versao"
  for item in KEY SHA256SUMS SHA256SUMS.asc "$arquivo"; do
    curl -fsSL --proto '=https' --max-time 300 --retry 2 \
      "https://archive.mozilla.org/pub/firefox/releases/$versao/$item" -o "$item"
  done
  gpg --batch --quiet --import KEY
  gpg --batch --status-fd=1 --verify SHA256SUMS.asc SHA256SUMS > status
  conferir "$(awk '$2 == "VALIDSIG" {print $NF}' status)" "$chave"
  awk -v f="$arquivo" '$2 == f {print}' SHA256SUMS | sha256sum -c -
  tar -xOf "$arquivo" firefox/application.ini > application.ini
  conferir "$(awk -F= '$1 == "Version" {print $2}' application.ini)" "$versao"
  conferir "$(awk -F= '$1 == "SourceStamp" {print $2}' application.ini)" "$hg"
  curl -fsSL --proto '=https' --max-time 30 --retry 2 \
    "https://lando.moz.tools/api/hg2git/firefox/$hg" -o revisao.json
  conferir "$(python3 -c 'import json; r=json.load(open("revisao.json")); print(r["hg_hash"], r["git_hash"])')" "$hg $sha"
  echo "Manifesto assinado e pacote conferido: $versao → $hg → $sha"
)

verificar() {
  local tag="FIREFOX_${1//./_}_RELEASE"
  conferir "$(git rev-parse "refs/tags/$tag^{commit}")" "$2"
  git switch -q --detach "$tag"
  conferir "$(git rev-parse HEAD)" "$2"
  conferir "$(<browser/config/version.txt)" "$1"
  conferir "$(<browser/config/version_display.txt)" "$1"
  conferir "$(git status --porcelain)" ""
  echo "$tag $2"
  if [[ ${4:-} == --pacotes ]]; then
    pacote "$1" "$2" "$3"
  fi
}

alterar_marca() {
  grep -qx 'MOZ_APP_DISPLAYNAME=Nightly' "$marca"
  sed "s/^MOZ_APP_DISPLAYNAME=Nightly$/MOZ_APP_DISPLAYNAME=$1/" "$marca" > marca.tmp
  mv marca.tmp "$marca"
  git commit -qm "Ensaio local: $1" -- "$marca"
}

verificar 162.0.1 "$anterior" fdd738b6e67272b321ff9d63b5fe032badd32d90 "${1:-}"
alterar_marca DobraEnsaio
mudanca=$(git rev-parse HEAD)
verificar 162.0.2 "$atual" b9752a64d66f3a56ba7c6ae2811da23650f41a50 "${1:-}"
git merge-base --is-ancestor "$anterior" "$atual"
git cherry-pick "$mudanca"
conferir "$(git diff --name-only "$atual" HEAD)" "$marca"
grep -qx 'MOZ_APP_DISPLAYNAME=DobraEnsaio' "$marca"
git diff "$atual" HEAD -- "$marca"
git revert --no-edit HEAD
arvore=$(git rev-parse "$atual^{tree}")
conferir "$(git rev-parse 'HEAD^{tree}')" "$arvore"

alterar_marca VarianteLocal
antes=$(git rev-parse HEAD)
if git cherry-pick "$mudanca" > "$dir/conflito.log" 2>&1; then
  echo "Faltou o conflito esperado" >&2
  exit 1
fi
conferir "$(git diff --name-only --diff-filter=U)" "$marca"
git cherry-pick --abort
conferir "$(git rev-parse HEAD)" "$antes"
grep -qx 'MOZ_APP_DISPLAYNAME=VarianteLocal' "$marca"
git revert --no-edit HEAD
conferir "$(git rev-parse 'HEAD^{tree}')" "$arvore"
conferir "$(git status --porcelain)" ""
echo "Reaplicação, conflito, abort e revert OK. Árvore: $arvore"
