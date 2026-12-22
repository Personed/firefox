# Dobra 1.0 · ordem de execução

[Acompanhamento ao vivo em #1](https://github.com/Personed/firefox/issues/1) · [Marcos](https://github.com/Personed/firefox/milestones) · [Requisitos](../PRD.md) · [Validação](VALIDACAO.md)

A numeração D identifica tarefas e a numeração R identifica requisitos. **P0** protege viabilidade, integridade ou distribuição. **P1** completa o escopo da primeira versão. Ambas são obrigatórias. As dependências indicam entregas anteriores necessárias para concluir uma tarefa. Um protótipo isolado pode começar mais cedo. O estado atual de execução fica no GitHub.

## Como iniciar

- A [base de desenvolvimento](BASE.md) registra a tag, a linha de integração e o ensaio de atualização de D01.
- Engenharia de plataforma começa por D01 e avança em D04, D05 e D06. Manter uma base sem personalizações para comparação.
- A pessoa responsável pela distribuição verifica os serviços em D02 e a marca em D03. Falta de resposta sobre acesso mantém o envio real pendente. Trabalho local pode seguir.
- Assim que existir build própria, dividir a execução em interface, serviços e dados locais. Assinatura e recuperação começam em D35 antes da candidata.
- Tomar a decisão de beta em D34, de candidata em D40 e de publicação em D41. Reabrir uma tarefa se a evidência perder validade com a mudança da base.

## [M0 · Base e viabilidade](https://github.com/Personed/firefox/milestone/1)

Produzir uma compilação isolada e uma decisão documentada sobre marca, distribuição e uso dos serviços oficiais.

O [inventário de conexões de D06](CONEXOES.md) distingue a configuração estática da medição de rede e registra os critérios de privacidade.

| Tarefa | Prioridade | Requisito | Depende de |
| --- | --- | --- | --- |
| [D01 · Fixar a base estável e ensaiar uma atualização da Mozilla](https://github.com/Personed/firefox/issues/2) | P0 | R01 | Início |
| [D02 · Confirmar as condições para manter Conta Mozilla e Sync oficiais](https://github.com/Personed/firefox/issues/3) | P0 | R02 | Início |
| [D03 · Verificar nome, licenças e identidade de distribuição](https://github.com/Personed/firefox/issues/4) | P0 | R01 | Início |
| [D04 · Compilar uma versão de desenvolvimento isolada do Firefox](https://github.com/Personed/firefox/issues/5) | P0 | R01 | D01 |
| [D05 · Montar CI do fork sem depender da infraestrutura de lançamento da Mozilla](https://github.com/Personed/firefox/issues/6) | P0 | R12 | D04 |
| [D06 · Inventariar conexões externas e retirar dependências de serviços próprios](https://github.com/Personed/firefox/issues/7) | P0 | R03 | D01 |

## [M1 · Conta Mozilla e Firefox Sync](https://github.com/Personed/firefox/milestone/2)

Demonstrar interoperabilidade real com Firefox, inclusive senhas sintéticas, sem servidor intermediário.

| Tarefa | Prioridade | Requisito | Depende de |
| --- | --- | --- | --- |
| [D07 · Preservar o cliente nativo e criar testes isolados de Conta Mozilla](https://github.com/Personed/firefox/issues/8) | P0 | R02 | D04, D06 |
| [D08 · Expor os estados da conta, preferências e desconexão](https://github.com/Personed/firefox/issues/9) | P0 | R02 | D07 |
| [D09 · Manter o gerenciador de senhas local e o preenchimento nativo](https://github.com/Personed/firefox/issues/10) | P0 | R04 | D04 |
| [D10 · Cobrir os mecanismos de Sync e a escolha de categorias](https://github.com/Personed/firefox/issues/11) | P0 | R05 | D07, D09 |
| [D11 · Validar falhas de rede, revogação e retomada do Sync](https://github.com/Personed/firefox/issues/12) | P0 | R05 | D08, D10 |
| [D12 · Proteger sessões privadas, políticas e diagnósticos](https://github.com/Personed/firefox/issues/13) | P0 | R03 | D08, D10 |
| [D13 · Provar a interoperabilidade real entre Dobra e Firefox](https://github.com/Personed/firefox/issues/14) | P0 | R02 R04 R05 | D02, D11, D12 |

## [M2 · Identidade e navegação](https://github.com/Personed/firefox/milestone/3)

Aplicar a identidade em uma janela acessível e preservar a segurança dos controles nativos.

| Tarefa | Prioridade | Requisito | Depende de |
| --- | --- | --- | --- |
| [D14 · Aplicar a marca Dobra e os ícones de cada plataforma](https://github.com/Personed/firefox/issues/15) | P0 | R06 | D03, D04 |
| [D15 · Implementar os temas Mata e Papel com tokens semânticos](https://github.com/Personed/firefox/issues/16) | P1 | R06 | D14 |
| [D16 · Integrar a barra lateral e as abas horizontais e verticais](https://github.com/Personed/firefox/issues/17) | P1 | R07 | D15 |
| [D17 · Preservar a barra de endereço, identidade do site e permissões](https://github.com/Personed/firefox/issues/18) | P0 | R07 | D15 |
| [D18 · Criar a primeira execução e a migração sem conta obrigatória](https://github.com/Personed/firefox/issues/19) | P1 | R02 R06 | D08, D14, D15 |
| [D19 · Entregar a nova aba local e as preferências de aparência](https://github.com/Personed/firefox/issues/20) | P1 | R06 R07 | D15, D17 |
| [D20 · Localizar a interface e consolidar a operação por teclado](https://github.com/Personed/firefox/issues/21) | P1 | R06 R11 | D16, D17, D18, D19 |

## [M3 · Espaços e retomada](https://github.com/Personed/firefox/milestone/4)

Provar que retomar um trabalho não duplica abas nem envia notas ao Sync.

| Tarefa | Prioridade | Requisito | Depende de |
| --- | --- | --- | --- |
| [D21 · Definir Espaços locais sobre janelas normais do Firefox](https://github.com/Personed/firefox/issues/22) | P0 | R08 | D04, D12 |
| [D22 · Construir o seletor de Espaços e a movimentação de abas](https://github.com/Personed/firefox/issues/23) | P1 | R08 | D16, D21 |
| [D23 · Implementar o armazenamento local e versionado dos Pontos](https://github.com/Personed/firefox/issues/24) | P0 | R09 | D21 |
| [D24 · Permitir marcar um Ponto com a próxima ação](https://github.com/Personed/firefox/issues/25) | P1 | R09 | D22, D23 |
| [D25 · Integrar a visualização em Dupla à seleção de abas](https://github.com/Personed/firefox/issues/26) | P1 | R10 | D16, D21 |
| [D26 · Restaurar um Ponto sem perder trabalho em andamento](https://github.com/Personed/firefox/issues/27) | P0 | R09 R10 | D19, D24, D25 |
| [D27 · Oferecer busca local por abas, Espaços e Pontos](https://github.com/Personed/firefox/issues/28) | P1 | R10 | D22, D26 |
| [D28 · Provar o limite entre dados do Dobra e dados do Sync](https://github.com/Personed/firefox/issues/29) | P0 | R03 R09 | D10, D23, D26, D27 |

## [M4 · Beta e qualidade](https://github.com/Personed/firefox/milestone/5)

Qualificar a beta nos alvos declarados, repetir os testes depois de atualizar a base e conduzir um piloto humano.

| Tarefa | Prioridade | Requisito | Depende de |
| --- | --- | --- | --- |
| [D29 · Automatizar o percurso completo em cada plataforma](https://github.com/Personed/firefox/issues/30) | P0 | R11 R12 | D05, D20, D28 |
| [D30 · Medir custo de memória, inicialização e troca de tarefa](https://github.com/Personed/firefox/issues/31) | P0 | R11 | D05, D27 |
| [D31 · Auditar acessibilidade e consistência visual ponta a ponta](https://github.com/Personed/firefox/issues/32) | P1 | R11 | D20, D27 |
| [D32 · Revisar privacidade, permissões e cadeia de fornecimento](https://github.com/Personed/firefox/issues/33) | P0 | R03 R12 | D06, D14, D28 |
| [D33 · Conduzir piloto de retomada com dados de exemplo](https://github.com/Personed/firefox/issues/34) | P1 | R08 R09 R10 | D29, D30, D31, D32 |
| [D34 · Qualificar a beta após incorporar uma nova revisão estável](https://github.com/Personed/firefox/issues/35) | P0 | R01 R02 R12 | D13, D29, D30, D31, D32, D33 |

## [M5 · Distribuição e operação](https://github.com/Personed/firefox/milestone/6)

Distribuir os artefatos aprovados e acompanhar pelo menos uma atualização estável.

| Tarefa | Prioridade | Requisito | Depende de |
| --- | --- | --- | --- |
| [D35 · Definir assinatura, procedência e hospedagem estática](https://github.com/Personed/firefox/issues/36) | P0 | R12 | D03, D05, D14 |
| [D36 · Empacotar para Windows, Linux e macOS com identidade independente](https://github.com/Personed/firefox/issues/37) | P0 | R12 | D35 |
| [D37 · Implementar a verificação de atualização sem servidor próprio](https://github.com/Personed/firefox/issues/38) | P0 | R12 | D35 |
| [D38 · Ensaiar atualização N−1 para N, falhas e recuperação](https://github.com/Personed/firefox/issues/39) | P0 | R12 | D13, D36, D37 |
| [D39 · Estabelecer a rotina de segurança e resposta a incidentes](https://github.com/Personed/firefox/issues/40) | P0 | R12 | D02, D06, D35 |
| [D40 · Homologar a candidata assinada com a matriz final](https://github.com/Personed/firefox/issues/41) | P0 | R01 R02 R12 | D34, D38, D39 |
| [D41 · Publicar a versão 1.0 autorizada e acompanhar a primeira atualização](https://github.com/Personed/firefox/issues/42) | P0 | R12 | D40 |

## Fechamento

Anexar evidências à issue conforme o [modelo](VALIDACAO.md). Cada correção de regressão inclui teste que falha antes e passa depois. A pessoa que revisa confirma o escopo, o risco, a forma de reversão e o resultado observável. Uma exceção precisa de justificativa, prazo, responsável por função e revisão de escopo. Não aceitar exceção que elimine a Conta Mozilla, o Sync, a proteção das senhas ou a exigência de operar sem VPS.
