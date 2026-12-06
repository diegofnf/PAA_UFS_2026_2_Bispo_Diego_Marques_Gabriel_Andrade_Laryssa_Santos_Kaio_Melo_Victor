# Roteiro de fala — Etapa 5 (Victor César Santos de Melo)

**Deck:** `PAA — Apresentação AV2 — Etapa 5 (Victor Melo).pptx` (o roteiro também está nas anotações de cada slide).
**Fala:** 579 palavras se você passar por todos os slides (cerca de 3min45). Na **versão enxuta** — slides 1, 2, 4, 5 e 7 — são 487 palavras, uns 3 minutos.
**Deck do grupo:** o divisor é o slide 19; os seus slides entram como imagem nos slides 20 a 24, e **este novo slide de limitações entra depois do 24, como slide 25**.
**Tom:** conversa, não leitura. As frases abaixo já estão curtas de propósito; fale olhando para a plateia, não para o slide.

| Slide | Tema | Alvo |
|---|---|---:|
| 1 | Divisor com o nome | 12 s |
| 2 | Do orçamento da mochila ao orçamento do prompt | 45 s |
| 3 | Montar o contexto com evidências e fontes (opcional na versão enxuta) | 30 s |
| 4 | Prompt, overhead e o preço da otimalidade | 35 s |
| 5 | Complexidade: Θ(NW) contra Θ(N log N) | 32 s |
| 6 | (reserva) Por que reservar: estouro e latência | 25 s |
| **7** | **Limitações e ameaças à validade — fecha a sua fala** | **45 s** |

---

## Slide 1 — Divisor

> Oi, gente. Eu sou o Victor, e fiquei com a última parte: pegar os 75 trechos ranqueados e virar isso num prompt que caiba na janela do modelo. O foco é quanto isso custa.

*Não pare aqui: já comece a andar para o próximo slide enquanto fala.*

---

## Slide 2 — Do orçamento da mochila ao orçamento do prompt

> Aí, até esse ponto, o nosso grupo já tinha ordenado os trechos e cortado os mais relevantes. Só que a janela do modelo é fixa: de 8 mil e pouco tokens, quase 200 vão embora com as instruções, 512 ficam para a resposta e mais 64 de folga. Sobram uns 7.400 para os trechos.
>
> Então escolher trecho não é só ordenar: cada pedaço tem custo em token e valor de relevância, e eu quero o conjunto que rende mais sem estourar. Isso é uma mochila 0/1 — o trecho entra inteiro ou não entra.
>
> E tem um caso concreto: dos 75 candidatos, um único trecho já não cabe no menor orçamento. Ou seja, o guloso às vezes para com espaço sobrando.
>
> Por isso eu comparo o guloso, que é barato, com a programação dinâmica, que é ótima e custa bem mais.

**Apontar:** a fórmula branca no bloco escuro e depois os dois números grandes embaixo.

---

## Slide 3 — Montar o contexto com evidências e fontes

> Depois de escolher vem a montagem — e montar não é sair colando texto. Cada trecho entra com um cabeçalho dizendo de onde veio, qual a página e qual o score, para o modelo poder citar e a gente conferir depois. Eu tiro as duplicatas antes de contar token e reconto tudo com o tokenizer do modelo, para saber o tamanho real do prompt.
>
> Esse passo é barato: de 1 a 32 milissegundos e menos de meio mega. O que pesa é o resto — tokenizar o prompt inteiro e a inferência.

**Apontar:** os três cartões (selecionar → montar → validar) e depois a faixa de números.

---

## Slide 4 — Prompt, overhead e o preço da otimalidade

> E o que o orçamento maior compra? De 512 para 4 mil tokens, o prompt vai de 600 para mais de 4 mil e a relevância quase sextuplica. Mas o overhead cresce junto: mais trecho, mais cabeçalho. Ele triplica.
>
> No maior orçamento a dinâmica ganha: 60,31 contra 57,59. Parece pouco, e é — 4,7%. Em troca, gasta 318 tokens a mais, e por mil tokens de prompt o guloso ainda entrega mais relevância.
>
> Ou seja: a ótima ganha em valor, não em eficiência. E no gráfico as curvas andam coladas até 2 mil tokens; só se abrem em 4 mil.

**Apontar:** a linha verde da PD na tabela e, no gráfico, o ponto onde as curvas se abrem.

**Se o tempo apertar, diga só:** "ótimo em valor não é custo-efetivo".

---

## Slide 5 — Complexidade: Θ(NW) contra Θ(N log N)

> E por que não usar só a ótima? Complexidade. O guloso é dominado pela ordenação, N log N, com memória linear. A dinâmica preenche uma tabela de N por W — N vezes W de tempo e de espaço — e reconstrói em N.
>
> A pegadinha é que isso é pseudo-polinomial: o W entra como valor, não como tamanho da entrada. Quatro mil e noventa e seis cabe em 12 bits, mas a tabela tem mais de 4 mil colunas. Na prática, 58,94 milissegundos contra 0,06 — quase 900 vezes mais lento por 4,7% de relevância.
>
> Então os dois fazem sentido. Depende do tempo que você tem.

