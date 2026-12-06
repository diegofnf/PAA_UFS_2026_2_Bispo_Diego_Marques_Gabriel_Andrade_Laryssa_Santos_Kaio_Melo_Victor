# -*- coding: utf-8 -*-
"""Gera o deck da Etapa 5 (Victor) reaproveitando o padrao visual da apresentacao da AV1.

Uso: python gerar_slides_etapa5.py
Fonte: apresentacao da AV1 (tema, 16:9 e fontes Inter embutidas).
"""

import shutil
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8")

RAIZ = Path(
    r"D:\1 - PROCC\1-Disciplinas\Semestre-2\PROJETO E ANÁLISE DE ALGORITMOS\av2\PAA_UFS_2026_2_Bispo_Diego_Marques_Gabriel_Andrade_Laryssa_Santos_Kaio_Farias_Franzone_Melo_Victor"
)
AV1 = Path(
    r"d:\1 - PROCC\1-Disciplinas\Semestre-2\PROJETO E ANÁLISE DE ALGORITMOS\av1\PAA — Apresentação — 24_09_2026.pptx"
)
SAIDA_DIR = Path(__file__).resolve().parent
SAIDA = SAIDA_DIR / "PAA — Apresentação AV2 — Etapa 5 (Victor Melo).pptx"

FONTE = "Inter"
MARINHO = RGBColor(0x1E, 0x29, 0x3B)
SLATE900 = RGBColor(0x0F, 0x17, 0x2A)
SLATE700 = RGBColor(0x33, 0x41, 0x55)
SLATE600 = RGBColor(0x47, 0x55, 0x69)
SLATE500 = RGBColor(0x64, 0x74, 0x8B)
SLATE400 = RGBColor(0x94, 0xA3, 0xB8)
CARTAO = RGBColor(0xF8, 0xFA, 0xFC)
BORDA = RGBColor(0xE2, 0xE8, 0xF0)
CLARO = RGBColor(0xF1, 0xF5, 0xF9)
BRANCO = RGBColor(0xFF, 0xFF, 0xFF)
AZUL = RGBColor(0x3B, 0x82, 0xF6)
VERDE = RGBColor(0x10, 0xB9, 0x81)
ROXO = RGBColor(0x8B, 0x5C, 0xF6)
GELO = RGBColor(0xCB, 0xD5, 0xE1)

SAIDA_DIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(AV1, SAIDA)
prs = Presentation(str(SAIDA))
LAYOUT_BRANCO = prs.slide_layouts[10]

# remove todos os slides herdados, preservando tema, tamanho e fontes embutidas
lista = prs.slides._sldIdLst
for slide_id in list(lista):
    prs.part.drop_rel(slide_id.get(qn("r:id")))
    lista.remove(slide_id)


def sem_estilo(forma):
    elemento = forma._element
    estilo = elemento.find(qn("p:style"))
    if estilo is not None:
        elemento.remove(estilo)


def caixa(
    slide,
    x,
    y,
    largura,
    altura,
    preenchimento=None,
    contorno=None,
    espessura=0.75,
    arredondado=False,
    ajuste=0.06,
):
    forma = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if arredondado else MSO_SHAPE.RECTANGLE,
        Cm(x),
        Cm(y),
        Cm(largura),
        Cm(altura),
    )
    sem_estilo(forma)
    if arredondado:
        forma.adjustments[0] = ajuste
    if preenchimento is None:
        forma.fill.background()
    else:
        forma.fill.solid()
        forma.fill.fore_color.rgb = preenchimento
    if contorno is None:
        forma.line.fill.background()
    else:
        forma.line.color.rgb = contorno
        forma.line.width = Pt(espessura)
    forma.text_frame.text = ""
    return forma


