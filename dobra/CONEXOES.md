# Conexões de desktop do Dobra

[Issue D06](https://github.com/Personed/firefox/issues/7) · R03 · [Base D01](BASE.md) · [Validação](VALIDACAO.md)

O Dobra precisa abrir, encontrar dados locais e recuperar sessões sem servidor do produto. Conta Mozilla e Sync são opcionais. Não há autorização para usar os serviços reais de conta neste ensaio. A [decisão D02](https://github.com/Personed/firefox/issues/3) precede a interoperabilidade real em [D13](https://github.com/Personed/firefox/issues/14).

## Resultado da inspeção em 22/12/2026

Comparei os recursos do Firefox 162.0.2 oficial para Linux x86_64 en-US, verificado em D01, com os recursos gerados em `dist/bin` na [D04](https://github.com/Personed/firefox/pull/46) em `98db57ac56e7ec903efb4a04ab7a10d9ad9f58f2`. A inspeção independe da conclusão da ligação do binário. Os números abaixo medem **configuração estática**.

| Conjunto | Referência | Dobra Dev | Diferença |
| --- | ---: | ---: | --- |
| Preferências com destinos HTTP(S) ou WebSocket | 132 | 127 | 5 remoções previstas |
| Domínios literais distintos nessas preferências | 53 | 53 | Nenhum novo |
| Modelos de domínio com localidade | 3 | 3 | Iguais |
| Servidor de Remote Settings | 1 | 1 | Igual |
| Domínios em search-config-v2 | 171 | 171 | Iguais |
| Domínios em search-config-v3 | 171 | 171 | Iguais |
| Domínios em doh-providers | 5 | 5 | Iguais |

A variante retirou os destinos de `app.releaseNotesURL`, das variantes `.aboutDialog` e `.prompt` e de `app.update.url.details` e `app.update.url.manual`. Outros links ainda usam os mesmos domínios. A comparação não encontrou destino adicional de conta ou coleta do Dobra nesses recursos. Ela não cobre URLs montadas em código, diretivas de compilação fora dos arquivos lidos, caminhos diferentes no mesmo domínio, alterações remotas, redirecionamentos, extensões ou tráfego real.

## Política e matriz de destinos

Os destinos abaixo são candidatos da revisão fixada. A presença de uma preferência não indica ativação. Região, compilação, consentimento, política da organização e ações do usuário alteram o resultado. A coluna final descreve o controle a verificar e a política proposta para o Dobra. Ainda é preciso validar sua aplicação.

| Cenário e classe | Domínio ou origem e operador | Finalidade e dados possíveis | Controle e condição de desligamento |
| --- | --- | --- | --- |
| Primeiro uso, rede do navegador | `firefox-portal-detection.com` e `location.services.mozilla.com` da Mozilla | Conectividade, portal cativo e região por IP | Testar `network.connectivity-service.enabled`, `network.captive-portal-service.enabled` e a resolução de região. Iniciar offline e adiar tentativas sem rede. Exigir autorização do provedor para a consulta regional |
| Configuração e proteção essenciais | `firefox.settings.services.mozilla.com` da Mozilla e destinos de anexos fornecidos pelo serviço | Atualizar coleções assinadas, bloqueios e estado de segurança. Versões de coleção e metadados de rede | Preservar verificação de assinatura, cache e listas locais. Em falha, manter dados válidos e investigar defasagem. Não desligar o serviço inteiro para impedir campanhas |
| Navegação e resolução de nomes | Resolvedor do sistema ou provedor DoH selecionado, como `mozilla.cloudflare-dns.com` ou `firefox.dns.nextdns.io` | Resolver nomes consultados. O operador depende da configuração | Respeitar a escolha de DNS seguro e a política da rede. Separar o nome resolvido da conexão ao resolvedor. Não forçar queda para DNS aberto |
| Boas-vindas e campanhas opcionais | ASRouter local, Remote Settings e destino do link escolhido | Exibir mensagens conforme elegibilidade, versão, região e interação | Verificar `browser.aboutwelcome.enabled`, provedores e controles `asrouter.userprefs.cfr.*`. Limitar a primeira execução a recursos locais e suprimir campanhas sem acordo |
| Nova aba e conteúdo opcional | `contile.services.mozilla.com`, `ads.mozilla.org` e `merino.services.mozilla.com` da Mozilla, com relays OHTTP quando aplicáveis | Atalhos, anúncios, recomendações e clima. Região, idioma, colocação e interação conforme o recurso | Nova aba local por padrão. Verificar `showSponsored`, `showSponsoredTopSites`, `feeds.section.topstories`, `showWeather` e `browser.topsites.contile.enabled`. Sem acordo ou consentimento, retirar integração comercial e medir chamadas residuais |
| Pesquisa solicitada e sugestões opcionais | Provedor selecionado, por exemplo `duckduckgo.com`, `ac.duckduckgo.com`, `www.google.com` ou `www.bing.com`. Merino e relays para sugestões da barra | Consulta enviada ao confirmar. Sugestões podem enviar texto parcial, idioma e região | Respeitar escolha do mecanismo e modo privado. Testar `browser.search.suggest.enabled`, `browser.urlbar.suggest.searches` e Quick Suggest separadamente. Sem autorização, excluir identificadores comerciais e manter busca local |
| Métricas e falhas opcionais | `incoming.telemetry.mozilla.org`, `dap.services.mozilla.com`, `dap-09-3.api.divviup.org` e relays. `crash-stats.mozilla.org` é um link de consulta | Métricas, interação ou relatório de falha podem conter dados de ambiente e identificadores | Sem coleta do Dobra. Não promover envio a terceiros sem base e autorização. Conferir upload de dados, pings da nova aba e envio de falhas separadamente. Não provocar falha nem anexar dump |
| Experimentos e distribuição de recursos | Remote Settings, Nimbus e `normandy.cdn.mozilla.net` da Mozilla | Regras de elegibilidade, variante e exposição a recurso | Conferir `app.shield.optoutstudies.enabled`, `app.normandy.enabled` e `nimbus.rollouts.enabled` separadamente. Bloquear estudos não autorizados e preservar correções de segurança |
| Atualização do aplicativo | Atualizador de binários ausente na variante D04 | Um canal de atualização poderia enviar versão, plataforma e canal | Verificar `MOZ_UPDATER` ausente no Dobra Dev e nenhuma oferta do Firefox. Aprovar origem, assinatura e recuperação em D35–D38 |
| Extensões e componentes | AMO, `services.addons.mozilla.org`, `versioncheck.addons.mozilla.org`, `versioncheck-bg.addons.mozilla.org`, `aus5.mozilla.org` e `archive.mozilla.org` da Mozilla | Catálogos, versões de extensões, compatibilidade e atualizações de componentes | Manter assinatura, bloqueios e atualizações de segurança. Recomendações são opcionais. Avaliar separadamente `extensions.update.enabled`, `extensions.systemAddon.update.enabled` e atualização da nova aba |
| Modelos e assistência opcionais | `model-hub.mozilla.org` da Mozilla e `mlpa-prod-prod-mozilla.freetls.fastly.net` para recursos remotos | Baixar modelo e versão. Inferência remota pode transmitir entrada do usuário | Separar download de execução. Verificar `browser.ml.enable`, `browser.ml.modelHubRootUrl` e `browser.smartwindow.enabled`. Sem consentimento e termos adequados, não iniciar inferência remota nem baixar modelo |
| DRM e codecs sob demanda | `aus5.mozilla.org` da Mozilla, `update.googleapis.com` do Google e provedor de mídia escolhido pelo site | Consultar ou baixar componente e versão. Licença do conteúdo é uma transação do site | Respeitar `media.eme.enabled` e `media.gmp-widevinecdm.enabled`. Verificar direitos para Widevine e codecs. Sem licença, não redistribuir o componente. Preservar verificações de integridade |
| Proteção contra fraude, malware e rastreamento | `safebrowsing.googleapis.com`, `safebrowsing.google.com`, `sb-ssl.google.com` do Google, Remote Settings e `shavar.services.mozilla.com` da Mozilla | Atualizar listas e consultar reputação. Prefixos de hash, metadados de download e dados de rede conforme o protocolo | Manter defesas ativas. Confirmar chaves próprias autorizadas e operação efetiva. Sem elegibilidade ou atualização comprovada, bloquear promoção e investigar. Nunca usar site malicioso como teste |
| Conta e Sync opcionais | `accounts.firefox.com`, `api.accounts.firefox.com`, `oauth.accounts.firefox.com`, `profile.accounts.firefox.com`, `token.services.mozilla.com`, `push.services.mozilla.com` e servidor descoberto pelo cliente nativo | Conta, pareamento, notificações e sincronização das categorias escolhidas. Dados sensíveis ficam no cliente nativo | Sem sessão, sem dependência de conta para iniciar. Usar dublês locais até D02. Respeitar desconexão e categorias do Sync. Nenhum proxy, cofre ou destino de conta do Dobra |
| Site ou extensão escolhida pelo usuário | Origem visitada, terceiros incorporados, serviço do autor da extensão, geolocalização sob permissão | Conteúdo, recursos e dados solicitados pela página ou extensão | Atribuir separadamente. Testar com origens sintéticas, recusar geolocalização no controle e respeitar permissões, isolamento e navegação privada |

Antes de distribuir, resolver direitos de uso para serviços de localização da Mozilla e do Google, Google Safe Browsing, sugestões e acordos de pesquisa, campanhas, telemetria, modelos, AMO, atualização de componentes, DRM e Conta Mozilla. A base referencia chaves de serviço em preferências de região, geolocalização e proteção. Não copiar valores ou reutilizar identificadores comerciais. Falta de permissão para recursos opcionais impede sua ativação. Falta de uma defesa essencial impede a promoção.

## Reproduzir a comparação

Em checkout completo com as ferramentas de D01, apontar para a pasta do Firefox oficial verificado e para o diretório de recursos gerado pela D04. No macOS, passar a pasta de recursos de cada bundle. Somente o par Linux acima foi inspecionado.

```sh
./mach python dobra/test_comparar_destinos.py -v
./mach python dobra/comparar_destinos.py "$FIREFOX_REFERENCIA_DIR" obj-dobra-dev/dist/bin
```

O [comparador](comparar_destinos.py) usa o leitor de `omni.ja` do Gecko ou arquivos já expandidos. Examina preferências literais de `greprefs.js`, `firefox.js` e `firefox-branding.js` na ordem da base. Exclui declarações da política de conteúdo de extensões, que não são requisições. Compara conjuntos por preferência e por catálogo. Emite somente contagens. Código 0 indica ausência de divergência inesperada nessa inspeção, 1 indica revisão necessária e 2 indica entrada incompleta ou inválida.

## Ensaio de rede ainda pendente

1. Criar perfis descartáveis equivalentes para referência e variante, sem suplementos externos. Registrar base, SHA, SO, variante, região de laboratório, cache frio ou aquecido e duração fixa. Nunca importar perfil pessoal.
2. Separar abertura sem interação, reinício, nova aba, digitação sem confirmação, pesquisa confirmada, página local, verificação de componentes, conteúdo opcional e saída. Observar também ociosidade e repetição com recurso opcional desligado. Manter proteções ativas.
3. Repetir offline e em rede de laboratório controlada com acesso externo negado por padrão. Usar simuladores locais para o cenário autenticado, sem transportar credenciais. Repetir com conta real apenas em D13 após decisão positiva e autorização. Não encaminhar a sessão a outro provedor.
4. No ponto de observação, contabilizar apenas cenário, classe, domínio público previsto e totais de tentativas, bloqueios e conclusões. Agregar origem de teste, terceiros e destinos desconhecidos em categorias sem dados pessoais. Não gravar URL completa, caminho, parâmetros, cabeçalhos, IP, horários individuais, identificadores ou conteúdo. Não capturar HAR nem interceptar TLS.
5. Comparar referência e variante por cenário. Investigar cada nova classe, destino inesperado, chamada opcional após recusa ou falta de atualização de segurança. Anexar somente contagens e decisão. Marcar etapa não observável ou interrompida como não validada.

O relatório dinâmico, o cenário autenticado simulado e a repetição autorizada em D13 continuam em aberto. Ausência de domínio novo em configuração estática não comprova ausência de coleta em execução.

## Fontes da revisão fixada

- [Preferências do navegador](../browser/app/profile/firefox.js), [preferências gerais](../modules/libpref/init/all.js), [preferências estáticas](../modules/libpref/init/StaticPrefList.yaml) e [ordem de leitura](../modules/libpref/Preferences.cpp).
- [Remote Settings](../services/settings/Utils.sys.mjs), [servidor da aplicação](../toolkit/modules/AppConstants.sys.mjs), [seleção dos catálogos de pesquisa](../toolkit/components/search/SearchUtils.sys.mjs) e [provedores DoH](../services/settings/static-dumps/main/doh-providers.json).
- [Atividade da nova aba](../browser/extensions/newtab/lib/ActivityStream.sys.mjs), [mensagens](../browser/components/asrouter/modules/ASRouter.sys.mjs), [experimentos](../toolkit/components/nimbus/lib/RemoteSettingsExperimentLoader.sys.mjs) e [modelos](../toolkit/components/ml/MLModelHubService.sys.mjs).
- [Descoberta da conta](../services/fxaccounts/FxAccountsConfig.sys.mjs), [proteção contra sites maliciosos](../toolkit/components/url-classifier/SafeBrowsing.sys.mjs) e [programas de atualização](../build/moz.configure/update-programs.configure).
