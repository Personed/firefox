# Dobra · requisitos do navegador desktop

![Dobra, marca e cores](dobra/marca/prancha.webp)

**Volte ao que importa.** · Escopo 1.0 · 21 de dezembro de 2026 · Planejado

[Projeto técnico](SDD.md) · [Identidade](dobra/marca/README.md) · [Plano](dobra/PLANO.md) · [Validação](dobra/VALIDACAO.md) · [Issue principal](https://github.com/Personed/firefox/issues/1)

## A experiência que queremos entregar

Quem interrompe uma revisão de código costuma deixar várias abas abertas para lembrar o que faltava. Amanhã é preciso descobrir quais páginas importavam, como se relacionavam e o que fazer em seguida. O Dobra guarda essas três respostas em um **Ponto**.

Uma pessoa abre a documentação e os resultados de um teste lado a lado, mantém uma terceira página de referência e escolhe **Marcar ponto**. Seleciona as três abas e escreve “Comparar o tempo da primeira carga com o cache vazio”. No dia seguinte, vê a nota na nova aba. Ao retomar, encontra a comparação, as referências e a próxima ação. Se duas páginas já estiverem abertas no Espaço, só a terceira precisa ser criada.

O primeiro público são pessoas que alternam entre projetos, pesquisa e leitura em um computador pessoal. O segundo é quem já usa Firefox no celular e precisa acessar os mesmos favoritos ou senhas no desktop. A primeira versão deve atender os dois públicos sem criar uma nova conta.

## Decisões de produto

| Tema | Decisão |
| --- | --- |
| Produto | Fork independente com marca, perfil e atualizações próprios. Aproveitar Gecko, controles nativos, extensões e recursos de segurança da base. |
| Plataformas alvo | Windows 11 x64, Linux x64 e macOS arm64 e x64 se suportado pela base selecionada. Registrar versões exatas e requisitos em D01. Nenhum alvo é anunciado antes da homologação. |
| Idiomas | pt-BR e en-US desde a primeira execução. Preservar a capacidade de localização da base. |
| Conta | A única integração de identidade do navegador é a Conta Mozilla. Entrar é opcional e o navegador funciona sem conta. |
| Nuvem | Firefox Sync fornecido pela Mozilla, com consentimento e categorias da base. Sem VPS, serviço de conta, banco remoto, relay ou proxy operado pelo projeto. |
| Infraestrutura | Build local ou CI e distribuição de arquivos estáticos assinados. Nenhuma API própria necessária para navegar, entrar, sincronizar ou restaurar. |
| Modelo de dados | Organização exclusiva do Dobra local ao perfil e ao dispositivo. O usuário deve conseguir apagar esses dados sem apagar os favoritos. |

**Acesso aos serviços é uma dependência externa.** A licença do código não é uma garantia de acesso ao serviço hospedado. Confirmar aplicabilidade dos termos, condições de cliente e configuração de produção em [D02](https://github.com/Personed/firefox/issues/3). Se houver impedimento, manter desenvolvimento local e bloquear o lançamento que depende desse acesso. Preservar o uso offline e informar a situação sem simular sucesso. Nenhuma alternativa com servidor próprio entra automaticamente no produto.

## Diferenciais que trabalham juntos

1. **Espaços** dão nomes a janelas normais. Mudar de projeto traz a janela correta para a frente e conserva as abas. Um Espaço compartilha cookies e histórico com os demais do mesmo perfil. Para contas independentes, usar perfis ou containers nativos conforme a necessidade.
2. **Dupla** organiza duas abas do mesmo Espaço lado a lado com o mecanismo de divisão existente quando disponível. A diferença aparece na retomada, que lembra o par e a página ativa.
3. **Ponto de retorno** reúne uma seleção deliberada de páginas, a ordem, o par e uma nota de próxima ação. É possível guardar sem fechar, rever, retomar e excluir. Não salva cópia do conteúdo, login, rascunho ou posição interna de uma aplicação web.
4. **Ir para** encontra uma aba, um Espaço ou um Ponto pelo nome. A primeira opção é focar o que já existe. A pesquisa fica em memória. Não envia a consulta ao buscador.
5. **Continuidade com Firefox** permite seguir usando o Firefox oficial no celular. O formato proprietário de um projeto não é necessário para acessar favoritos, logins e abas nas categorias compatíveis.

## O que fica onde

| Dado | Neste perfil | Em outro dispositivo |
| --- | --- | --- |
| Senhas e nomes de usuário de sites | Gerenciador nativo, inclusive sem conta | Somente com conta, Sync e categoria de senhas ativos e compatíveis |
| Favoritos, histórico e abas abertas | Recursos nativos | Categorias escolhidas e suportadas pelo cliente de destino |
| Extensões e preferências compatíveis | Conforme plataforma e política | Apenas onde a base oferecer essas categorias, em especial desktop |
| Endereços e pagamentos | Conforme plataforma e região | Não prometer disponibilidade universal. Não usar dados financeiros reais nos testes |
| Nome de Espaço, nota, seleção e ordem guardadas, par de retomada | Armazenamento local do Dobra | Não publicar em coleções, preferências, favoritos ou extensões do Sync |
| Janela privativa | Sem registro próprio de Espaço ou Ponto | Não entra em Pontos ou abas sincronizadas. Ações explícitas de favoritos e senhas seguem as regras da base |

Uma página reaberta volta a ser uma aba comum. Seu endereço e título podem aparecer em histórico ou abas sincronizadas. Explicar isso antes de guardar. Não inserir nota ou nome do Espaço no título da página, nome do dispositivo nem na URL. Sair da conta não significa apagar os Pontos. Uma pessoa que compartilha o computador deve usar perfis separados. A guia de privacidade oferece remoção local explícita.

## Requisitos verificáveis

| ID | Compromisso de 1.0 | Prova principal |
| --- | --- | --- |
| R01 | Instalar ao lado do Firefox e iniciar com perfil próprio sem alterar o padrão ou importar sem permissão. Base estável rastreável e independente. | D01, D03–D04, D34, D40 |
| R02 | Entrar no serviço oficial, acompanhar verificação, gerenciar dispositivos, desconectar, revogar e continuar sem conta. Nenhum formulário de credenciais próprio. | D02, D07–D08, D13, D18, D40 |
| R03 | Sem backend Dobra. Exibir onde os dados ficam, respeitar navegação privada, políticas e limpeza. Sem coleta própria de uso. | D06, D12, D28, D32 |
| R04 | Oferecer salvamento, geração, consulta, preenchimento, edição e exclusão nativos, com proteções locais preservadas. | D09–D10, D13 |
| R05 | Validar sincronização real nos dois sentidos, categorias desativadas, reconexão e separação de perfis. | D10–D11, D13 |
| R06 | Aplicar marca e temas próprios à instalação, navegação, nova aba, conta e ajuda. Seguir sistema, contraste e movimento reduzido. | D14–D15, D18–D20 |
| R07 | Preservar barra de endereço, identidade, permissões, downloads, extensões, atalhos e abas em duas orientações. | D16–D17, D19 |
| R08 | Criar e renomear Espaços, mudar de janela e mover abas sem duplicação ou cruzamento de perfis. | D21–D22, D33 |
| R09 | Marcar, revisar, recuperar e apagar Pontos locais. Repetir a retomada sem multiplicar abas ou substituir trabalho aberto. | D23–D24, D26, D28, D33 |
| R10 | Comparar páginas, restaurar a Dupla e encontrar o trabalho com teclado, sem índice remoto. | D25–D27, D33 |
| R11 | Cumprir os orçamentos de desempenho, teclado, legibilidade e localização nos sistemas anunciados. | D20, D29–D31 |
| R12 | Manter CI, cadeia de distribuição verificável, atualizações assinadas, código-fonte correspondente e processo de resposta. | D05, D29, D32, D34–D41 |

## Fluxos e limites

### Primeira execução

Exibir “Começar sem conta”, “Importar dados” e “Entrar na Conta Mozilla”. No caminho sem conta, ir para a nova aba em uma ação. Importar usa seleção por categoria, origem e confirmação. Se escolher entrar, explicar o possível encontro entre dados locais e remotos antes de sincronizar. Cancelamento não deve alterar a origem. Uma política corporativa deve desabilitar as opções correspondentes em todas as entradas.

### Guardar e retomar

- Mostrar páginas candidatas, motivo das exclusões, contador, nota opcional de até 240 caracteres e aviso “Só neste dispositivo”. Aceitar de 1 a 24 abas elegíveis e até 50 Pontos por perfil. Ao atingir o limite, oferecer gerenciamento, sem descarte automático.
- Aceitar somente páginas HTTP(S) normais de contexto padrão, sem credenciais, parâmetros ou fragmentos. Na 1.0, excluir páginas internas, privadas, em containers, arquivos e protocolos de extensão. O caminho pode conter informação sensível. Mostrar a seleção e permitir desmarcar cada item. Avisar que a nota não é cofre de senhas.
- Ao retomar, mostrar destino e quantidade. Não fechar, sobrescrever nem recarregar uma aba já aberta. Focar a primeira correspondência válida e abrir apenas as ausentes. Permitir nova tentativa das falhas. Preservar o Ponto até exclusão explícita ou política de limpeza.
- “Apagar Ponto” remove a seleção e a nota locais após confirmação. Não fechar páginas, apagar o histórico nem modificar favoritos no servidor. Se o usuário preferir nunca guardar histórico, desativar Pontos persistentes e respeitar a limpeza existente.
- Em tela estreita, exibir abas normais e preservar o par para retomar a divisão quando couber. Sem apoio nativo à divisão, tratar a lacuna antes de anunciar Dupla.

### Falhas compreensíveis

Distinguir “Sem conexão”, “Verificação pendente”, “Sincronização desativada” e “Entre de novo”. A hora de última sincronização só vem de conclusão confirmada. Não orientar exclusão de perfil como primeiro recurso. Diferenciar desligar uma categoria, sair da conta, apagar dados deste dispositivo e excluir a conta Mozilla. Não criar fluxo próprio de exclusão da conta.

## Sucesso e decisão de lançamento

| Evidência | Alvo de aceitação |
| --- | --- |
| Recuperação | 0 perda de trabalho aberto e 0 abas extras na segunda retomada da mesma seleção inalterada |
| Piloto | Ao menos 4 de 5 participantes retomam o conjunto sem ajuda em até 30 s. Ao menos 4 de 5 distinguem a nota local das abas sincronizadas |
| Compatibilidade | Todos os casos obrigatórios de conta e Sync aplicáveis aprovados no artefato assinado. Registrar cada direção separadamente |
| Desempenho | Frente à mesma revisão sem personalizações, mediana de partida até +10% e memória agregada até +8%. Troca local p95 até 150 ms e busca p95 até 100 ms conforme protocolo |
| Privacidade e segurança | 0 segredo ou metadado exclusivo detectado nas saídas testadas. Nenhum bloqueador de dados, identidade, permissões ou atualização aberto |
| Operação | Instalação, recuperação e atualização N−1 → N comprovadas. Fontes e assinaturas acessíveis sem depender de um serviço do projeto |

São metas futuras. O protocolo e o que constitui evidência estão em [Validação](dobra/VALIDACAO.md). Não instalar telemetria para medir o piloto.

## Fora de 1.0

Não criar outro motor, outro gerenciador de senhas, sistema de login genérico para sites, aplicativo móvel próprio, nuvem de Espaços, IA com acesso a páginas, feed publicitário ou sincronização oculta de metadados. Uma nova função que exija operação de servidores deve voltar à decisão de produto. Não prometer custo zero de certificação, CI ou assinatura.

## Referências para revalidar

- [Termos da Conta Mozilla](https://www.mozilla.org/en-US/about/legal/terms/services/) e [privacidade](https://www.mozilla.org/en-US/privacy/mozilla-accounts/).
- [Firefox Sync](https://support.mozilla.org/en-US/kb/sync), [escolhas por dispositivo](https://support.mozilla.org/en-US/kb/how-sync-choices-work-across-your-devices) e [proteção de senhas](https://support.mozilla.org/en-US/kb/how-firefox-securely-saves-passwords).
- [Política de distribuição](https://www.mozilla.org/en-US/foundation/trademarks/distribution-policy/) e [MPL 2.0](https://www.mozilla.org/en-US/MPL/2.0/).