def texto(
    slide,
    x,
    y,
    largura,
    altura,
    paragrafos,
    tamanho=10,
    cor=SLATE600,
    negrito=False,
    italico=False,
    espaco_linha=1.15,
    espaco_depois=4,
    alinhamento=PP_ALIGN.LEFT,
    ancoragem=MSO_ANCHOR.TOP,
):
    if isinstance(paragrafos, str):
        paragrafos = [paragrafos]
    forma = slide.shapes.add_textbox(Cm(x), Cm(y), Cm(largura), Cm(altura))
    moldura = forma.text_frame
    moldura.word_wrap = True
    moldura.margin_left = 0
    moldura.margin_right = 0
    moldura.margin_top = 0
    moldura.margin_bottom = 0
    moldura.vertical_anchor = ancoragem
    for indice, item in enumerate(paragrafos):
        ajustes = {}
        if isinstance(item, tuple):
            item, ajustes = item
        paragrafo = moldura.paragraphs[0] if indice == 0 else moldura.add_paragraph()
        paragrafo.alignment = ajustes.get("alinhamento", alinhamento)
        paragrafo.space_after = Pt(ajustes.get("espaco_depois", espaco_depois))
        paragrafo.line_spacing = ajustes.get("espaco_linha", espaco_linha)
        pedacos = ajustes.get("pedacos")
        if pedacos is None:
            pedacos = [(item, {})]
        for pedaco, estilo in pedacos:
            run = paragrafo.add_run()
            run.text = pedaco
            run.font.name = ajustes.get("fonte", FONTE)
            run.font.size = Pt(estilo.get("tamanho", ajustes.get("tamanho", tamanho)))
            run.font.bold = estilo.get("negrito", ajustes.get("negrito", negrito))
            run.font.italic = estilo.get("italico", ajustes.get("italico", italico))
            run.font.color.rgb = estilo.get("cor", ajustes.get("cor", cor))
    return forma


def cabecalho(slide, rotulo, titulo, cor_rotulo=AZUL, linha=True):
    if linha:
        caixa(slide, 0, 2.70, 25.40, 0.10, preenchimento=cor_rotulo)
    texto(slide, 1.30, 0.80, 22.60, 0.45, rotulo, tamanho=10, cor=cor_rotulo, negrito=True, espaco_depois=0)
    texto(slide, 1.30, 1.35, 23.00, 1.10, titulo, tamanho=23, cor=MARINHO, negrito=True, espaco_linha=1.0, espaco_depois=0)


def rodape(slide):
    texto(
        slide,
        21.90,
        13.50,
        3.10,
        0.60,
        "Grupo 2",
        tamanho=10,
        cor=SLATE600,
        negrito=True,
        alinhamento=PP_ALIGN.RIGHT,
        espaco_depois=0,
    )


def cartao(slide, x, y, largura, altura, faixa, titulo, corpo, tamanho_titulo=13, tamanho_corpo=10):
    caixa(slide, x, y, largura, altura, preenchimento=CARTAO, contorno=BORDA, arredondado=True, ajuste=0.05)
    caixa(slide, x, y, 0.13, altura, preenchimento=faixa)
    texto(slide, x + 0.55, y + 0.32, largura - 0.95, 0.55, titulo, tamanho=tamanho_titulo, cor=MARINHO, negrito=True, espaco_depois=0)
    texto(slide, x + 0.55, y + 1.05, largura - 0.95, altura - 1.35, corpo, tamanho=tamanho_corpo, cor=SLATE600, espaco_linha=1.25, espaco_depois=5)


def metrica(slide, x, y, largura, valor, rotulo, nota, cor=SLATE900, tamanho=27):
    texto(slide, x, y, largura, 1.15, valor, tamanho=tamanho, cor=cor, negrito=True, espaco_linha=1.0, espaco_depois=0)
    texto(slide, x, y + 1.20, largura, 0.50, rotulo, tamanho=11, cor=SLATE600, negrito=True, espaco_linha=1.1, espaco_depois=0)
    texto(slide, x, y + 1.75, largura, 0.75, nota, tamanho=9, cor=SLATE600, espaco_linha=1.1, espaco_depois=0)


def notas(slide, roteiro):
    slide.notes_slide.notes_text_frame.text = roteiro


def sem_estilo_tabela(tabela):
    pr = tabela._tbl.tblPr
    for atributo in ("firstRow", "bandRow", "firstCol", "lastRow", "lastCol"):
        pr.set(atributo, "0")
    for antigo in pr.findall(qn("a:tableStyleId")):
        pr.remove(antigo)
    estilo = pr.makeelement(qn("a:tableStyleId"), {})
    estilo.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    pr.append(estilo)


