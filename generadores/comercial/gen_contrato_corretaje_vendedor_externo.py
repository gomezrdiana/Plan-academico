# -*- coding: utf-8 -*-
"""Convierte CONTRATO_CORRETAJE_VENDEDOR_EXTERNO_BORRADOR_v1.md a .docx (el md es la fuente de verdad).
Contrato de corretaje para vendedores externos independientes (decision 65, 16/12/2026). Calibri 10, margenes 2 cm, titulos naranja.

Soporta: # ## ### (titulos), parrafos, **negrita** en linea, > citas, listas - y 1., tablas |, [PAGEBREAK] y ---.
Salida: .../2_FINAL/LEGAL/CONTRATO_CORRETAJE_VENDEDOR_EXTERNO_BORRADOR_v1.docx (PDF con Word, sesion principal).
"""
import re
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77)
BASE = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos\PROGRAMA SUBSCRIPCION\2_FINAL\LEGAL'
SRC = BASE + r'\CONTRATO_CORRETAJE_VENDEDOR_EXTERNO_BORRADOR_v1.md'
OUT = BASE + r'\CONTRATO_CORRETAJE_VENDEDOR_EXTERNO_BORRADOR_v1.docx'

d = Document()
for s in d.sections:
    s.top_margin = Cm(2.0); s.bottom_margin = Cm(2.0); s.left_margin = Cm(2.0); s.right_margin = Cm(2.0)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(10)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


def runs(p, txt, size=10, color=None, italic=False):
    for i, part in enumerate(re.split(r'(\*\*[^*]+\*\*)', txt)):
        if not part: continue
        if part.startswith('**') and part.endswith('**'):
            r = p.add_run(part[2:-2]); r.bold = True
        else:
            r = p.add_run(part)
        r.font.size = Pt(size); r.italic = italic
        if color: r.font.color.rgb = color


def tabla(rows):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows if not re.match(r'^\s*\|?\s*-{3,}', r)]
    tb = d.add_table(rows=len(cells), cols=len(cells[0])); tb.style = 'Table Grid'
    for i, fila in enumerate(cells):
        for j, txt in enumerate(fila):
            c = tb.rows[i].cells[j]; p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            runs(p, txt, size=8.5)
            if i == 0:
                shd(c, 'FFF8E7')
                for r in p.runs: r.bold = True
    d.add_paragraph().paragraph_format.space_after = Pt(2)


lines = open(SRC, encoding='utf-8').read().splitlines()
i = 0
while i < len(lines):
    ln = lines[i]
    if ln.strip() == '' or ln.strip() == '---':
        i += 1; continue
    if ln.strip() == '[PAGEBREAK]':
        d.add_page_break(); i += 1; continue
    if ln.startswith('|'):
        j = i
        while j < len(lines) and lines[j].startswith('|'): j += 1
        tabla(lines[i:j]); i = j; continue
    if ln.startswith('# '):
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(2)
        runs(p, ln[2:], size=13, color=NAR); p.runs[0].bold = True
    elif ln.startswith('## '):
        p = d.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
        center = i < 5
        if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        runs(p, ln[3:], size=10.5 if not center else 9.5, color=NAR if not center else GRIS)
        for r in p.runs: r.bold = True
    elif ln.startswith('### '):
        p = d.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(1); p.paragraph_format.keep_with_next = True
        runs(p, ln[4:], size=10, color=NAR)
        for r in p.runs: r.bold = True
    elif ln.startswith('> '):
        p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(0.5); p.paragraph_format.space_after = Pt(4)
        runs(p, ln[2:], size=8.5, color=GRIS, italic=True)
    elif re.match(r'^\d+\. ', ln):
        p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(0.6); p.paragraph_format.first_line_indent = Cm(-0.6); p.paragraph_format.space_after = Pt(2)
        runs(p, ln)
    elif ln.startswith('- '):
        p = d.add_paragraph(style='List Bullet'); p.paragraph_format.space_after = Pt(1.5)
        runs(p, ln[2:])
    else:
        p = d.add_paragraph(); p.paragraph_format.space_after = Pt(4); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        runs(p, ln)
    i += 1

d.save(OUT); print('OK', OUT)
