# Dobra Dev no desktop

[Issue D04](https://github.com/Personed/firefox/issues/5) · R01 · [Base D01](BASE.md) · [Validação F01 e F08](VALIDACAO.md)

Esta variante de desenvolvimento roda diretamente da árvore compilada. Use uma conta descartável do sistema, dados sintéticos e rede de laboratório sem saída para serviços externos. A elegibilidade de Conta Mozilla e Sync continua em [D02](https://github.com/Personed/firefox/issues/3). Mantenha os testes sem login. Não distribua o binário.

## O que conferir

O [moz.configure](../browser/moz.configure) só seleciona a variante com `--enable-dobra-dev`. Os dois mozconfigs compilam Gecko a partir das fontes. A compilação usual do Firefox continua disponível em outra árvore.

| Campo | Valor da variante |
| --- | --- |
| Nome visível, fornecedor, nome base | Dobra Dev, Dobra, DobraDev |
| Executável, comunicação entre instâncias | `dobradev`, `dobradev-dobra-dev` |
| Perfil, canal local | `DobraDev`, `dobra-dev` |
| Diretório de marca, distribuição | [dobra-dev](../browser/branding/dobra-dev/), `io.github.personed` |
| macOS | `Dobra Dev.app`, `io.github.personed.dobradev` |
| Windows | `dobradev.exe`, manifesto próprio, sem agente de navegador padrão e sem instalador ou desinstalador NSIS herdado |

O identificador interno da aplicação usado na compatibilidade de extensões permanece o da base. A variante conserva suporte a Sync, assinaturas de extensões, sandbox, perfis dedicados e proteção contra regressão de perfil. Desliga o atualizador de binários da Mozilla e a pergunta de navegador padrão no início. O canal é apenas uma identificação. Não há mecanismo substituto de atualização nesta etapa.

Os nomes são provisórios até D03. Os ícones de desenvolvimento vêm de [unofficial](../browser/branding/unofficial/) até D14. A aparência de desenvolvimento não identifica uma distribuição aprovada. No Windows, a rotina herdada `RemoveDeprecatedKeys` em [shared.nsh](../browser/installer/windows/nsis/shared.nsh) apaga chaves de protocolo do Firefox. A variante exclui esse caminho do build. Faltam a verificação de integração com o SO e o ciclo de instalação e remoção independente. A implementação de pacotes assinados e atualizações pertence a D35–D38.

## Preparar a máquina

Use um checkout completo do fork na revisão da D04 a testar. A base é `FIREFOX_162_0_2_RELEASE` em `240969af5975604545e2a230c17bcb3868808f45`. Confira o SHA do fork e o estado da árvore antes de iniciar. Evite um `.mozconfig` local sobreposto. Os comandos a seguir partem da raiz em Bash, inclusive no terminal MozillaBuild.

| Host nativo | Preparação da base | Espaço livre recomendado pela base |
| --- | --- | --- |
| [Linux x64](../docs/setup/linux_build.md) | Git, Python 3 com venv, make, curl e dependências gráficas da distribuição | 30 GB |
| [Windows 11 x64](../docs/setup/windows_build.md) | MozillaBuild atual, Git, Python 3, ferramentas de compilação e SDK compatíveis. Use caminho curto sem espaços | 40 GB |
| [macOS arm64 ou x64](../docs/setup/macos_build.md) | Ferramentas de linha de comando do Xcode e Python 3.10 ou posterior. Execute em shell nativo de cada arquitetura compatível | 30 GB |

São referências de capacidade para um build por vez. Reserve espaço adicional para manter dois diretórios de objetos. O bootstrap precisa de rede para ferramentas de compilação. Com dependências de sistema já instaladas, use a opção que evita alterações no sistema.

```sh
git rev-parse HEAD
git status --short
./mach --no-interactive bootstrap --application-choice browser --no-system-changes
rustup toolchain install 1.95.0 --profile minimal
export RUSTUP_TOOLCHAIN=1.95.0
rustc --version
cargo --version
```

Se o bootstrap instalar ferramentas, reabra o terminal com o PATH indicado. Registre as versões de Python, Rust, Clang, SDK e o alvo detectado pelo configure. Guarde logs privados fora do checkout.

## Compilar

Para desenvolvimento use [mozconfig.dev](mozconfig.dev), com C/C++ sem otimização, Rust em nível 1 e sem símbolos de depuração. Usamos a versão de Rust da [toolchain da base](../taskcluster/kinds/toolchain/rust.yml). No Linux, o ensaio inicial com Rust 1.100.1 e nível 0 reteve referências a `recv` e `send` na biblioteca estática. O teste `check_networking` recusou essa saída. A verificação precisa passar sem exceções.

```sh
export MOZCONFIG="$PWD/dobra/mozconfig.dev"
./mach configure
python3 dobra/verificar_build.py obj-dobra-dev
./mach build -j4
du -sh obj-dobra-dev
```

Para validar a compilação completa otimizada use [mozconfig.full](mozconfig.full). Mantenha o mesmo canal e as mesmas restrições.

```sh
export MOZCONFIG="$PWD/dobra/mozconfig.full"
./mach configure
python3 dobra/verificar_build.py obj-dobra-full --otimizado
./mach build -j4
du -sh obj-dobra-full
```

Pare no primeiro erro e ajuste o paralelismo à memória disponível. [O verificador](verificar_build.py) lê apenas o `config.status.json` local e informa quais campos divergem. Um configure bem-sucedido permite iniciar a compilação. O resultado de execução deve ser registrado separadamente.

O bootstrap reutiliza ferramentas em `MOZBUILD_STATE_PATH` (normalmente `~/.mozbuild`) e o Cargo usa `CARGO_HOME`. Separe caches por base, host, alvo, versão da toolchain e conteúdo do mozconfig. Para uma compilação limpa, use um novo checkout da mesma revisão sem diretório de objetos, repita o bootstrap e os comandos da variante. Para um ensaio sem cache, use diretórios novos também para essas duas variáveis e deixe o sccache desativado. Não compartilhe artefatos locais com a referência Firefox.

## Validar sem conta

No Linux, use o Firefox oficial da mesma versão extraído em diretório separado e verificado conforme [D01](BASE.md). Forneça os dois executáveis ao [ensaio de perfis](testar_perfis_linux.py).

```sh
python3 dobra/testar_perfis_linux.py "$FIREFOX_REFERENCIA" obj-dobra-dev/dist/bin/dobradev
python3 dobra/testar_perfis_linux.py --automatico "$FIREFOX_REFERENCIA" obj-dobra-dev/dist/bin/dobradev
```

Os dois ensaios criam HOME e diretórios XDG temporários. O primeiro usa `--no-remote` e registra um perfil chamado `d04` em cada navegador sem fornecer um caminho. O segundo inicia uma sessão privada com `dbus-daemon` e deixa os dois produtos escolherem os perfis automaticamente, sem `-P` ou `--no-remote`. Nessa máquina de teste, a variante usa `~/.dobradev` e a referência usa `~/.config/mozilla/firefox`, dentro do HOME descartável.

Em modo offline, um servidor em loopback só libera as páginas quando as duas requisições chegam. Cada página grava um valor diferente na mesma origem. Após encerrar e reabrir os navegadores, o teste confere o valor renderizado, arquivos do perfil vizinho, atalhos e associações XDG de teste. Os resultados sem interface ainda precisam de confirmação no desktop e no encaminhamento de links do sistema.

Em máquina de teste exclusiva para cada alvo, salve o estado inicial dos perfis, atalhos e associações HTTP e HTTPS. Inicie os dois navegadores em modo offline, sem definir padrão e sem migrar dados. Abra a página local em ambos, encerre, reinicie e confirme a separação. Repita sem forçar `--no-remote` e confira o destino ao abrir um link no sistema.

- **Linux** — repetir no Wayland e X11. Comparar `xdg-settings get default-web-browser`, entradas desktop, `mimeapps.list` e registros de perfil.
- **Windows** — usar `obj-dobra-dev/dist/bin/dobradev.exe`. Comparar aplicativos padrão, atalhos, protocolos e entradas de desinstalação. O executável da árvore não deve registrar nem remover instaladores.
- **macOS** — verificar o identificador no `Info.plist` de `obj-dobra-dev/dist/Dobra Dev.app`, Launch Services, manipuladores padrão e perfis, em cada arquitetura. Respeitar os requisitos de assinatura do host.

Para o controle negativo, execute o verificador sobre um configure do Firefox sem a opção Dobra, em outro diretório de objetos. Espere código 1. Em testes separados, o configure da variante deve rejeitar opções conflitantes de nome, perfil, comunicação entre instâncias, canal, marca, agente de navegador padrão, atualizador e modo de artefatos.

Registre em [#5](https://github.com/Personed/firefox/issues/5) SHA, variante, SO, arquitetura, duração, ocupação, resultado por abertura e lacunas. Não envie perfis, logs brutos, configurações completas ou capturas pessoais. Para reverter, encerre o processo, retorne ao checkout de controle e descarte apenas a árvore e a conta de teste dedicadas. A instalação de produção, a remoção via SO e F08 precisam de validação própria.