def borda_inferior(celula, hex_cor="E2E8F0", espessura_pt=0.75):
    tcPr = celula._tc.get_or_add_tcPr()
    for antiga in tcPr.findall(qn("a:lnB")):
        tcPr.remove(antiga)
    linha = tcPr.makeelement(qn("a:lnB"), {"w": str(int(espessura_pt * 12700)), "cap": "flat", "cmpd": "sng", "algn": "ctr"})
    preenchimento = linha.makeelement(qn("a:solidFill"), {})
    cor = preenchimento.makeelement(qn("a:srgbClr"), {"val": hex_cor})
    preenchimento.append(cor)
    linha.append(preenchimento)
    tcPr.insert(0, linha)


def tabela(slide, x, y, largura, colunas, linhas, altura_linha=0.72):
    linhas = [[celula if isinstance(celula, dict) else {"texto": str(celula)} for celula in linha] for linha in linhas]
    grade = slide.shapes.add_table(
        len(linhas), len(colunas), Cm(x), Cm(y), Cm(largura), Cm(altura_linha * len(linhas))
    ).table
    sem_estilo_tabela(grade)
    for indice, coluna in enumerate(colunas):
        grade.columns[indice].width = Cm(coluna)
    for indice in range(len(linhas)):
        grade.rows[indice].height = Cm(altura_linha)
    for indice_linha, linha in enumerate(linhas):
        for indice_coluna, celula in enumerate(linha):
            alvo = grade.cell(indice_linha, indice_coluna)
            alvo.margin_left = Cm(0.22)
            alvo.margin_right = Cm(0.12)
            alvo.margin_top = Cm(0.06)
            alvo.margin_bottom = Cm(0.06)
            alvo.vertical_anchor = MSO_ANCHOR.MIDDLE
            alvo.fill.solid()
            if indice_linha == 0:
                alvo.fill.fore_color.rgb = CLARO
            elif celula.get("destaque"):
                alvo.fill.fore_color.rgb = RGBColor(0xEC, 0xFD, 0xF5)
            else:
                alvo.fill.fore_color.rgb = BRANCO
            moldura = alvo.text_frame
            moldura.word_wrap = True
            borda_inferior(alvo)
            paragrafo = moldura.paragraphs[0]
            paragrafo.alignment = celula.get(
                "alinhamento", PP_ALIGN.RIGHT if indice_coluna else PP_ALIGN.LEFT
            )
            run = paragrafo.add_run()
            run.text = celula["texto"]
            run.font.name = FONTE
            if indice_linha == 0:
                run.font.size = Pt(9)
                run.font.bold = True
                run.font.color.rgb = SLATE600
            else:
                run.font.size = Pt(celula.get("tamanho", 10))
                run.font.bold = celula.get("negrito", indice_coluna == 0)
                run.font.color.rgb = celula.get("cor", MARINHO if indice_coluna == 0 else SLATE700)
    return grade


def figura(slide, caminho, x, y, largura):
    from PIL import Image

    with Image.open(caminho) as imagem:
        proporcao = imagem.size[0] / imagem.size[1]
    altura = largura / proporcao
    slide.shapes.add_picture(str(caminho), Cm(x), Cm(y), width=Cm(largura))
    return altura


# ---------------------------------------------------------------- slide 1: divisor
slide = prs.slides.add_slide(LAYOUT_BRANCO)
caixa(slide, 0.90, 2.20, 3.60, 0.10, preenchimento=AZUL)
texto(slide, 0.90, 2.50, 24.30, 1.40, "Victor César Santos de Melo", tamanho=40, cor=RGBColor(0x59, 0x59, 0x59), espaco_linha=1.0, espaco_depois=0)
texto(slide, 0.90, 4.25, 21.00, 1.00, "Etapa 5 — complexidade e integração com IA", tamanho=20, cor=MARINHO, negrito=True, espaco_depois=4)
texto(
    slide,
    0.90,
    5.10,
    21.00,
    0.80,
    "Seleção do contexto, montagem do prompt e análise de custo",
    tamanho=14,
    cor=SLATE600,
    espaco_depois=0,
)
rodape(slide)
notas(
    slide,
    "Oi, gente. Eu sou o Victor, e fiquei com a última parte: pegar os 75 trechos ranqueados e virar isso num prompt "
    "que caiba na janela do modelo. O foco é quanto isso custa.\n\n"
    "(≈ 12 s)",
)