**Emenda para quem vem depois:** "com o contexto montado e o custo mapeado, a gente passa para a próxima etapa."

---

## Slide 6 — Reserva (só se perguntarem)

> Esse é reserva, caso alguém queira puxar o assunto.
>
> A reserva de 512 tokens para a resposta não é preciosismo: sem ela, 28 das 80 execuções estouraram a janela. E quem manda na latência é o decode — 8,5 dos quase 11 segundos. Seleção e montagem juntas não chegam a 32 milissegundos; o gargalo nunca está na seleção.

*No deck do grupo ele já está inserido como slide 24. Se você passar por ele, use só a segunda frase e siga.*

---

## Slide 7 — Limitações e ameaças à validade (fecha a sua fala)

> E para fechar, o que a gente não conseguiu provar. São três frentes.
>
> Escopo: é uma consulta, um corpus, uma escala — então não generaliza. Medição: o BM25 mede relevância lexical, não qualidade, e a resposta do modelo a gente não avaliou, porque não tinha credencial. E implementação: o tokenizer é fixo, o template real de chat não foi medido, e a memória que medimos é só a do Python.
>
> Duas delas aparecem nos números: em 28 de 80 execuções o contexto estourou a janela, e a latência é estimada, não medida. Nada disso está escondido: está na §15 do relatório e no `CONTEXTO_LLM.md` §11 do repositório.

**Apontar:** os seis cartões (escopo, medição, tokenização, contexto, desempenho, ordem) e, no fecho, a faixa de baixo.

**Se o professor insistir em "qual é a maior limitação", responda:** "não medimos a qualidade da resposta do modelo. Só medimos o custo e a cobertura do contexto; sem credencial de LLM, fidelidade e utilidade ficaram fora."

---

## Como soar natural (e não decorado)

- **Não leia o slide.** Cada frase do roteiro já diz o que está na tela em outras palavras — se você ler a tela, fica redundante.
- **Respire nas quebras de parágrafo.** Cada bloco é uma ideia; uma pausa curta entre eles vale mais que qualquer conectivo.
- **Números redondos na fala, exatos na tela.** Falar "quase 900 vezes" e "60,31 contra 57,59" é natural; falar "58,94 milissegundos" no meio de uma frase atrapalha. Se quiser, diga "uns 59 milissegundos".
- **Use "a gente" e "eu".** O que é seu, você diz na primeira pessoa; o que é coletivo, "nosso grupo".
- **Se travar, olhe o título do slide.** Ele é o resumo da sua fala; dá para reconstruir o resto a partir dele.
- **Deixe o slide 5 por último no ensaio.** É o mais denso; se o tempo estourar, corte o slide 3 (montagem), não o 4 nem o 5.

---

## Perguntas prováveis

| Pergunta | Resposta em tom de conversa |
|---|---|
| Por que não usar só a PD, que é ótima? | Porque até 2 mil tokens ela empata com o guloso, e em 4 mil custa quase 900 vezes mais tempo por 4,7% de relevância. Não compensa sempre. |
| Por que não dividir o chunk no meio? | Porque o trecho perde sentido e a citação quebra. A mochila 0/1 é o modelo certo: entra inteiro ou não entra. |
| Se a PD é polinomial, o problema é fácil? | Não, é pseudo-polinomial. O custo depende do valor do W, não do tamanho da entrada — dobrar a janela dobra a tabela. |
| E se o contexto não couber? | A versão ajustada descarta o que não cabe e avisa que estourou. A versão integral estourou em 28 de 80 execuções. |
| Vocês mediram a qualidade da resposta do modelo? | Não. Sem credencial de LLM, medimos proxies: cobertura dos termos, documentos distintos, redundância de 5-gramas e relevância por mil tokens. Está nas limitações. |
| De onde vem o w_i? | Da tokenização real de cada chunk com tiktoken. São 74.055 tokens somados, e nenhum chunk ficou com custo zero. |

---

## Antes de apresentar

1. Abrir o deck e conferir se a fonte aparece igual à da AV1 (a Inter vai embutida no arquivo).
2. Ligar o modo apresentador: o roteiro está nas anotações.
3. Testar no projetor — o deck é 16:9 (25,4 × 14,29 cm).
4. Ensaiar uma vez em voz alta cronometrando; se passar de 3min20, pule o slide 3 (ele já está no deck do grupo, só não gaste fala nele).
5. **Inserir o slide 7 no deck on-line:** abrir o `png_slides\slide7_limitacoes_1200.png` e colar depois do slide 24 (os seus outros slides entraram como imagem, então este entra do mesmo jeito).
6. Fechar a fala no slide de limitações, não no de resultados: é ele que responde ao que o professor cobrou.
