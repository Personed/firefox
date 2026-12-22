# Identidade de instalação e direitos de distribuição

[D03 · R01](https://github.com/Personed/firefox/issues/4) · [Base 162.0.2](BASE.md) · 22/12/2026 (UTC)

**Usar Dobra apenas como nome de trabalho.** A pesquisa preliminar identificou produtos de software com a palavra Dobra e uma semelhança visual que merece análise. A distribuição permanece pendente de parecer sobre marca e direitos dos ativos, revisão do pacote e verificação dos identificadores. Este registro orienta engenharia e distribuição. Não constitui uma declaração de disponibilidade jurídica.

## Pesquisa de nome e símbolo

Brasil é o recorte inicial por causa da exigência de consulta ao INPI. Incluímos uma amostra dos EUA pelo segundo idioma do produto. Os mercados de lançamento ainda precisam ser definidos.

- **INPI.** A [busca de marcas](https://www.gov.br/inpi/pt-br/servicos/marcas/busca) respondeu com a página de manutenção (HTTP 503). Consultamos os sete arquivos XML da seção V disponíveis na [Revista da Propriedade Industrial](https://revistas.inpi.gov.br/rpi/), edições 2913 a 2919, de 03/11 a 15/12/2026. A edição 2920 ainda não oferecia XML de marcas. Os arquivos contêm publicações de atos, inclusive pedidos e concessões. Uma marca pode aparecer em mais de um ato.
- **Método.** Para cada `RM<edição>.zip`, contar processos com `marca/nome`, remover diacríticos e buscar a sequência `DOBRA` em maiúsculas. Houve 12 ocorrências em 110.180 entradas com nome, nenhuma exatamente igual a `DOBRA`. A amostra não cobre o histórico completo, equivalentes fonéticos nem marcas exclusivamente figurativas.
- **Casos para comparação.** Na [2916](https://revistas.inpi.gov.br/txt/RM2916.zip), processo 939583917, consta concessão para DOBRATRAÇO STUDIO CRIATIVO, classe 42, com serviços de arquitetura. Na [2917](https://revistas.inpi.gov.br/txt/RM2917.zip), processo 945845057, consta publicação para oposição do pedido DOBRA CULTURAL, classe 41. A natureza e a especificação dos serviços importam para avaliar confusão.
- **Lojas.** Nas consultas por `dobra` à App Store [BR](https://itunes.apple.com/search?term=dobra&country=BR&entity=software) e [EUA](https://itunes.apple.com/search?term=dobra&country=US&entity=software) aparecem [Dobra Digital](https://apps.apple.com/br/app/dobra-digital/id1557688732), [DOBRA para casais](https://apps.apple.com/br/app/dobra-casais-com-prop%C3%B3sito/id6819891001) e [Dobra Scan](https://apps.apple.com/br/app/dobra-scan/id6819077680). A [Google Play brasileira](https://play.google.com/store/search?q=dobra&c=apps&hl=pt_BR&gl=BR) também lista produtos com esse nome. As buscas de aplicativos para Mac [BR](https://itunes.apple.com/search?term=dobra&country=BR&entity=macSoftware) e [EUA](https://itunes.apple.com/search?term=dobra&country=US&entity=macSoftware) devolveram três itens cada, sem um navegador homônimo nessa amostra.
- **Símbolo.** Comparamos os ícones de 100 px dos três aplicativos acima com o [vetor do Dobra](marca/icone.svg). A carteira do Dobra Digital e o laço do aplicativo de casais se distinguem do nosso D. Dobra Scan, na categoria produtividade, combina uma forma semelhante a um “d” com uma folha dobrada branca sobre azul. Nosso D verde tem a dobra na haste esquerda. Levar a coincidência de palavra, papel e inicial à revisão em tamanho de ícone e em monocromia antes de investir em D14.

**Em aberto para o responsável de marca.** Repetir a consulta integral do INPI com radicais, variantes fonéticas e busca figurativa pela [classificação aplicável](https://www.gov.br/inpi/pt-br/servicos/marcas/classificacao-marcas). Começar por software baixável na classe 9 e revisar serviços afins na 42. Conferir os PDFs oficiais dos casos relevantes e a situação atual dos processos. Cobrir os países aprovados, a Microsoft Store e os catálogos Linux. Registrar parecer, território e data antes de adotar nome e símbolo definitivos.

## Contrato de instalação para D04

Proposta de nomes para ensaio em perfil descartável. Os identificadores de pacote ainda exigem verificação de disponibilidade e controle pelo editor. Separar ambos os canais do Firefox e entre si.

| Item | Desenvolvimento | Distribuição proposta |
| --- | --- | --- |
| Nome visível | Dobra Dev | Dobra |
| Nome técnico e executável | `dobradev` | `dobra` |
| Canal | `dobra-dev` | `dobra-stable` |
| Perfil explícito (`MOZ_APP_PROFILE`) | `DobraDev` | `Dobra` |
| Identificador de pacote proposto | `io.github.personed.dobradev` | `io.github.personed.dobra` |
| Windows, raiz de dados | `%APPDATA%\DobraDev` | `%APPDATA%\Dobra` |
| macOS, raiz de dados | `~/Library/Application Support/DobraDev` | `~/Library/Application Support/Dobra` |
| Linux GTK, raiz XDG | `$XDG_CONFIG_HOME/dobradev` | `$XDG_CONFIG_HOME/dobra` |

As raízes pressupõem o campo `Profile` explícito e seguem [AppendProfilePath](../toolkit/xre/nsXREDirProvider.cpp). No Linux, o padrão XDG é `~/.config`. Conferir também os caminhos legados `~/.dobradev` e `~/.dobra` quando aplicáveis, além de caches e dados locais do Windows. A [configuração do navegador](../browser/moz.configure) presume editor Mozilla. A [configuração da plataforma](../toolkit/moz.configure) permite distinguir o perfil. Um nome de janela diferente é insuficiente para provar isolamento.

D04 deve demonstrar as raízes efetivas, comunicação entre instâncias, associação de protocolos, atalhos, registro de desinstalação, identificadores de pacote e remoção ao lado do Firefox. Bloquear atualização pelo canal da Mozilla. Não trocar indiscriminadamente identificadores usados por extensões ou pelo cliente de contas. Até a verificação por plataforma, os caminhos acima são alvos de teste.

## Inventário de direitos e responsáveis

| Componente | Evidência e restrição | Decisão e função responsável |
| --- | --- | --- |
| Código Firefox e alterações em arquivos cobertos | [LICENSE](../LICENSE), [MPL 2.0](https://www.mozilla.org/en-US/MPL/2.0/) §§ 2.1, 3.1–3.4 e [FAQ](https://www.mozilla.org/en-US/MPL/2.0/FAQ/). Preservar avisos e oferecer o código-fonte correspondente sob a licença aplicável. | Engenharia inclui o código coberto e documenta alterações. Distribuição confere correspondência por versão e plataforma. |
| Bibliotecas nativas, Rust e recursos de terceiros | A [geração de licenças](../toolkit/content/gen_license_html.py) e o [modelo](../toolkit/content/license.html.mako) usam as declarações dos componentes. Os 71 arquivos em `toolkit/content/licenses/` não equivalem a uma lista dos componentes embarcados. | Engenharia gera `licenses.json` por build e reconcilia dependências, textos, créditos e obrigações com o conteúdo do pacote. Suspender itens sem direito documentado e a publicação se forem essenciais. |
| Nome Firefox, logotipos e imagens oficiais | [Política de distribuição](https://www.mozilla.org/en-US/foundation/trademarks/distribution-policy/) e [diretrizes de marca](https://www.mozilla.org/en-US/foundation/trademarks/policy/). O produto modificado requer identidade independente. | Design exclui as marcas da Mozilla como identidade de produto. Distribuição revisa instalador, Sobre, ícones, tela inicial e metadados. Preservar os créditos exigidos. |
| Nome, assinatura e oito SVGs do Dobra | [Guia de identidade](marca/README.md) e histórico de criação. A declaração de autoria e a licença de distribuição dos vetores ainda precisam de confirmação. | Design usa nos estudos internos. Responsável pela marca documenta cadeia de direitos e resultado da busca antes de incluir nos pacotes. |
| Fontes | O guia usa `system-ui` e assinatura em curvas. Não há arquivo de fonte na pasta de marca. | Design usa fontes do sistema sem redistribuí-las. Auditar à parte fontes incorporadas ou baixadas pela base. |
| Ilustração e estudos WebP | O guia identifica [Vinco](marca/vinco.webp) como arte gerada por IA. Faltam registro de procedência, licença e termos aplicáveis na criação. | Design retém Vinco fora do binário até a revisão. Fundo liso local disponível como alternativa. Excluir os estudos Mata, Papel e prancha do pacote. |
| Conta Mozilla e Sync | [D02](https://github.com/Personed/firefox/issues/3) trata de autorização de cliente e serviço. | Distribuição mantém os testes reais e a publicação pendentes. A licença do código não determina acesso ao serviço hospedado. |
| Widevine, OpenH264, mecanismos de busca, localização por rede e chaves de provedores | A inclusão ou aquisição de binários, permissões de uso, contratos e códigos de parceiro varia por fornecedor, região e versão. | Distribuição e privacidade inventariam em [D06](https://github.com/Personed/firefox/issues/7). Não empacotar binários nem usar chaves ou acordos da Mozilla por presunção. Manter as defesas obrigatórias e bloquear a distribuição se dependerem de autorização ausente. |

## Texto e fontes a conferir em cada pacote

- **Instalador e Sobre.** “Dobra é um navegador independente baseado em código aberto do Firefox. O projeto não tem vínculo oficial com a Mozilla nem recebe seu endosso.” Usar texto simples, sem logotipo da Mozilla. Oferecer acesso a `about:license` e às fontes da versão instalada.
- **Descrição.** “Guarde as abas de uma tarefa e retome de onde parou.” Validar a função antes de anunciar. Aguardar D02 e D13 para qualquer promessa de sincronização.
- **Publicação.** Em [Releases do fork](https://github.com/Personed/firefox/releases), anexar a cada versão o arquivo completo de fontes correspondentes, alterações, licenças, configuração de compilação e identificação do commit. Conferir que o link do pacote leva à versão exata e que o arquivo permite reproduzir o código distribuído. A prova pertence a D35–D40.
- **Revisão pendente.** Os textos são propostas. Ainda faltam a inspeção do instalador, do Sobre, das licenças geradas e dos pacotes reais. Se um direito mudar, suspender o componente afetado e repetir a revisão antes da distribuição.