# ---------------------------------------------------------------- slide 2: o orcamento
slide = prs.slides.add_slide(LAYOUT_BRANCO)
cabecalho(slide, "GRUPO 2 · ETAPA 5", "Do orçamento da mochila ao orçamento do prompt", AZUL)

caixa(slide, 1.30, 3.30, 22.80, 2.05, preenchimento=MARINHO, arredondado=True, ajuste=0.09)
texto(slide, 1.90, 3.52, 20.60, 0.45, "ORÇAMENTO DE ENTRADA — JANELA DE 8 192 TOKENS", tamanho=9, cor=SLATE400, negrito=True, espaco_depois=0)
texto(
    slide,
    1.90,
    3.85,
    21.60,
    0.95,
    "W = 8 192 − 766 = 7 426 tokens para os trechos",
    tamanho=19,
    cor=BRANCO,
    negrito=True,
    espaco_linha=1.0,
    espaco_depois=0,
)
texto(
    slide,
    1.90,
    4.72,
    21.60,
    0.55,
    "A reserva é feita antes da seleção: 190 para instruções, 512 para a resposta e 64 de segurança.",
    tamanho=10,
    cor=GELO,
    espaco_depois=0,
)

cartao(
    slide,
    1.30,
    5.55,
    7.20,
    3.95,
    AZUL,
    "A MOCHILA 0/1",
    [
        "Custo w_i em tokens; valor v_i é o score BM25.",
        "Maximizar Σ v_i com Σ w_i ≤ W.",
        "Ordenar não resolve: é escolha de subconjunto.",
    ],
    tamanho_corpo=9.5,
)
cartao(
    slide,
    9.10,
    5.55,
    7.20,
    3.95,
    VERDE,
    "DISTRIBUIÇÃO DE CUSTO",
    [
        "Custo por chunk: 148 a 1 721 tokens.",
        "Um chunk (513) já não cabe em W = 512.",
        "Chunk grande pode valer mais que vários pequenos.",
    ],
    tamanho_corpo=9.5,
)
cartao(
    slide,
    16.90,
    5.55,
    7.20,
    3.95,
    ROXO,
    "DOIS SELECIONADORES",
    [
        "Guloso por densidade v/w — Θ(N log N).",
        "PD 0/1, tabela (N+1)×(W+1) — Θ(NW), ótima.",
        "Mesma instância, respostas diferentes.",
    ],
    tamanho_corpo=9.5,
)

metrica(slide, 1.30, 9.90, 6.60, "75", "Candidatos após o BM25", "de 182 chunks do corpus", MARINHO)
caixa(slide, 9.10, 9.85, 7.20, 2.15, preenchimento=CARTAO, contorno=BORDA, arredondado=True, ajuste=0.10)
texto(slide, 9.65, 9.98, 6.10, 0.60, "Mochila não fracionária", tamanho=14, cor=AZUL, negrito=True, espaco_depois=0)
texto(
    slide,
    9.65,
    10.68,
    6.10,
    1.05,
    "Cada trecho entra inteiro ou não entra — não existe meio chunk.",
    tamanho=9.5,
    cor=SLATE600,
    espaco_linha=1.2,
    espaco_depois=0,
)
metrica(slide, 16.90, 9.90, 6.60, "74 055", "Tokens individuais", "soma de todos os candidatos", SLATE900)
rodape(slide)
notas(
    slide,
    "Aí, até esse ponto, o nosso grupo já tinha ordenado os trechos e cortado os mais relevantes. Só que a janela do "
    "modelo é fixa: de 8 mil e pouco tokens, quase 200 vão embora com as instruções, 512 ficam para a resposta e mais "
    "64 de folga. Sobram uns 7.400 para os trechos.\n\n"
    "Então escolher trecho não é só ordenar: cada pedaço tem custo em token e valor de relevância, e eu quero o "
    "conjunto que rende mais sem estourar. Isso é uma mochila 0/1 — o trecho entra inteiro ou não entra.\n\n"
    "E tem um caso concreto: dos 75 candidatos, um único trecho já não cabe no menor orçamento. Ou seja, o guloso às "
    "vezes para com espaço sobrando.\n\n"
    "Por isso eu comparo o guloso, que é barato, com a programação dinâmica, que é ótima e custa bem mais.\n\n"
    "(≈ 45 s)",
)

