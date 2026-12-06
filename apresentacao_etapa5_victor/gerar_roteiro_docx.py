# -*- coding: utf-8 -*-
"""Converte o roteiro em Markdown para DOCX (para imprimir ou ler no celular)."""

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

sys.stdout.reconfigure(encoding="utf-8")

PASTA = Path(__file__).resolve().parent
ORIGEM = PASTA / "ROTEIRO_ETAPA5.md"
DESTINO = PASTA / "ROTEIRO_ETAPA5.docx"

AZUL = RGBColor(0x1E, 0x3A, 0x8A)
CINZA = RGBColor(0x47, 0x55, 0x69)

documento = Document()
secao = documento.sections[0]
secao.left_margin = Cm(2.2)
secao.right_margin = Cm(2.2)
secao.top_margin = Cm(2.0)
secao.bottom_margin = Cm(2.0)

estilo = documento.styles["Normal"]
estilo.font.name = "Arial"
estilo.font.size = Pt(11)
estilo.paragraph_format.space_after = Pt(6)


def escrever_rico(paragrafo, texto):
    """Trata **negrito**, *italico* e `codigo` dentro do texto."""
    for pedaco in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", texto):
        if not pedaco:
            continue
        if pedaco.startswith("**") and pedaco.endswith("**"):
            corrida = paragrafo.add_run(pedaco[2:-2])
            corrida.bold = True
        elif pedaco.startswith("*") and pedaco.endswith("*"):
            corrida = paragrafo.add_run(pedaco[1:-1])
            corrida.italic = True
        elif pedaco.startswith("`") and pedaco.endswith("`"):
            corrida = paragrafo.add_run(pedaco[1:-1])
            corrida.font.name = "Consolas"
            corrida.font.size = Pt(10)
        else:
            paragrafo.add_run(pedaco)


def titulo(texto, nivel):
    paragrafo = documento.add_heading(level=nivel)
    corrida = paragrafo.add_run(texto)
    corrida.font.name = "Arial"
    corrida.font.color.rgb = AZUL
    corrida.font.size = Pt(18 if nivel == 1 else 13)
    return paragrafo


linhas = ORIGEM.read_text(encoding="utf-8").splitlines()
indice = 0
while indice < len(linhas):
    linha = linhas[indice].rstrip()

    if not linha or linha.strip() in {"---", ""}:
        indice += 1
        continue

    if linha.startswith("# "):
        titulo(linha[2:].strip(), 1)
        indice += 1
        continue

    if linha.startswith("## "):
        titulo(linha[3:].strip(), 2)
        indice += 1
        continue

    if linha.startswith("|"):
        bloco = []
        while indice < len(linhas) and linhas[indice].startswith("|"):
            bloco.append(linhas[indice])
            indice += 1
        celulas = [[c.strip() for c in linha_.strip().strip("|").split("|")] for linha_ in bloco]
        celulas = [linha_ for linha_ in celulas if not all(set(c) <= set("-: ") for c in linha_)]
        if not celulas:
            continue
        grade = documento.add_table(rows=len(celulas), cols=len(celulas[0]))
        grade.style = "Table Grid"
        for indice_linha, linha_ in enumerate(celulas):
            for indice_coluna, valor in enumerate(linha_):
                celula = grade.cell(indice_linha, indice_coluna)
                celula.text = ""
                paragrafo = celula.paragraphs[0]
                escrever_rico(paragrafo, valor)
                for corrida in paragrafo.runs:
                    corrida.font.size = Pt(9.5)
                    if indice_linha == 0:
                        corrida.bold = True
        documento.add_paragraph()
        continue

    if linha.startswith(">"):
        bloco = []
        while indice < len(linhas) and linhas[indice].startswith(">"):
            bloco.append(linhas[indice].lstrip(">").strip())
            indice += 1
        for trecho in [t for t in bloco if t]:
            paragrafo = documento.add_paragraph()
            paragrafo.paragraph_format.left_indent = Cm(0.8)
            paragrafo.paragraph_format.space_after = Pt(8)
            paragrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            escrever_rico(paragrafo, trecho)
            for corrida in paragrafo.runs:
                corrida.font.size = Pt(12)
        continue

    if linha.startswith("- "):
        paragrafo = documento.add_paragraph(style="List Bullet")
        escrever_rico(paragrafo, linha[2:].strip())
        indice += 1
        continue

    if re.match(r"^\d+\.\s", linha):
        paragrafo = documento.add_paragraph(style="List Number")
        escrever_rico(paragrafo, re.sub(r"^\d+\.\s", "", linha))
        indice += 1
        continue

    paragrafo = documento.add_paragraph()
    escrever_rico(paragrafo, linha)
    indice += 1

documento.save(str(DESTINO))
print("salvo:", DESTINO)
print("paragrafos:", len(documento.paragraphs), "| tabelas:", len(documento.tables))
