# Dobra · identidade visual

![Assinatura e paleta do Dobra](prancha.webp)

**Volte ao que importa.** O nome se lê DÓ-bra. É o gesto de dobrar o canto da página para lembrar de onde continuar. O nome do produto é Dobra. No desenho da assinatura ele aparece em minúsculas. Usar “navegador Dobra” quando o contexto exigir. O nome técnico proposto é `dobra`. A [pesquisa preliminar de D03](../IDENTIDADE.md) mantém nome e símbolo provisórios para desenvolvimento. Acompanhe a [revisão de marca e identificadores](https://github.com/Personed/firefox/issues/4).

## Sistema de marca

O lado esquerdo do D é uma folha dobrada em diagonal. A parte curva mantém a contraforma aberta em tamanhos pequenos. A assinatura usa letras vetoriais próprias, sem arquivo de fonte. Não remontar com texto digitado.

| Aplicação | Original | Regra |
| --- | --- | --- |
| Sobre fundo escuro | [Assinatura Mata](assinatura-mata.svg) · [Símbolo](simbolo-mata.svg) | Reservar a lima para a curva e para a ação principal. |
| Sobre fundo claro | [Assinatura Papel](assinatura-papel.svg) · [Símbolo](simbolo-papel.svg) | Manter curva em verde escuro e haste jade. |
| Impressão e contraste forçado | [Assinatura monocromática](assinatura-mono.svg) · [Símbolo](simbolo-mono.svg) | Cor única. Em alto contraste, usar a cor de texto do sistema via máscara. |
| Aplicativo | [Ícone](icone.svg) · [Óptico de 16 px](icone-16.svg) | Respeitar a máscara do sistema. A versão pequena elimina a face inferior. |
| Fundo da nova aba | [Vinco](vinco.webp) | Imagem local opcional, recorte proporcional. Alternativa lisa sem rede. |

A grade do símbolo tem 64 unidades e a assinatura ocupa 240 × 64. Reservar ao menos 12 unidades livres em todos os lados. Usar a assinatura a partir de 96 px e o símbolo isolado a partir de 20 px. Abaixo disso, usar a variante de 16 px. Não girar, distorcer ou cercar com outra moldura. Evitar texto sobre o encontro de planos da ilustração. Não combinar o símbolo com a marca do Firefox nem sugerir endosso.

Para distribuição, conferir PNG de 16 a 1024 px, ICO multiescala no Windows, ICNS no macOS e pacote de ícones do Linux. Validar contornos em 100%, 125%, 150% e 200%. Esses formatos são saídas futuras de D14. O vetor é a fonte de verdade. A ilustração Vinco foi gerada por IA para o projeto e convertida para WebP. Revisar a procedência e os termos dos ativos antes da distribuição.

## Cor e legibilidade

[Contrato de tokens](tokens.json) · sRGB. Por padrão, acompanhar o sistema. O nome do tema é uma preferência local. Cada ação mantém a mesma posição ao trocar de tema.

| Papel | Mata | Papel claro |
| --- | --- | --- |
| Fundo da janela | `#0C1C19` | `#F0F3EB` |
| Superfície | `#122723` | `#FAFCF7` |
| Painel elevado | `#1C332D` | `#FFFFFF` |
| Texto principal | `#F4F8EE` | `#102D27` |
| Texto secundário | `#AFC4BA` | `#455F55` |
| Ação e foco | `#D3FA72` | `#195740` |
| Texto sobre ação | `#132417` | `#F4F8EE` |
| Controle essencial | `#75978A` | `#567667` |
| Seleção | `#29483C` | `#D6EBCF` |
| Erro | `#FFA49C` | `#A02627` |

O pior contraste teórico de texto principal é 9,35∶1 em Mata e 11,67∶1 em Papel nas cinco superfícies opacas do contrato. Para texto secundário, 5,48∶1 e 5,51∶1. A ação primária tem 13,69∶1 e 7,87∶1. Repetir a medição na interface compilada, principalmente em transparência. Para texto normal exigir 4,5∶1 e para contorno essencial ou indicador 3∶1. Reservar `hairline` para decoração. Não usar a lima como texto sobre branco. Combinar cor com forma, ícone ou rótulo.

## Forma, tipo e movimento

- Interface em `system-ui` com a fonte e o tamanho do usuário. Legendas 12/16, texto 14/20, título 20/26 e peça de divulgação 32/38 em CSS px. Peso 400 para leitura, 600 para seleção, 700 para título. Não carregar fontes externas.
- Grade de 4 px. Espaços internos de 8 e 12, entre seções de 16 e 24. Raios de 8 para controles, 12 para painéis e 16 para diálogos. Ícones lineares de 16 ou 20 px, traço de 1,6 px a 20, terminais arredondados. Usar os equivalentes nativos para ações de plataforma.
- Barra de 48 px, lateral de 248 px, trilho de 56 e linha de aba de 36. Alvo mínimo de 32 × 32 e 44 × 44 em toque. Abaixo de 960 px, recolher a lateral se necessário. Abaixo de 720, usar painel sobreposto e suspender Dupla quando não couber. Sempre permitir voltar às abas horizontais. Inverter a ordem lógica em RTL.
- Transições de 100 ms para apontar, 160 ms para painel e 200 ms para mudança de layout. Usar desaceleração `cubic-bezier(.2,0,0,1)`, preferindo opacidade e transformação. Não mover o alvo do ponteiro durante clique. Com movimento reduzido, aplicar o estado final imediatamente. Sem animação contínua decorativa.
- Foco de teclado com anel de 2 px e afastamento de 2. Seleção com ícone e superfície. Botão pressionado perde a elevação. Ação indisponível mantém rótulo legível e explicação. Alto contraste usa cores do sistema, fundo liso e bordas visíveis. Em erro, manter entrada e foco. Em carregamento, anunciar a tarefa uma vez.

## Padrões e voz

| Superfície | Comportamento |
| --- | --- |
| Janela | Controles do SO, endereço e permissões em posições estáveis. Nenhum painel simula a identidade de um site. |
| Lateral | Seletor de Espaço, busca local, abas, Pontos e acesso à Conta Mozilla. Não repetir o nome do produto em todo cabeçalho. |
| Nova aba | Busca, último Ponto escolhido e ação “Retomar”. Sem Ponto, omitir o bloco. Papel de parede só na página. |
| Ponto | Listar páginas elegíveis, motivo de exclusão, nota opcional, aviso local, “Cancelar” e “Guardar”. |
| Dupla | Destacar o painel ativo com borda e nome. Permitir inverter e separar sem fechar abas. |
| Conta | “Entrar na Conta Mozilla” abre o fluxo oficial. Estado nativo, última conclusão confirmada e ação recuperável. Sem campos de senha próprios. |

Escrever como uma ferramenta de trabalho. Frases curtas, verbos específicos e resultados observáveis. Exemplos de mensagens finais em pt-BR e en-US.

| Situação | pt-BR | en-US |
| --- | --- | --- |
| Guardado | Ponto guardado neste dispositivo. | Saved on this device. |
| Sem rede | Sem conexão. Suas alterações estão neste dispositivo. | Offline. Your changes are on this device. |
| Parcial | Duas páginas não abriram. Tentar novamente. | Two pages did not open. Try again. |
| Conta | Entre de novo para continuar a sincronização. | Sign in again to resume syncing. |
| Limpeza | Apagar este Ponto também remove a nota. | Deleting this saved point also removes its note. |

A flexão de quantidades usa Fluent. A mensagem de desconexão deve seguir o comportamento real da versão de base.

## Estudos de interface

![Nova aba e Ponto local no tema Mata](mata.webp)

![Dupla com duas páginas no tema Papel](papel.webp)

Estudos de desenho com conteúdo fictício. A aparência final depende das medidas nativas de cada sistema. A implementação e os testes de acessibilidade estão nos marcos [M2](https://github.com/Personed/firefox/milestone/3) e [M4](https://github.com/Personed/firefox/milestone/5).