# ---------------------------------------------------------------- slide 3: montagem
slide = prs.slides.add_slide(LAYOUT_BRANCO)
cabecalho(slide, "GRUPO 2 · ETAPA 5", "Montar o contexto com evidências e fontes", VERDE)

cartao(
    slide,
    1.30,
    3.50,
    7.20,
    4.80,
    AZUL,
    "1. SELECIONAR",
    [
        "Guloso ou PD decide o subconjunto dentro de W.",
        "Desempate estável: (−densidade, −v_i, w_i, id).",
        "Determinístico: mesma instância, mesmo resultado.",
    ],
)
cartao(
    slide,
    9.10,
    3.50,
    7.20,
    4.80,
    VERDE,
    "2. MONTAR",
    [
        "Cada trecho entra com cabeçalho de fonte: arquivo, página e score.",
        "Deduplicação exata antes de contar tokens.",
        "Ordem de relevância decrescente, com marcadores entre trechos.",
    ],
)
cartao(
    slide,
    16.90,
    3.50,
    7.20,
    4.80,
    ROXO,
    "3. VALIDAR",
    [
        "Tokens recontados no texto final com tiktoken (cl100k_base).",
        "Redundância medida por 5-gramas entre os trechos.",
        "Se não couber, sinaliza o estouro em vez de truncar em silêncio.",
    ],
)

metrica(slide, 1.30, 8.70, 5.50, "−57", "tokens com dedupe", "em W = 4 096", MARINHO)
metrica(slide, 7.05, 8.70, 5.50, "1,17–31,89", "ms por montagem", "medido com perf_counter", MARINHO)
metrica(slide, 12.80, 8.70, 5.50, "20–630", "KB de pico", "tracemalloc, texto + índice", MARINHO)
metrica(slide, 18.55, 8.70, 5.50, "0–2,53%", "redundância (5-gramas)", "3,28% na PD em W = 4 096", MARINHO)

caixa(slide, 1.30, 11.60, 22.80, 1.35, preenchimento=CARTAO, contorno=BORDA, arredondado=True, ajuste=0.14)
caixa(slide, 1.30, 11.60, 0.13, 1.35, preenchimento=VERDE)
texto(
    slide,
    1.90,
    11.85,
    21.60,
    0.95,
    "Montar custa milissegundos. Quem domina o custo real é a codificação BPE do prompt final "
    "e a inferência do modelo — por isso separamos tempo de seleção, tempo de montagem e latência estimada.",
    tamanho=11,
    cor=SLATE600,
    espaco_linha=1.25,
    espaco_depois=0,
)
rodape(slide)
notas(
    slide,
    "Depois de escolher vem a montagem — e montar não é sair colando texto. Cada trecho entra com um cabeçalho "
    "dizendo de onde veio, qual a página e qual o score, para o modelo poder citar e a gente conferir depois. Eu tiro "
    "as duplicatas antes de contar token e reconto tudo com o tokenizer do modelo, para saber o tamanho real do "
    "prompt.\n\n"
    "Esse passo é barato: de 1 a 32 milissegundos e menos de meio mega. O que pesa é o resto — tokenizar o prompt "
    "inteiro e a inferência.\n\n"
    "(≈ 30 s)",
)

# ---------------------------------------------------------------- slide 4: resultados
slide = prs.slides.add_slide(LAYOUT_BRANCO)
cabecalho(slide, "GRUPO 2 · ETAPA 5", "Prompt, overhead e o preço da otimalidade", AZUL)

