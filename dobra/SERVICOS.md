# Conta Mozilla e Firefox Sync no Dobra

[D02 · R02](https://github.com/Personed/firefox/issues/3) · [Base examinada](BASE.md) · 22/12/2026 (UTC) · Distribuição

**Decisão pendente.** O Dobra pode continuar o desenvolvimento local e os testes com simuladores. Permanecem bloqueados os testes com servidores reais de conta e Sync, a homologação de interoperabilidade [D13](https://github.com/Personed/firefox/issues/14) e a distribuição. Não houve pedido de acesso, cadastro, login ou chamada de validação. A [decisão legível por máquina](acesso-mozilla.json) deve ser revista até 08/01/2027, antes de cada troca da base ou imediatamente após resposta oficial ou mudança de política.

## O que as fontes permitem concluir

Fontes públicas consultadas em 22/12/2026. A análise considera um fork desktop independente, com outra marca, instalação e canal próprios, sem serviço de conta ou intermediário operado pelo projeto.

| Fonte | Alcance e consequência |
| --- | --- |
| [Termos de contas](https://www.mozilla.org/en-US/about/legal/terms/services/), 16/09/2026, “Services (e)”, “Mozilla's Proprietary Rights” e “Term; Termination” | Descrevem o Sync para usuários do Firefox, exigem conta para sincronizar, reservam os direitos de marca e preveem suspensão do serviço. A elegibilidade do cliente redistribuído pelo Dobra segue sem confirmação. |
| [Aviso de privacidade](https://www.mozilla.org/en-US/privacy/mozilla-accounts/), 10/08/2026 | A Mozilla descreve o tratamento de dados de conta, dispositivo e uso. Antes de oferecer a integração, informar o operador, o que é sincronizado e o que fica no perfil. Permitir uso sem login. |
| [Política de distribuição](https://www.mozilla.org/en-US/foundation/trademarks/distribution-policy/) e [diretrizes para projetos abertos](https://www.mozilla.org/en-US/foundation/trademarks/policy/) | A distribuição modificada com marcas da Mozilla exige permissão escrita. Identidade própria e atribuição factual são assuntos separados da autorização para acessar os servidores. |
| [Integração com FxA](https://mozilla.github.io/ecosystem-platform/relying-parties/tutorials/integration-with-fxa), 20/08/2026, e [requisitos](https://mozilla.github.io/ecosystem-platform/relying-parties/reference/integration-requirements), 13/10/2026 | O guia descreve o cadastro de um serviço que autentica usuários via OAuth/OIDC, disponível a grupos Mozilla mediante solicitação. Pede retornos para testes e produção, contato e recepção de eventos. Não estabelece que um fork possa adotar a identidade do Firefox Desktop. |
| [Serviços integrados ao Firefox](https://mozilla.github.io/ecosystem-platform/relying-parties/how-tos/firefox-browser-services) e [escopos OAuth](https://mozilla.github.io/ecosystem-platform/reference/oauth-details) | Acesso de um serviço dentro do navegador e acesso do navegador ao Sync têm finalidades distintas. Um login bem-sucedido não demonstra autorização para os dados do Sync. |

## O que a revisão 162.0.2 faz

- [FxAccountsCommon](../services/fxaccounts/FxAccountsCommon.sys.mjs) escolhe `OAUTH_CLIENT_ID` entre os identificadores de Firefox Desktop e Thunderbird. [FxAccountsOAuth](../services/fxaccounts/FxAccountsOAuth.sys.mjs) usa esse identificador no fluxo nativo. A constante `FX_OAUTH_CLIENT_ID` identifica o cliente da Mozilla. O Dobra não recebeu um identificador nem autorização para reutilizá-lo.
- [FxAccountsConfig](../services/fxaccounts/FxAccountsConfig.sys.mjs) monta a entrada a partir de `identity.fxaccounts.remote.root`. [FxAccountsWebChannel](../services/fxaccounts/FxAccountsWebChannel.sys.mjs) vincula o canal de retorno nativo à origem do conteúdo configurada. O caminho examinado não define um callback web próprio do Dobra. Exigir confirmação de quaisquer origens, URIs de redirecionamento e regras de registro aplicáveis ao fork antes de configurar produção.
- Conservar os controles de origem, escopos, consentimento, revogação e recuo do cliente original. Não criar um serviço OAuth próprio ou substituir os destinos oficiais. Não transportar Espaços, notas ou Pontos pelo Sync. Abertura e retomada local continuam disponíveis.

## Critério de revisão

Distribuição registra o fundamento oficial datado, o cliente admitido e o retorno aplicável. Manutenção revisa o escopo para cada versão. Guardar aqui apenas uma referência pública ou um resumo autorizado. Sem conclusão explícita, manter **pendente**. Se as condições necessárias forem incompatíveis com o produto, registrar **incompativel** e suspender a promoção. Só **permitido**, com parecer revisado e válido para a base exata, satisfaz D02. Testes reais ainda exigem autorização específica e conta de laboratório. A publicação depende de toda a [matriz](VALIDACAO.md).

### Simulação local

```bash
python3 -B -m unittest discover -s dobra -p 'test_verificar_acesso.py'
python3 dobra/verificar_acesso.py "$(git rev-parse 'FIREFOX_162_0_2_RELEASE^{commit}')"
```

Em 22/12/2026, os cinco testes passaram em Debian 13.7 com Python 3.12. O segundo comando saiu com código 1 para a decisão pendente, sem operação de rede. O dia indicado em `rever_ate` já exige nova análise. A verificação local não concede acesso, não valida a autenticidade de um parecer e não implementa por si só um bloqueio no GitHub. D05 e D35 devem incorporar o resultado na preparação da distribuição e preservar a revisão humana em uma linha protegida.

## Consulta preparada para o mantenedor

Texto para revisão. Nenhuma mensagem foi enviada.

> We maintain Dobra, an independently branded desktop browser built from Firefox Release. We intend to keep the native, optional Mozilla account and Firefox Sync client, with no intermediary, no new relying-party service and no custom sign-in page. Local workspace metadata stays on device.
>
> May an independently distributed browser use the hosted Mozilla account and Sync services through this native client? Which client identity, permitted scopes, origins, redirects or WebChannel conditions apply to such a build? Do you require separate registration, a distribution agreement, approved wording, traffic limits or an authorized test environment? Please point us to the applicable policy and approval process for interoperability testing and public distribution.
