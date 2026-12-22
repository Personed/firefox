# Base do Dobra para desktop

[Decisão D01 · R01](https://github.com/Personed/firefox/issues/2) · 22/12/2026 (UTC) · Engenharia de plataforma

A primeira compilação de desenvolvimento parte do **Firefox Release 162.0.2**, publicado em 21/12/2026. A revisão selecionada é [`240969af5975604545e2a230c17bcb3868808f45`](https://github.com/mozilla-firefox/firefox/commit/240969af5975604545e2a230c17bcb3868808f45). A aprovação desta base vale para desenvolvimento. Antes de distribuir, rever atualizações, termos, marca e a [matriz de validação](VALIDACAO.md).

## Histórico e linhas de trabalho

- `origin` aponta para [Personed/firefox](https://github.com/Personed/firefox). A origem do planejamento é `b5b8c8bc91218839a01908264908d0899c57e06a`. O commit [`215ae363`](https://github.com/Personed/firefox/commit/215ae363e9dc0b42cdc02c72c3ff2dedf6eb767e) introduziu os documentos e a marca.
- A `main` observada em `f36c3f387367d5bdbf4953d21b4a7222661368c5` contém a versão 164.0a1. Permanece disponível para exploração. Para levar o plano à linha estável, reaplicamos apenas `215ae363` com `git cherry-pick -x`. O identificador de patch estável é `e55e0f0e97a8e5b982d2e3a449e3266b2958d060` nas duas linhas.
- `upstream` aponta para [mozilla-firefox/firefox](https://github.com/mozilla-firefox/firefox), com envio desabilitado no checkout de trabalho. As tags originais são as referências limpas. A branch de integração do fork é `dobra/estavel`, criada na tag 162.0.2. Abrir PRs de `dobra/dNN-descricao` para **Personed/firefox** nessa linha.
- Para auditar o que é exclusivo do fork, usar `git log --oneline FIREFOX_162_0_2_RELEASE..HEAD` e `git diff --stat FIREFOX_162_0_2_RELEASE HEAD`. Em D01 o delta se limita às instruções, documentação, estudos da marca e ensaio. O navegador mantém o código da tag.

## Evidência de origem

A [lista de versões](https://product-details.mozilla.org/1.0/firefox_versions.json) indicava 162.0.2 em `LATEST_FIREFOX_VERSION`. As datas de publicação vêm do [histórico de correções](https://product-details.mozilla.org/1.0/firefox_history_stability_releases.json). O commit pode anteceder a publicação.

| Referência | Anterior | Selecionada |
| --- | --- | --- |
| Publicação | 15/12/2026 | 21/12/2026 |
| Tag Git | `FIREFOX_162_0_1_RELEASE` | `FIREFOX_162_0_2_RELEASE` |
| Git | `ce6adfe35a9021167733ceda961c17a59df8928b` | `240969af5975604545e2a230c17bcb3868808f45` |
| Árvore | `0273d510aa798e719331ba9a8618493a1fb418ed` | `3dbfa9cc645e6f7b76c5c32677b0ea838a96f5c0` |
| BuildID oficial Linux x64 en-US | `20261214154921` | `20261218144139` |
| SourceStamp e conversão do Lando | [`fdd738b6e67272b321ff9d63b5fe032badd32d90`](https://lando.moz.tools/api/hg2git/firefox/fdd738b6e67272b321ff9d63b5fe032badd32d90) | [`b9752a64d66f3a56ba7c6ae2811da23650f41a50`](https://lando.moz.tools/api/hg2git/firefox/b9752a64d66f3a56ba7c6ae2811da23650f41a50) |
| SHA-256 do arquivo Linux x64 en-US | [`0bba1f8c3c0187f1a1fff7de07ff4eb25a6524eb8ed2de8d638a2eed1e310d1a`](https://archive.mozilla.org/pub/firefox/releases/162.0.1/SHA256SUMS) | [`3d49013a713e8b3d17782bfc691fc1990f8a29b95c6548b6916b9c7a15106a31`](https://archive.mozilla.org/pub/firefox/releases/162.0.2/SHA256SUMS) |

As tags apontam diretamente a commits. A assinatura verificada é a de `SHA256SUMS`. Conferimos a impressão da chave primária Mozilla Software Releases (`14F26682D0916CDD81E37B6D61B7B526D98F0353`) com a [chave associada ao endereço de lançamento](https://keys.openpgp.org/vks/v1/by-email/release@mozilla.com). A subchave usada nos dois manifestos termina em `76767AA3`. O ensaio compara o hash do pacote com o manifesto, lê apenas `firefox/application.ini` e exige que o SourceStamp Mercurial convertido pelo Lando corresponda ao SHA Git fixado.

## Como reproduzir

Em Linux com Bash, Git com suporte a checkout esparso, curl, GnuPG, GNU tar, xz, sha256sum e Python 3, executar a partir da raiz do fork.

```bash
bash dobra/ensaiar-base.sh --pacotes
```

O [ensaio](ensaiar-base.sh) cria um repositório temporário, baixa as duas tags e confere o SHA, `version.txt` e `version_display.txt`. O argumento adicional inclui os dois pacotes oficiais (~178 MiB). Sem ele, verifica apenas o Git. O ensaio usa a rede para ler fontes públicas. Nenhum binário é executado, nenhuma conta é acessada e os commits de teste ficam na cópia temporária.

Para obter uma árvore limpa completa para comparação, executar em diretório vazio e conferir o commit e a árvore na tabela.

```bash
git clone --depth=1 --single-branch --branch FIREFOX_162_0_2_RELEASE \
  -o upstream https://github.com/mozilla-firefox/firefox.git referencia
cd referencia
git remote set-url --push upstream DISABLED
git remote add origin https://github.com/Personed/firefox.git
git rev-parse HEAD 'HEAD^{tree}'
git status --porcelain
```

### Resultado do ensaio em 22/12/2026

Debian 13.7 x86-64, Git 2.56.1. O intervalo contém 13 commits da Mozilla. A alteração sintética trocou apenas `MOZ_APP_DISPLAYNAME=Nightly` por `MOZ_APP_DISPLAYNAME=DobraEnsaio` em `browser/branding/unofficial/configure.sh` na 162.0.1. Resumo da execução com `--pacotes` em cópia temporária:

```text
162.0.1 e 162.0.2    tags, versões, assinaturas dos manifestos, hashes e SourceStamp conferidos
git cherry-pick      162.0.2, um arquivo, uma inserção e uma remoção
git revert           árvore idêntica à da tag 162.0.2
git cherry-pick      conflito provocado no mesmo campo contra VarianteLocal
cherry-pick --abort  HEAD anterior preservado, VarianteLocal intacta
git revert           3dbfa9cc645e6f7b76c5c32677b0ea838a96f5c0
git status           limpo
```

O conflito foi induzido no laboratório. A mudança de marca desaparece com a cópia temporária. A compilação isolada e o exercício de instalação permanecem em [D04](https://github.com/Personed/firefox/issues/5).

## Consequências para a compilação

| Ponto | O que foi conferido em 162.0.2 | Ação para o Dobra |
| --- | --- | --- |
| Otimização | A alfa já tem `build/mozconfig.cs-profile-generate` e configurações de PGO sensível ao contexto ausentes nesta tag. | Gerar cache e perfis por SHA, compilador e alvo. Para comparar desempenho usar a mesma revisão e as mesmas opções. |
| Identidade | [confvars.sh](../browser/confvars.sh) usa `browser/branding/unofficial` por padrão. Os quatro mozconfigs `release` oficiais ativam `--enable-official-branding`. | D04 deve separar produto, perfil, binário e canal. Não reutilizar os mozconfigs de publicação da Mozilla. |
| Plataformas | Existem configurações `linux64`, `win64`, `macosx64` e `macosx64-aarch64`. Os [requisitos oficiais](https://www.firefox.com/en-US/firefox/162.0.2/system-requirements/) incluem Windows 10+, macOS 10.15+ Intel e Apple silicon, Linux x64 com glibc 2.17+, GTK 3.14+, GLib 2.42+, libstdc++ 4.8.1+ e X.Org 1.0+. | Testar Windows 11 x64, macOS arm64 e x64, Linux x64 Wayland e X11. Registrar SO exato, compilador e otimizações por artefato em D04. |
| Integração | Os caminhos do [SDD](../SDD.md) para navegação, sessão, perfis, nova aba, migração, conta, Sync, senhas e atualização existem. A tag inclui [divisão de abas](../browser/components/tabbrowser/content/tabsplitview.mjs) e [teste nativo](../browser/components/tabbrowser/test/browser/tabs/browser_tab_splitview.js). | D25 deve demonstrar o comportamento em execução. A inspeção da árvore só confirma a presença dos componentes. |

## Próxima atualização

Criar uma branch temporária a partir de `dobra/estavel`, buscar a nova tag em `upstream` e validar a origem antes de integrá-la. Conferir a ancestralidade e o delta frente à nova referência limpa. Em caso de conflito, revisar mudanças de identidade, perfis, privacidade e atualização. Se houver dúvida, abortar a operação em curso. Em histórico compartilhado, reverter por novo commit. Repetir o ensaio com as duas revisões, recompilar e revalidar as provas afetadas antes de promover a atualização. Preservar a `main` e as tags originais.
