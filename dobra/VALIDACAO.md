# Dobra · protocolo de validação

[Plano](PLANO.md) · [PRD](../PRD.md) · [SDD](../SDD.md) · [Painel de entrega](https://github.com/Personed/firefox/issues/1)

**Estado inicial de todos os casos** — não executado. Este arquivo é o roteiro. Os resultados pertencem à issue e ao artefato examinado. Uma prévia visual ou um teste com servidor simulado não comprova acesso ao serviço da Mozilla.

## Ambientes e dados

1. Em D01, registrar revisão estável, compilador, otimizações e alvo. Criar uma build da mesma revisão sem o delta do fork para comparação. Matriz pretendida de Windows 11 x64, Linux x64 com Wayland e verificação de X11, macOS arm64 e Intel conforme suporte. Registrar edição, versão, idioma e arquitetura reais.
2. Usar perfis descartáveis distintos A (Dobra), B (Firefox desktop oficial), C (Firefox para Android), D (Firefox para iOS) e E (segundo perfil sem sessão). Manter a instalação pessoal intocada. O aplicativo móvel é um par de interoperabilidade. Não distribuir fork móvel na 1.0.
3. Em CI, bloquear tráfego real de contas e usar dublês locais. Executar os testes automatizados da base com fixtures sintéticas. Nenhum usuário, chave de assinatura ou credencial real em variáveis ou artefatos de CI.
4. Para interop real, exigir decisão positiva em [D02](https://github.com/Personed/firefox/issues/3), destino oficial, binário identificado, autorização de teste e conta de laboratório sob controle do testador. Login manual pelo cliente nativo. Não automatizar cadastro, carga ou tentativas em massa. Usar apenas domínios de teste autorizados e dados descartáveis.
5. Registrar somente versão, horário, direção, tipo de dado, resultado, contagem e duração. Ocultar email, dispositivo identificável, URLs reais, nota, senha, token, códigos, chaves, QR, cabeçalhos e identificadores de sessão. Nunca anexar perfil, HAR bruto ou arquivo de log completo. Encerrar sessões, revogar dispositivos de ensaio e limpar dados de teste com o responsável ao final.

## Conta, senhas e Sync

Rodar em D13 com o artefato de teste e repetir em D34, D38 e D40. D41 executa a verificação breve dos casos S01, S03 e S04 após instalação pública. Em cada sentido, criar um conjunto exclusivo, confirmar a sincronização de origem e observar o cliente de destino. Registrar a latência. Fazer no máximo uma sincronização manual adicional se permitida pelo cliente. Interromper diante de limitação do serviço e respeitar o recuo. Um resultado inconclusivo permanece pendente.

| Caso | Ações | Resultado exigido |
| --- | --- | --- |
| S01 | Abrir sem conta, entrar, cancelar e repetir. Concluir verificação adicional quando disponível. Verificar o dispositivo e as categorias no perfil A. | Login na origem oficial. Estado e nome do dispositivo honestos, sem promessa de sucesso antes de sincronizar. E continua desconectado. |
| S02 | Sem conta em E, salvar login fictício, editar, reiniciar, preencher na origem correta e excluir. Repetir com senha principal e cancelamento. | Todas as ações locais funcionam. Sem acesso do painel de Espaços ao segredo, sem preenchimento cruzado. |
| S03 | Ativar senhas nos pares. Criar login artificial em A, conferir preenchimento em B, alterar em B e conferir A. Criar um segundo em B, validar A, excluir e conferir a remoção. | Conteúdo conferido localmente sem revelá-lo na evidência. Registrar separadamente A→B, B→A e exclusão. Sem duplicatas. |
| S04 | Criar pasta e favorito em A, renomear em B, excluir em A. Abrir páginas sintéticas distintas em A e B e conferir histórico e abas remotas. | Favoritos convergem. Histórico e lista de abas seguem o comportamento documentado do cliente, sem exigir abertura automática da página. |
| S05 | Repetir senhas, favoritos, histórico e abas em A↔C e A↔D quando disponíveis. Em A↔B, testar uma preferência sincronizável e extensão assinada compatível. | Evidência por plataforma e direção. Identificar versão e indisponibilidade legítima. Não inferir sucesso em celular por teste em desktop. |
| S06 | Desligar uma categoria, conferir a seleção efetiva em cada dispositivo, criar registro novo, confirmar uma categoria de controle e religar. Editar offline, reiniciar e reconectar. | Nenhum registro novo da categoria desligada é enviado por aquele dispositivo. Alterações habilitadas convergem ao voltar. Dados remotos anteriores não precisam ser apagados. |
| S07 | Sair conservando dados em perfil descartável, entrar novamente, revogar por outro dispositivo e reiniciar. Em ensaio separado, testar limpeza explícita oferecida pelo cliente. | Dispositivo revogado não envia novos registros. Reautenticação e limpeza respeitam a opção escolhida. Sem deleção remota inesperada. |
| S08 | Criar sentinelas artificiais diferentes em Ponto, nome de Espaço e aba privativa. Retomar uma página pública e comparar B e E. Conferir classes de destino em D06. | Sentinelas ausentes em outros perfis, dispositivos, diagnósticos e campos de Sync. Apenas URL ou título nativos elegíveis podem aparecer. Sem backend Dobra. |

Online e offline não bastam para todas as falhas. Exercitar respostas 401, 429, 5xx e timeout apenas no simulador. Aferir ausência de retentativas agressivas, reautenticação e preservação local. Não provocar falhas no serviço real.

## Cenários do produto

| Caso | Procedimento | Aceite |
| --- | --- | --- |
| F01 | Instalar com Firefox existente, cancelar importação, abrir as duas aplicações e remover Dobra. | Sem mudança implícita de padrão, compartilhamento de perfil ou perda na instalação vizinha. |
| F02 | Abrir 3 Espaços com o mesmo nome em dois deles. Alternar abas verticais e horizontais, mover fixada e cancelar fechamento com formulário em andamento. | Foco correto, janela não recarregada e conteúdo preservado. |
| F03 | Marcar 3 páginas de teste, duas em Dupla, escrever nota e fechar uma. Retomar duas vezes com e sem restauração da sessão. | Primeira retomada cria somente a ausente. Segunda cria zero abas extras. Preservar o par e a página ativa quando disponíveis. |
| F04 | Exercitar nota com 240 e 241 grafemas, 24 e 25 abas, 50 e 51 Pontos, seleção vazia, POST, container, URL com consulta, arquivo, janela privada e limpeza. | Respeitar limites, explicar exclusões, não persistir conteúdo privado e não remover trabalho alheio. |
| F05 | Interromper gravação, simular disco cheio e versão de arquivo futura em cópia descartável. Recuperar falha parcial de rede. | Última versão válida preservada, não abrir entrada inválida e não sobrescrever esquema desconhecido. |
| F06 | Com teclado e leitor de tela, usar importação, permissões, busca, Ponto, Dupla e exclusão. Repetir em dois idiomas, RTL, 200%, movimento reduzido e contraste forçado. | Foco visível e restaurado, estado anunciado, nenhum rótulo essencial truncado. Conferir [WCAG 2.2](https://www.w3.org/TR/WCAG22/) em elementos aplicáveis. |
| F07 | Abrir PDF, mídia, painel de downloads, DevTools, extensão, containers e permissão de câmera num site de teste. Alterar o painel ativo da Dupla. | Origem inequívoca, permissão e comandos dirigidos ao site correto, sem regressão da referência. |
| F08 | Instalar N−1, passar para N em perfil sintético, tentar pacote parcial, expirado, de canal incorreto ou mais antigo em bancada. Exercitar suspensão da oferta. | Somente pacote elegível e verificado pode instalar. Estado e conta preservados. Recuperar com versão superior. |
| F09 | Inspecionar nova aba sem rede, com tema externo, política de organização, fundo liso e extensão que controla a página. | Sem carregamento de arte remota, sem contornar política ou extensão. Sem recomendações inventadas pelo Dobra. |

## P01 · orçamento de desempenho

- Registrar CPU, GPU, RAM, SO, energia, resolução, perfil e cache. Usar ao menos uma máquina de 16 GB. Comparar A e referência otimizada com ambiente idêntico e sem rede externa. Cenários de 1, 20 e 100 abas com conteúdo local fixo. Não comparar debug com release.
- Alternar a ordem A/B e B/A. Obter no mínimo 10 partidas frias com estado de cache documentado e 20 quentes por variante. Cronometrar do lançamento até a janela responder ao primeiro comando. Meta de mediana até 1,10 × referência por cenário.
- Medir memória agregada da árvore de processos após 120 s ociosos em cinco repetições, usando PSS no Linux, footprint no macOS e private working set no Windows. Registrar metodologia do SO e comparar somente no mesmo ambiente. Meta de mediana até 1,08 × referência. Acompanhar fechamento e 30 minutos de uso.
- Medir 100 trocas entre janelas já carregadas e 100 buscas no cenário de 100 abas, desde o evento até a primeira pintura correta. p95 por posição de teto de 0,95 × n. Metas de 150 e 100 ms respectivamente. Publicar p50, p95, amostra, dispersão e falhas. Lotes instáveis exigem investigação. Não excluir valores por serem lentos.

## U01 · piloto

Com autorização e consentimento, entregar cinco tarefas equivalentes a pelo menos cinco pessoas. Uma sessão válida requer escolher páginas, formar a Dupla, marcar a próxima ação, fazer uma segunda atividade e retomar depois de reinício. Medir desde a solicitação de retorno até a pessoa identificar o par e dizer a próxima ação. Pedir que explique o que veria no celular. Sem dicas na primeira tentativa. Registrar apenas tempo, sucesso, duplicação e entendimento por sessão anônima. Exigir 80% ou mais em cada métrica de sucesso e zero perda de trabalho. Não contar participantes simulados.

## Evidência e operação

```text
Caso / issue / data UTC / função responsável
Revisão Mozilla / revisão Dobra / hash do artefato / canal
SO e arquitetura / versão dos clientes / categoria e direção
Pré-condição / passos / esperado / observado / duração
Resultado = aprovado | falhou | bloqueado | não executado | inaplicável justificado
Evidência sanitizada / regressão relacionada / revalidação exigida
```

Aprovação da candidata requer cobertura aplicável completa, piloto, verificação de fontes, assinaturas, disponibilidade real da Conta Mozilla e Sync e zero falhas bloqueantes. “Inaplicável” exige justificativa da plataforma e revisão. Não serve para dispensar senhas, Conta Mozilla, Sync ou proteção de dados. Repetir casos afetados após qualquer troca de artefato.

Acompanhar releases de segurança da Mozilla diariamente. Meta inicial de triagem de correção crítica em até 24 h e candidato corrigido em até 48 h, com escalonamento imediato se houver impedimento. A pessoa de plataforma prepara o patch, distribuição verifica os pacotes e manutenção decide a publicação. Se a versão em circulação detectar indisponibilidade, preservar conteúdo local, informar o usuário e interromper promoção de binários afetados. Não coletar dados pessoais para acompanhamento. Reavaliar as metas após o ensaio de D39.