colunas = [2.95, 1.70, 2.30, 2.20, 2.05]
linhas = [
    ["Seletor · W", "Chunks", "Prompt", "Overhead", "Relev/1k"],
    ["Guloso 512", "1", "607", "237", "15,85"],
    ["Guloso 1 024", "2", "1 033", "271", "16,12"],
    ["Guloso 2 048", "5", "2 304", "396", "14,68"],
    ["Guloso 4 096", "10", "4 394", "623", "13,11"],
    [{"texto": "PD 4 096", "destaque": True, "negrito": True, "cor": VERDE},
     {"texto": "11", "destaque": True, "negrito": True, "cor": VERDE},
     {"texto": "4 712", "destaque": True, "negrito": True, "cor": VERDE},
     {"texto": "667", "destaque": True, "negrito": True, "cor": VERDE},
     {"texto": "12,80", "destaque": True, "negrito": True, "cor": VERDE}],
]
tabela(slide, 1.30, 3.50, 11.20, colunas, linhas, altura_linha=0.68)

altura_figura = figura(slide, RAIZ / "av2" / "7_contexto_llm" / "grafico_prompt_por_w.png", 12.90, 3.50, 11.20)
texto(
    slide,
    12.90,
    3.50 + altura_figura + 0.10,
    11.20,
    0.50,
    "Figura 4 — Prompt final por orçamento: as curvas coincidem até 2 048 e separam em 4 096.",
    tamanho=9,
    cor=SLATE500,
    italico=True,
    espaco_linha=1.1,
    espaco_depois=0,
)

texto(slide, 1.30, 8.15, 11.20, 0.45, "LEITURA", tamanho=9, cor=AZUL, negrito=True, espaco_depois=4)
texto(
    slide,
    1.30,
    8.55,
    11.20,
    3.60,
    [
        ("O overhead cresce com o orçamento: 237 → 623 tokens, porque mais trechos significam mais cabeçalhos e separadores.", {"cor": SLATE600}),
        ("A PD ganha +2,73 de relevância (+4,7%) em W = 4 096, mas gasta 318 tokens de prompt a mais.", {"cor": SLATE600}),
        ("Ótimo em valor não é custo-efetivo: por 1 000 tokens o guloso continua na frente (13,11 contra 12,80).", {"cor": MARINHO, "negrito": True}),
    ],
    tamanho=10,
    espaco_linha=1.3,
    espaco_depois=7,
)
rodape(slide)
notas(
    slide,
    "E o que o orçamento maior compra? De 512 para 4 mil tokens, o prompt vai de 600 para mais de 4 mil e a relevância "
    "quase sextuplica. Mas o overhead cresce junto: mais trecho, mais cabeçalho. Ele triplica.\n\n"
    "No maior orçamento a dinâmica ganha: 60,31 contra 57,59. Parece pouco, e é — 4,7%. Em troca, gasta 318 tokens a "
    "mais, e por mil tokens de prompt o guloso ainda entrega mais relevância.\n\n"
    "Ou seja: a ótima ganha em valor, não em eficiência. E no gráfico as curvas andam coladas até 2 mil tokens; só se "
    "abrem em 4 mil.\n\n"
    "(≈ 35 s)",
)

# ---------------------------------------------------------------- slide 5: complexidade
slide = prs.slides.add_slide(LAYOUT_BRANCO)
cabecalho(slide, "GRUPO 2 · ETAPA 5", "Complexidade: Θ(NW) contra Θ(N log N)", ROXO)

for x, faixa, titulo, valor, nota in (
    (1.30, AZUL, "GULOSO", "Θ(N log N)", "Ordenação domina; a varredura é linear e não há tabela. Memória Θ(N)."),
    (9.10, VERDE, "PROGRAMAÇÃO DINÂMICA", "Θ(NW)", "(N+1)(W+1) estados, cada um resolvido em tempo constante."),
    (16.90, ROXO, "RECONSTRUÇÃO", "Θ(N)", "Volta pela tabela uma única vez para recuperar os itens escolhidos."),
):
    caixa(slide, x, 3.50, 7.20, 3.20, preenchimento=CARTAO, contorno=BORDA, arredondado=True, ajuste=0.06)
    caixa(slide, x, 3.50, 0.13, 3.20, preenchimento=faixa)
    texto(slide, x + 0.55, 3.78, 6.30, 0.50, titulo, tamanho=12, cor=MARINHO, negrito=True, espaco_depois=0)
    texto(slide, x + 0.55, 4.30, 6.30, 1.10, valor, tamanho=26, cor=SLATE700, negrito=True, espaco_linha=1.0, espaco_depois=0)
    texto(slide, x + 0.55, 5.45, 6.30, 1.05, nota, tamanho=9.5, cor=SLATE600, espaco_linha=1.2, espaco_depois=0)

