# Roteiro de fala — Etapa 5 (Victor César Santos de Melo)

**Deck:** `PAA — Apresentação AV2 — Etapa 5 (Victor Melo).pptx`
**Tempo previsto:** 2 min 30 s a 2 min 50 s (410 palavras faladas) + slide reserva se houver pergunta.
**Padrão visual:** herdado da apresentação da AV1 (mesmo tema, 16:9, Inter embutida, cartões claros com faixa colorida, métricas em número grande, "Grupo 2" no rodapé).
**O roteiro abaixo está nas anotações do apresentador** de cada slide — abre com *Exibir > Anotações do Apresentador* durante a fala.

| Slide | Tema | Tempo | Acumulado |
|---|---|---:|---:|
| 1 | Divisor com o nome | 10 s | 0:10 |
| 2 | Do orçamento da mochila ao orçamento do prompt | 50 s | 1:00 |
| 3 | Montar o contexto com evidências e fontes | 35 s | 1:35 |
| 4 | Prompt, overhead e o preço da otimalidade | 45 s | 2:20 |
| 5 | Complexidade: Θ(NW) contra Θ(N log N) | 40 s | 3:00 |
| 6 | (reserva) Por que reservar: estouro e latência | 30 s | só se perguntarem |

---

## Slide 1 — Divisor

> Sou Victor Melo e minha parte fecha o pipeline: transformar os 75 candidatos já ordenados em um prompt que caiba na janela do modelo — e mostrar quanto isso custa.

*Dica: fale isso já andando para o próximo slide; não pare neste.*

---

## Slide 2 — Do orçamento da mochila ao orçamento do prompt

> Até aqui o grupo ordenou e cortou por relevância. Só que a janela do modelo é fixa: de 8 192 tokens, 190 vão para as instruções, 512 ficam reservados para a resposta e 64 de segurança. Sobram 7 426 para os trechos — então escolher trechos é uma mochila 0/1: cada chunk tem custo em tokens e valor BM25, e maximizamos o valor dentro do orçamento.
>
> São 75 candidatos, 74 055 tokens no total, e um único chunk de 513 já não cabe em 512. Por isso comparo dois selecionadores: o guloso por densidade, Θ(N log N), e a programação dinâmica, Θ(NW), que garante o ótimo.

**Apontar na tela:** a fórmula branca no bloco escuro (a subtração das reservas) e depois os dois números grandes embaixo (75 e 74 055).

---

## Slide 3 — Montar o contexto com evidências e fontes

> Escolhido o subconjunto, montar é mais do que concatenar: cada trecho entra com cabeçalho de fonte — arquivo, página e score — para o modelo poder citar; a deduplicação acontece antes de contar tokens; e o texto final é recontado com tiktoken e checado por 5-gramas. Se não couber, sinalizamos o estouro em vez de truncar.
>
> Custa de 1,17 a 31,89 milissegundos e no máximo 630 KB, e a dedupe economiza 57 tokens no orçamento de 4 096.

**Apontar na tela:** os três cartões (selecionar → montar → validar) e depois a faixa de métricas.

---

## Slide 4 — Prompt, overhead e o preço da otimalidade

> A tabela mostra o que o orçamento compra: de 512 para 4 096, o prompt vai de 607 a 4 394 tokens e a relevância de 9,6 a 57,6. Mas o overhead cresce junto, de 237 para 623 — mais trechos, mais cabeçalhos.
>
> No maior orçamento a PD é ótima: 11 trechos, 60,31 contra 57,59 do guloso, ganho de 4,7%. Só que gasta 318 tokens a mais, e a relevância por mil tokens cai de 13,11 para 12,80. Em valor a PD ganha; em custo-eficiência o guloso continua na frente. O gráfico mostra as curvas coincidindo até 2 048 e separando em 4 096.

**Apontar na tela:** a linha verde da PD na tabela e, no gráfico, o ponto onde as duas curvas se abrem.

**Frase de fechamento (se o tempo apertar, diga só ela):** "Ótimo em valor não é custo-efetivo."

---

## Slide 5 — Complexidade: Θ(NW) contra Θ(N log N)

> Em complexidade, o guloso é dominado pela ordenação, Θ(N log N), com memória linear. A PD preenche (N+1) por (W+1) estados em Θ(NW) de tempo e de espaço, e reconstrói em Θ(N).
>
> É pseudo-polinomial: W entra como valor, não como tamanho — 4 096 cabe em 12 bits, mas a tabela tem 4 097 colunas. São 311 mil estados; numa janela de 128 mil tokens, 9,7 milhões. Na prática: 58,94 milissegundos contra 0,06, cerca de 900 vezes mais lento por 2,73 de relevância. É esse trade-off que justifica manter os dois algoritmos.

**Apontar na tela:** o bloco "PSEUDO-POLINOMIAL" e depois os três números embaixo.

**Emenda para o próximo apresentador:** "Com o contexto montado e o custo mapeado, passo para a etapa seguinte."

---

## Slide 6 — Reserva (usar só se perguntarem)

> Se perguntarem por que reservar 512 tokens para a resposta: 28 das 80 execuções com estratégia integral estouraram a janela, e a menor janela que comporta a seleção completa é 2 048 para W de 1 024, 4 096 para 2 048 e 8 192 para 4 096. Reservar espaço é requisito de correção, não detalhe de implementação.
>
> E com prefill de 2 000 tokens por segundo e decode de 60, o decode de 512 tokens domina a latência: 8,5 segundos dos 10,9 totais. Seleção e montagem juntas não chegam a 32 milissegundos — o gargalo nunca está no algoritmo de seleção.

---

## Perguntas prováveis e respostas curtas

| Pergunta | Resposta |
|---|---|
| Por que não usar só a PD, que é ótima? | Porque em W ≤ 2 048 o guloso empata em relevância, e em 4 096 a PD custa ~900× mais tempo e ~1 700× mais memória por 4,7% de ganho. |
| Por que não fracionar chunks? | Um trecho cortado no meio perde sentido e quebra a citação da fonte; a mochila 0/1 é o modelo correto. |
| A PD é polinomial, então o problema é fácil? | Não: é pseudo-polinomial. O custo depende do valor de W, não do tamanho binário da entrada. |
| O que acontece se o contexto não couber? | A estratégia ajustada descarta o que não cabe e sinaliza o estouro; a integral falhou em 28 de 80 execuções. |
| Vocês mediram a qualidade da resposta do LLM? | Não. Sem credencial de LLM medimos proxies offline (cobertura de termos, documentos distintos, redundância de 5-gramas, relevância por 1k tokens). Está declarado nas limitações. |
| De onde vem o `w_i`? | Da tokenização real com `tiktoken` (`cl100k_base`, `encode_ordinary`) de cada chunk — 74 055 tokens somados, nenhum `w_i` zerado. |

---

## Checklist antes de apresentar

1. Abrir o deck e conferir que a fonte **Inter** aparece igual à AV1 (ela vai embutida no arquivo).
2. Ligar o modo apresentador para ver as anotações deste roteiro.
3. Testar o projetor em 16:9 — o deck é 25,4 × 14,29 cm.
4. Se o tempo total do grupo estiver curto, corte o slide 3 (montagem) e mantenha 2, 4 e 5.
5. Se você for o último a falar, feche citando a limitação: "não medimos a qualidade da resposta do modelo, só o custo e a cobertura do contexto".
