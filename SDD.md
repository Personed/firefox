# Dobra · arquitetura do desktop

**Proposta para 1.0** · 21 de dezembro de 2026 · [Requisitos](PRD.md) · [Execução](dobra/PLANO.md) · [Protocolo de validação](dobra/VALIDACAO.md)

## Ponto de partida

O fork [Personed/firefox](https://github.com/Personed/firefox) partiu de [b5b8c8bc](https://github.com/Personed/firefox/commit/b5b8c8bc91218839a01908264908d0899c57e06a). A versão em [browser/config/version.txt](https://github.com/Personed/firefox/blob/b5b8c8bc91218839a01908264908d0899c57e06a/browser/config/version.txt) é **164.0a1**. A `main` permanece para exploração. [D01](dobra/BASE.md) fixa o Firefox Release **162.0.2** para a primeira compilação na linha `dobra/estavel`. Os nomes de módulos Dobra e os contratos a seguir são propostas. A árvore original permanece sem implementação desses módulos.

**Decisões permanentes.** Preservar Gecko, SpiderMonkey, isolamento, gerenciador de senhas, cliente de contas e motores do Sync. Usar a UI desktop existente. Nenhum processo auxiliar residente, WebView de login, serviço de IA, backend de autenticação, banco compartilhado, relay ou servidor próprio. Somente CI e hospedagem de artefatos estáticos no lado da distribuição.

## Fronteiras de responsabilidade

| Camada | Pontos de integração a conferir na revisão escolhida | Responsabilidade |
| --- | --- | --- |
| Produto | [branding](browser/branding/) e [guia de canais](browser/branding/docs/index.md) | Criar branding próprio, identificadores de SO, perfil, canal e preferências. Não ativar identidade de distribuição oficial. |
| Janela | [sidebar](browser/components/sidebar/), [tabbrowser](browser/components/tabbrowser/), [urlbar](browser/components/urlbar/) | Apresentação de Espaços, navegação nativa e Dupla. Manter identidade e permissões do site no chrome confiável. |
| Entrada | [extensão da nova aba](browser/extensions/newtab/), [componente da plataforma](browser/components/newtab/), [preferências](browser/components/preferences/) | Recursos empacotados e ações autorizadas pelo processo pai. Compatibilidade entre extensão e versão de plataforma. |
| Sessão | [SessionStore](browser/components/sessionstore/), [perfis](browser/components/profiles/), [importação](browser/components/migration/) | Autoridades sobre janelas, abas, grupos, par nativo, perfis, migração e recuperação após falha. |
| Identidade | [Conta Mozilla](services/fxaccounts/), [Sync](services/sync/), [motores](services/sync/docs/engines.md) e [abas remotas](browser/components/syncedtabs/) | Login, seleção, chaves, dispositivos, agendamento e resolução de conflitos ficam na base. |
| Senhas | [Password Manager](toolkit/components/passwordmgr/) | Exclusivo responsável por senhas de sites, políticas de preenchimento, proteção e prompts de acesso ao cofre. |
| Distribuição | [atualizador](toolkit/mozapps/update/) e empacotamento por plataforma | Separar pacotes Dobra dos canais Mozilla. Adotar pacotes completos assinados em origem estática. |

Minimizar o delta no motor. Confinar a lógica nova em `browser/components/dobra/` com módulo de inicialização tardia no processo pai, mensagens Fluent no namespace `dobra-`, testes ao lado do módulo e integração nos pontos de extensão existentes. A pasta de produto [dobra/](dobra/PLANO.md) desta revisão contém planejamento e design e não é compilada. Não editar temas compartilhados se o resultado puder ser obtido com tokens com escopo da janela.

## Conta Mozilla e Firefox Sync

1. O usuário aciona a entrada nativa por menu, primeira execução ou preferências. A política do perfil é consultada antes de abrir a ação. O Dobra não lê o formulário nem constrói uma sessão OAuth própria.
2. O cliente original descobre destinos, abre a página de conta, valida origem e retorno e administra a sessão. Não copiar credenciais privadas, reutilizar a identidade de distribuição de terceiros ou marcar um fork como build oficial. Validar o identificador de cliente e as condições de produção com a Mozilla em D02.
3. O painel observa apenas o estado permitido pela API nativa. A conta autenticada e a sincronização de dados são estados distintos. A seleção e o escopo de preferência por instalação ou dispositivo seguem a versão real de cada cliente.
4. O gerenciador de senhas continua funcional sem conta. O motor de senhas usa a implementação nativa de Sync quando habilitado. Manter os formatos, a criptografia ponta a ponta, os escopos, os limites, o backoff e a resolução de conflitos do protocolo. Nenhuma camada nova manipula chaves, tokens, senhas ou registros descriptografados.
5. Saída, revogação, troca de conta e expiração passam pelos comandos nativos. Invalidar a apresentação local e seus observadores quando o perfil ou a janela fecha. Não apagar o perfil ou o servidor para recuperar um erro. Não reaproveitar dados de exibição de outro perfil.

| Condição observada | Interface | Ação |
| --- | --- | --- |
| Política desativa contas | Gerenciado pela organização | Não oferecer atalho alternativo |
| Sem sessão | Entrar na Conta Mozilla | Abrir fluxo nativo mediante ação |
| Verificação incompleta | Verificação pendente | Retomar ou cancelar no fluxo oficial |
| Sessão sem categorias ativas | Sincronização desativada | Abrir preferências de categorias |
| Sincronização iniciada | Sincronizando | Evitar requisições simultâneas |
| Sucesso confirmado | Última sincronização com hora real | Permitir sincronização manual pelos controles nativos |
| Rede ausente ou falha temporária | Sem conexão ou serviço indisponível | Continuar localmente, aguardar o agendador |
| Autorização expirada ou revogada | Entre novamente | Solicitar reautenticação nativa sem repetição automática |

Não usar login bem-sucedido como evidência de Sync. Testes automáticos usam armazenamento local efêmero e substitutos dos serviços. Apenas D13, D34, D38, D40 e D41 executam ensaios controlados com o serviço real quando autorizados. Não incluir credenciais de conta em CI. Evidências de interop perdem validade ao mudar configuração, identidade ou base relevante.

**Decisão de acesso.** Consultar o [parecer de D02](dobra/SERVICOS.md). Registrar escopo, origem oficial, condições, data, documentação aplicável a forks e reavaliação por release. Se houver dúvida material, preparar consulta ao mantenedor antes de contato externo. Só uma decisão fundamentada de uso permitido libera o teste real e distribuição. Uma indisponibilidade em produção conserva o último estado válido e o uso local. Uma restrição permanente bloqueia a promoção ordinária enquanto se busca resolução com a Mozilla. Não mascarar falhas, contornar controles ou deixar usuários existentes sem correções urgentes. Avaliar correção de segurança emergencial separadamente com o mantenedor e avisos claros.

## Espaços como janelas

O módulo proposto `DobraWindows` mantém o mapa entre identificadores aleatórios do perfil e janelas normais. Não derivar o identificador da conta ou de um endereço. O registro vivo é efêmero. Uma janela tem no máximo um Espaço e cada Espaço possui no máximo uma janela viva por perfil. O título do Espaço é local, até 60 caracteres, não entra na página. Nomes repetidos são permitidos com desambiguação pelo seletor.

Ao restaurar a sessão, aguardar o fim da restauração nativa e reconciliar IDs. Para persistir um vínculo, qualificar em D28 qualquer uso de dados personalizados de janela no SessionStore, inclusive exclusão de backups remotos. Se essa garantia faltar, conservar o mapa apenas em memória, reconstituir pelo Ponto local e solicitar destino em caso ambíguo. Nunca alterar o formato global do estado de sessão para atender ao fork. Colisão de ID gera novo ID para a segunda janela. Popup, janela privada e perfil em migração não entram no registro.

Mover uma aba delega a operação ao tabbrowser. Conservar políticas, containers e prompts de descarte. Não interpretar ocultar uma janela como fechar suas abas. A Dupla opera sobre o par nativo e alterna a origem indicada conforme o foco. Quando um lado fecha, preservar o outro. Se a implementação estável não oferecer o mesmo recurso, protocolar a diferença antes de assumir suporte.

## Contrato dos Pontos

**Armazenamento proposto.** Arquivo local `dobra/points-v1.json` dentro do perfil ativo, com acesso restrito ao usuário, serialização assíncrona e troca atômica no mesmo volume. Não criar diretório em sessão privativa. O arquivo contém dados de navegação legíveis por quem tiver acesso ao perfil. Avisar que não é um local para segredos. Excluir de exportações remotas integradas ao navegador. Cópias do SO e sincronizadores externos de pastas estão fora do controle do aplicativo.

```json
{
  "schema": 1,
  "revision": 7,
  "points": [{
    "id": "4da1ce3b-8b8b-47aa-b06a-126495b3385a",
    "spaceId": "284537dc-6254-4a67-9bfe-c8b312ac73b1",
    "spaceName": "Oficina",
    "name": "Revisão de desempenho",
    "note": "Comparar a primeira carga com o cache vazio.",
    "savedAt": "2026-12-21T14:00:00Z",
    "pages": [
      {"url": "https://example.org/guia"},
      {"url": "https://example.org/medidas"}
    ],
    "active": 1,
    "pair": [0, 1]
  }]
}
```

- ID aleatório, nome de Ponto entre 1 e 80 grafemas, nota de 0 a 240 grafemas, máximo de 50 Pontos e 24 URLs únicas por Ponto. Limitar cada URL a 2.048 bytes UTF-8 e o conjunto a 4 MiB antes de interpretar. Recusar valor fora da faixa sem truncar. A ordem do vetor determina a ordem proposta. `active` é índice válido. `pair` é nulo ou dois índices válidos distintos. Não guardar título remoto, cookies, cabeçalhos, corpo, credenciais, HTML, estado de formulário, imagem ou histórico de navegação.
- Validar novamente no processo pai com o parser nativo ao listar, salvar e abrir. Apenas HTTP(S) em contexto padrão, sem credenciais, consulta ou fragmento, inclusive marcadores vazios. Excluir documentos de formulário enviados por POST, páginas internas, privadas, arquivos, URLs locais de máquina e contextos de extensão ou de container. Quando a elegibilidade for desconhecida, excluir com mensagem. Nunca remover componentes de uma URL para torná-la elegível. Mostrar o caminho antes da confirmação.
- Ações propostas de `DobraPoints` são `preview(window)`, `save(selection, revision)`, `list()`, `resume(id, destination)`, `remove(id, revision)` e `clear(revision)`. A interface passa IDs efêmeros ligados à janela e à revisão, não navegação arbitrária. Revalidar o documento de origem, o perfil, o principal autorizado e o contexto no processo pai. Nenhuma API exposta a sites.
- Uma fila de escrita por perfil serializa as mutações. Divergência de revisão devolve conflito e pede nova seleção. Validar a nova cópia antes de substituir. Falta de espaço preserva a anterior. Esquema futuro entra em leitura bloqueada, sem regravação. Arquivo corrompido não aciona navegação. Oferecer descarte somente após confirmação. Migração deve ser idempotente e limpar arquivos temporários. Apagar Pontos deve cobrir cópias auxiliares controladas pelo Dobra e evitar que tarefas pendentes restaurem dados eliminados.
- Não incluir `dobra.*` no conjunto de preferências sincronizadas. Não serializar Pontos em grupos compartilhados, instruções para outros dispositivos, favoritos nem storage de extensão. A política de limpeza de histórico deve permitir remover Pontos locais. Em modo “nunca lembrar”, inibir persistência antes de abrir o arquivo.

### Retomada sem duplicação

1. Obter o Ponto validado e confirmar destino. Aguardar o SessionStore. Adquirir uma operação única por perfil, Ponto e janela. Um segundo clique acompanha a mesma operação.
2. Indexar apenas abas candidatas por URL normalizada pelo parser, origem e contexto. Não remover barras finais arbitrariamente, combinar perfis nem confundir janelas privadas. Não ler conteúdo de páginas. Em duplicatas, preferir a primeira aba já aberta no Espaço e preservar as demais.
3. Associar cada entrada uma vez. Para as ausentes, criar aba comum por navegação nativa após a ação do usuário. Revalidar imediatamente antes de criar. Não sobrescrever abas existentes, restaurar POST ou contornar confirmação. Não mover itens fixados. Aplicar ordem às novas abas e preservar ordem do trabalho existente quando houver conflito.
4. Com duas correspondências válidas, pedir a Dupla nativa se os painéis estiverem disponíveis. Não desmontar uma Dupla alheia. Marcar resultados parciais. Restaurar foco e anunciar contagens. Reconhecer aba já aberta mesmo se a rede falhar. Registrar em memória o vínculo da tentativa para não repetir navegações durante redirecionamento.
5. Falha parcial mantém o Ponto e oferece nova tentativa só das ausentes. Descartar o vínculo ao trocar perfil ou navegar manualmente. Se uma página mudou de endereço desde a última sessão, não inferir equivalência entre origens. Pedir confirmação em caso ambíguo.

`DobraFinder` observa abertura, troca de nome e fechamento de abas. Só indexa títulos de abas normais e nomes de Espaços e Pontos do próprio perfil. Busca local em memória, comparação adequada ao idioma, preferência por correspondência exata, prefixo e uso recente naquela sessão. Limpar o texto ao fechar. Nenhuma busca em conteúdo, notas ou senhas.

## Modelo de risco e resposta

| Falha a evitar | Controle | Verificação |
| --- | --- | --- |
| Campo ou página confundidos com login oficial | Entrada nativa e origem validada, sem captura de credenciais | D07, D17, S01 |
| Nota chegando ao Sync ou registro de falha | Esquema fechado, saídas mínimas, nenhuma preferência de dados, sentinelas artificiais | D12, D28, S08 |
| Conteúdo web aciona restauração | Interface interna restrita, validação pelo pai, intenção explícita e IDs temporários | D23–D26, D32 |
| Perda de sessão por queda ou atualização | Gravação atômica, versão, reconciliação, nova tentativa seletiva | D23, D26, D38 |
| Serviços desativados em bloco prejudicam proteção | Inventário por finalidade, testes de proteção e política de dados | D06, D32 |
| Pacote de outro canal ou versão regressiva | Metadados e pacote verificados, editor próprio, rejeição antes de instalar | D35–D38 |
| Mudança no contrato externo | Revisão por versão, estado honesto, suspensão da distribuição ordinária | D02, D39 |

## Compilação, distribuição e manutenção

- Manter a referência Mozilla limpa em `upstream` e `origin` apontando para o fork. Trabalhar por issue, com commits pequenos para branding, integração e testes. Registrar tag, versão e SHA estáveis e revalidar as rotas desta especificação em D01. Nunca forçar a main para igualá-la ao upstream. Atualizar em branch temporária, revisar conflitos e comparar com a base limpa antes de integrar.
- O protótipo não altera o navegador. A produção usa os componentes da base e Fluent. Recursos exclusivos terão chaves locais de desativação para diagnóstico. Desativar organização deixa as janelas funcionais e os dados preservados. Não usar uma flag para desligar a Conta Mozilla ou o Sync como forma de passar na validação.
- CI de PR com permissão de leitura, sem segredos ou sessão Mozilla. Publicação isolada e protegida, com dependências e ferramentas fixadas. Testes rápidos em PR, completos na integração e na candidata, repetição real controlada à parte. Registrar arquitetura, parâmetros, custo e artefatos. Não habilitar cegamente fluxos herdados do upstream.
- Pacotes completos por plataforma em GitHub Releases. Canal estável consulta em HTTPS uma referência estática de metadados assinados. Planejar consulta na abertura se passaram 24 horas, com variação e recuo, além da ação manual. A validação usa bibliotecas consolidadas, raiz de confiança independente embutida, versão monotônica, produto, canal, SO, arquitetura, validade, tamanho, origem autorizada e hash do pacote. Não confiar em hash servido sozinho. Não apontar o cliente do protocolo de atualização Mozilla para um JSON incompatível. Em D35 decidir adaptador específico ou mecanismo nativo compatível para cada SO.
- Em instalação gerenciada pelo sistema, respeitar o gerenciador de pacotes. Nas demais, baixar após consentimento, validar o editor, instalar com confirmação e preservar perfil. Em falha, permanecer na versão instalada. Em incidente, interromper a oferta e distribuir correção de versão superior. Proibir downgrade silencioso de perfil, reaproveitamento de certificados do upstream ou autorização por simples sucesso do CI.
- Distribuir fontes correspondentes, inventário de dependências, licenças e instruções da build. Uma CDN do provedor e a infraestrutura da Mozilla seguem sendo serviços externos. Reavaliar limites de hospedagem, tráfego e custos de certificados e compilação em D35. Sem VPS para usuários, autenticação, sincronização, atualizações ou métricas.

## Questões que exigem evidência

A prova de elegibilidade, a versão de base, o suporte ao par nativo, as políticas de backup, as integrações opcionais e a cadeia de assinatura dependem de D01–D06 e D35. Uma decisão pendente não autoriza prometer compatibilidade. O documento [Validação](dobra/VALIDACAO.md) define quando uma implementação pode ser considerada homologada.