caixa(slide, 1.30, 7.05, 22.80, 2.80, preenchimento=CARTAO, contorno=BORDA, arredondado=True, ajuste=0.07)
caixa(slide, 1.30, 7.05, 0.13, 2.80, preenchimento=ROXO)
texto(
    slide,
    1.90,
    7.28,
    21.60,
    0.50,
    "PSEUDO-POLINOMIAL — o custo depende do valor de W, não do tamanho da entrada",
    tamanho=12,
    cor=MARINHO,
    negrito=True,
    espaco_depois=6,
)
texto(
    slide,
    1.90,
    7.78,
    21.60,
    1.85,
    [
        "W ocupa ~log W bits: 4 096 cabe em 12 bits, mas a tabela tem 4 097 colunas.",
        "75 itens e W = 4 096 → 76 × 4 097 ≈ 311 mil estados.",
        "Janela de 128 mil tokens → ≈ 9,7 milhões de estados e cerca de 76 MB só para a tabela.",
    ],
    tamanho=10,
    cor=SLATE600,
    espaco_linha=1.25,
    espaco_depois=5,
)

metrica(slide, 1.30, 10.05, 7.20, "58,94 ms", "PD em W = 4 096", "pico de 6,72 MB de memória", MARINHO, tamanho=25)
metrica(slide, 9.10, 10.05, 7.20, "0,06 ms", "guloso em W = 4 096", "pico de 4,06 KB de memória", MARINHO, tamanho=25)
metrica(slide, 16.90, 10.05, 7.20, "≈ 900×", "mais lento", "para +2,73 de relevância", ROXO, tamanho=25)
rodape(slide)
notas(
    slide,
    "E por que não usar só a ótima? Complexidade. O guloso é dominado pela ordenação, N log N, com memória linear. A "
    "dinâmica preenche uma tabela de N por W — N vezes W de tempo e de espaço — e reconstrói em N.\n\n"
    "A pegadinha é que isso é pseudo-polinomial: o W entra como valor, não como tamanho da entrada. Quatro mil e "
    "noventa e seis cabe em 12 bits, mas a tabela tem mais de 4 mil colunas. Na prática, 58,94 milissegundos contra "
    "0,06 — quase 900 vezes mais lento por 4,7% de relevância.\n\n"
    "Então os dois fazem sentido. Depende do tempo que você tem.\n\n"
    "(≈ 32 s)",
)

# ---------------------------------------------------------------- slide 6: reserva
slide = prs.slides.add_slide(LAYOUT_BRANCO)
cabecalho(slide, "GRUPO 2 · ETAPA 5 · RESERVA", "Por que reservar: estouro de janela e latência", SLATE400)

altura = figura(slide, RAIZ / "av2" / "7_contexto_llm" / "grafico_folga_janela.png", 1.30, 3.45, 10.80)
texto(
    slide,
    1.30,
    3.45 + altura + 0.10,
    10.80,
    1.00,
    "Figura 5 — Folga após resposta e segurança: abaixo da linha preta o contexto não cabe.",
    tamanho=9,
    cor=SLATE500,
    italico=True,
    espaco_linha=1.1,
    espaco_depois=0,
)

altura = figura(slide, RAIZ / "av2" / "7_contexto_llm" / "grafico_latencia_contexto.png", 12.90, 3.45, 10.80)
texto(
    slide,
    12.90,
    3.45 + altura + 0.10,
    10.80,
    1.00,
    "Figura 6 — Latência estimada (prefill 2 000 tok/s, decode 60 tok/s) contra o prompt final.",
    tamanho=9,
    cor=SLATE500,
    italico=True,
    espaco_linha=1.1,
    espaco_depois=0,
)

