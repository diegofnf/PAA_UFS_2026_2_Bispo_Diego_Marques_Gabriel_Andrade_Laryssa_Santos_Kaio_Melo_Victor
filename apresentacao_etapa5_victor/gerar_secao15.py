# -*- coding: utf-8 -*-
"""Gera o texto da secao 15 (Limitacoes e ameacas a validade) em DOCX e TXT, pronto para colar no Google Docs."""

import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

sys.stdout.reconfigure(encoding="utf-8")

PASTA = Path(__file__).resolve().parent

TITULO = "15. Limitações e ameaças à validade"

INTRO = (
    "As limitações abaixo delimitam o alcance dos resultados da AV2. Cada item indica o que foi medido, "
    "o que foi estimado e o que não foi avaliado."
)

ITENS = [
    (
        "Escopo",
        "uma consulta, um corpus e uma escala. Os quatro valores de W são cenários de capacidade sobre a mesma "
        "lista de 75 candidatos, e os resultados não se generalizam para outras perguntas.",
    ),
    (
        "Relevância não é qualidade",
        "o score BM25 mede relevância lexical estimada, não utilidade nem fidelidade da resposta. Nenhuma etapa "
        "chamou uma LLM; sem credencial no ambiente, correção, fidelidade e utilidade não foram avaliadas. Foram "
        "medidos proxies offline: cobertura dos termos da consulta de 60% a 100%, 1 a 4 documentos distintos, "
        "redundância de 5-gramas e relevância por 1.000 tokens.",
    ),
    (
        "Tokenização",
        "cl100k_base (tiktoken 0.14.0) é a unidade experimental adotada; um modelo com outro vocabulário pode "
        "contar tokens de forma diferente e exigir recontagem.",
    ),
    (
        "Template de chat",
        "a moldura real da API não foi medida; a reserva de 64 tokens é margem declarada, não medição do provedor.",
    ),
    (
        "Latência",
        "estimada por prefill de 2.000 tokens/s e decode de 60 tokens/s, não medida em rede real; o decode domina "
        "a estimativa (cerca de 8,5 s de 10,9 s).",
    ),
    (
        "Memória",
        "tracemalloc cobre objetos Python, não os buffers nativos do tokenizer nem a memória do provedor.",
    ),
    (
        "Contexto e corte",
        "em 28 de 80 execuções integrais o contexto transbordou a janela; a estratégia ajustada não transborda para "
        "janelas iguais ou maiores que 1.024 tokens, mas pode esvaziar o contexto quando nenhum chunk inteiro cabe. "
        "A deduplicação é lexical e pode remover fronteira de frase útil, e o efeito lost in the middle não foi medido.",
    ),
    (
        "Tempos",
        "variam com máquina, cache do tokenizer e coleta de metadados; só são comparáveis execuções feitas no mesmo "
        "ambiente.",
    ),
]

# ---------------------------------------------------------------- DOCX
documento = Document()
secao = documento.sections[0]
secao.left_margin = Cm(2.5)
secao.right_margin = Cm(2.5)
secao.top_margin = Cm(2.2)

normal = documento.styles["Normal"]
normal.font.name = "Arial"
normal.font.size = Pt(11)
normal.paragraph_format.space_after = Pt(6)

titulo = documento.add_paragraph()
corrida = titulo.add_run(TITULO)
corrida.bold = True
corrida.font.size = Pt(14)
corrida.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

intro = documento.add_paragraph(INTRO)
intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

for indice, (rotulo, corpo) in enumerate(ITENS, start=1):
    paragrafo = documento.add_paragraph()
    paragrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragrafo.paragraph_format.left_indent = Cm(0.6)
    paragrafo.paragraph_format.first_line_indent = Cm(-0.6)
    paragrafo.add_run(f"{indice}. ").bold = True
    paragrafo.add_run(f"{rotulo}: ").bold = True
    paragrafo.add_run(corpo)

documento.save(str(PASTA / "SECAO15_LIMITACOES.docx"))

# ---------------------------------------------------------------- TXT
linhas = [TITULO, "", INTRO, ""]
for indice, (rotulo, corpo) in enumerate(ITENS, start=1):
    linhas.append(f"{indice}. {rotulo}: {corpo}")
    linhas.append("")
(PASTA / "SECAO15_LIMITACOES.txt").write_text("\n".join(linhas), encoding="utf-8")

print("gerados:", PASTA / "SECAO15_LIMITACOES.docx", "e", PASTA / "SECAO15_LIMITACOES.txt")
