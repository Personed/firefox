# Validação local do fork

[Issue D05](https://github.com/Personed/firefox/issues/6) · R12 · [Build D04](../BUILD.md) · [Critérios de execução](../VALIDACAO.md)

## Caminho curto para uma revisão

Em Linux com Git recente e Docker, selecione o commit a testar e rode na raiz do checkout.

```sh
git rev-parse HEAD
bash dobra/ci/rapida.sh
```

O [script](rapida.sh) lê quatro arquivos do **commit HEAD**. Alterações locais fora do commit ficam fora do ensaio. O primeiro uso baixa a imagem pública de Python 3.12 para Linux, fixada por digest. Depois, o contêiner inicia sem acesso externo, sem montagens do host, com usuário sem privilégios, sistema de arquivos somente leitura e diretório temporário em memória. O processo dos testes recebe somente PATH e HOME. Usa uma CPU, até 256 MiB de RAM e 64 processos. Nenhum perfil, segredo de assinatura ou credencial de conta é necessário.

A [suíte curta](../test_build_rapido.py) interpreta os dois mozconfigs como dados. Exercita a validação das identidades, proteções, compilação nativa, canal, serviço de manutenção e pacote. As variantes de SO usam objetos de teste sintéticos. A suíte não inicia Firefox, Conta Mozilla ou Sync.

## Compilação completa

Somente em um checkout completo revisado, com bootstrap e toolchain preparados conforme [D04](../BUILD.md). Em um ambiente limpo, escolha uma das duas execuções.

```sh
bash dobra/ci/completa.sh --configurar
bash dobra/ci/completa.sh --compilar
```

O [script](completa.sh) exige um modo explícito. A configuração sozinha valida as saídas do configure. A compilação repete essa etapa antes de construir a variante otimizada. Ajuste `DOBRA_JOBS` para regular o paralelismo. Registre o teste de abertura separadamente por sistema, conforme F01. Sem upload de binários nem assinatura.

| Execução | Orçamento inicial | Estado a registrar |
| --- | --- | --- |
| PR, Linux x64 | Até 6 minutos por execução do modelo, com checkout parcial e imagem de cerca de 124 MB descompactada | Código 0 da suíte completa ou falha |
| Gecko otimizado, Linux x64 e macOS nativo por arquitetura | 30 GB livres por diretório de objetos, reservar até 6 horas por alvo no primeiro ensaio | Medir duração, pico de disco e RAM, depois rever a reserva |
| Gecko otimizado, Windows x64 | 40 GB livres por diretório de objetos, mesma reserva de tempo | Registrar versão do SDK e uso de disco |

O limite do modelo rápido é uma previsão em minutos de executor. O limite de seis horas para a etapa completa é uma reserva de planejamento para o futuro executor. Não há execução hospedada habilitada por esta entrega. Antes de autorizar custos, multiplicar minutos previstos pela tarifa do executor e quantidade de alvos. Rodadas canceladas também podem consumir minutos.

Não há cache compartilhado no modelo de PR. Para o build completo, usar uma árvore de objetos nova por revisão e variante. Se houver cache de ferramentas, limitar a leitura e a escrita a integrações confiáveis e invalidar por SHA da base D01, SO, arquitetura, versão e origem de Rust, Clang e SDK, hashes de Cargo.lock, mozconfig e definições da toolchain. Nunca restaurar um cache de PR externo em uma compilação confiável.

## Modelo de GitHub Actions ainda inativo

[pr.yml](pr.yml) fica fora de `.github/workflows`. O evento previsto é `pull_request` na linha `dobra/estavel` do fork, com leitura de conteúdo e sem persistir credenciais de checkout. A ação está fixada pelo SHA completo. A configuração usa a cópia do script da base do PR, então ele precisa estar integrado à base antes de ativar o modelo. O teste do candidato roda no contêiner. Revisar mudanças no próprio workflow e no script antes de aprovar jobs externos.

Revisar antes a configuração do fork. O [tratador de PRs herdado](../../.github/workflows/pr-handler.yml) pode fechar e bloquear solicitações fora de uma equipe da Mozilla. O [fluxo de limpeza](../../.github/workflows/prune-try-branches.yml) possui escrita e é destinado a outros repositórios. Nenhum desses arquivos foi alterado ou acionado. Não passar credenciais de lançamento ao ambiente de PR.

Para cada alvo, registrar SHA, versão da ferramenta, comando, duração, disco e resultado. Marcar **não validado** se houve skip, cancelamento, timeout, ausência do relatório ou execução parcial. O teste de configuração e o resultado em Linux não qualificam os binários em outros alvos. Sem armazenar perfis, dumps, logs brutos ou dados de conta como artefatos.

## Evidência local de 22/12/2026

Em Linux x86_64, com imagem já disponível, o commit `8d7e38573a0147235d06e3d5c0d847dbd1bf73cc` passou nos seis testes em 6,90 s. Em branch local descartável, acrescentar `ac_add_options --enable-updater` ao mozconfig de desenvolvimento fez a mesma suíte encerrar com código 1 em 4,01 s. Somente o teste do mozconfig falhou. Não houve envio dessa branch.

O modo `--configurar` passou no checkout completo de D04 em `32cf16604540e16a26101a4d1789d6a76f8d711e`, com Rust 1.95.0. O configure levou 27,39 s. O build otimizado e os ensaios de PR no GitHub continuam pendentes. Não há resultado de CI hospedada ou taxa de execução medida no GitHub.