metrica(slide, 1.30, 10.75, 7.20, "28 / 80", "execuções integrais estouraram", "a estratégia ajustada sinaliza em vez de cortar", MARINHO, tamanho=25)
metrica(slide, 9.10, 10.75, 7.20, "2 048–8 192", "menor janela que comporta a seleção", "para W = 1 024, 2 048 e 4 096", MARINHO, tamanho=24)
metrica(slide, 16.90, 10.75, 7.20, "8,5 s de 10,9 s", "é decode, não seleção", "seleção + montagem ficam abaixo de 32 ms", ROXO, tamanho=24)
rodape(slide)
notas(
    slide,
    "Esse é reserva, caso alguém queira puxar o assunto.\n\n"
    "A reserva de 512 tokens para a resposta não é preciosismo: sem ela, 28 das 80 execuções estouraram a janela. E "
    "quem manda na latência é o decode — 8,5 dos quase 11 segundos. Seleção e montagem juntas não chegam a 32 "
    "milissegundos; o gargalo nunca está na seleção.\n\n"
    "(≈ 25 s)",
)

# ---------------------------------------------------------------- slide 7: limitacoes
slide = prs.slides.add_slide(LAYOUT_BRANCO)
cabecalho(slide, "GRUPO 2 · ETAPA 5", "Limitações e ameaças à validade", SLATE500)

for x, y, faixa, titulo, corpo in (
    (
        1.30,
        3.30,
        AZUL,
        "ESCOPO",
        ["Uma consulta, uma escala.", "Não generalize."],
    ),
    (
        9.10,
        3.30,
        VERDE,
        "MEDIÇÃO",
        ["BM25: relevância, não qualidade.", "Resposta não avaliada."],
    ),
    (
        16.90,
        3.30,
        ROXO,
        "TOKENIZAÇÃO",
        ["cl100k_base é a unidade.", "Outro modelo conta diferente."],
    ),
    (
        1.30,
        6.60,
        AZUL,
        "CONTEXTO",
        ["28 de 80 estouraram a janela.", "Em 1 024 tokens, esvazia."],
    ),
    (
        9.10,
        6.60,
        VERDE,
        "DESEMPENHO",
        ["Latência estimada, não medida.", "tracemalloc: só Python."],
    ),
    (
        16.90,
        6.60,
        ROXO,
        "ORDEM E CORTE",
        ["Dedupe lexical corta frase.", "Lost in the middle: não medido."],
    ),
):
    cartao(slide, x, y, 7.20, 3.15, faixa, titulo, corpo, tamanho_titulo=12, tamanho_corpo=10.5)

caixa(slide, 1.30, 10.00, 22.80, 2.10, preenchimento=CARTAO, contorno=BORDA, arredondado=True, ajuste=0.09)
caixa(slide, 1.30, 10.00, 0.13, 2.10, preenchimento=SLATE500)
texto(
    slide,
    1.90,
    10.22,
    21.60,
    0.45,
    "O QUE ISSO MUDA NA LEITURA DOS RESULTADOS",
    tamanho=9,
    cor=SLATE500,
    negrito=True,
    espaco_depois=4,
)
texto(
    slide,
    1.90,
    10.62,
    21.60,
    1.30,
    "Nada foi estimado no lugar de medido. As ameaças à validade estão detalhadas em CONTEXTO_LLM.md §11 "
    "e na §15 do relatório.",
    tamanho=12,
    cor=SLATE600,
    espaco_linha=1.25,
    espaco_depois=0,
)
rodape(slide)
notas(
    slide,
    "E para fechar, o que a gente não conseguiu provar. São três frentes.\n\n"
    "Escopo: é uma consulta, um corpus, uma escala — então não generaliza. Medição: o BM25 mede relevância lexical, "
    "não qualidade, e a resposta do modelo a gente não avaliou, porque não tinha credencial. E implementação: o "
    "tokenizer é fixo, o template real de chat não foi medido, e a memória que medimos é só a do Python.\n\n"
    "Duas delas aparecem nos números: em 28 de 80 execuções o contexto estourou a janela, e a latência é estimada, não "
    "medida. Nada disso está escondido: está na §15 do relatório e no CONTEXTO_LLM §11 do repositório.\n\n"
    "(≈ 45 s)",
)

prs.save(str(SAIDA))

print("salvo:", SAIDA)
print("slides:", len(prs.slides))
