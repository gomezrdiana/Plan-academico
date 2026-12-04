# -*- coding: utf-8 -*-
"""Convierte un .md sencillo (titulos #, parrafos, **negrita**, > citas, listas, tablas |, [PAGEBREAK]) a .docx.
Uso: python generadores/comercial/md2docx_simple.py <entrada.md> <salida.docx>
"""
import re, sys
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77)
SRC, OUT = sys.argv[1], sys.argv[2]

d = Document()
for s in d.sections:
    s.top_margin = Cm(1.5); s.bottom_margin = Cm(1.3); s.left_margin = Cm(1.8); s.right_margin = Cm(1.8)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(9.5)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


def runs(p, txt, size=9.5, color=None, italic=False):
    txt = re.sub(r'`([^`]*)`', r'\1', txt)
    for part in re.split(r'(\*\*[^*]+\*\*)', txt):
        if not part: continue
        if part.startswith('**') and part.endswith('**'):
            r = p.add_run(part[2:-2]); r.bold = True
        else:
            r = p.add_run(part)
        r.font.size = Pt(size); r.italic = italic
        if color: r.font.color.rgb = color


def tabla(rows):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows if not re.match(r'^\s*\|?\s*:?-{3,}', r)]
    ncol = max(len(c) for c in cells)
    tb = d.add_table(rows=len(cells), cols=ncol); tb.style = 'Table Grid'
    for i, fila in enumerate(cells):
        for j in range(ncol):
            txt = fila[j] if j < len(fila) else ''
            c = tb.rows[i].cells[j]; p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            runs(p, txt, size=8)
            if i == 0:
                shd(c, 'FFF8E7')
                for r in p.runs: r.bold = True
    d.add_paragraph().paragraph_format.space_after = Pt(2)


lines = open(SRC, encoding='utf-8').read().splitlines()
i = 0
while i < len(lines):
    ln = lines[i]
    if ln.strip() in ('', '---'):
        i += 1; continue
    if ln.strip() == '[PAGEBREAK]':
        d.add_page_break(); i += 1; continue
    if ln.startswith('|'):
        j = i
        while j < len(lines) and lines[j].startswith('|'): j += 1
        tabla(lines[i:j]); i = j; continue
    m = re.match(r'^(#{1,4}) (.*)', ln)
    if m:
        lvl = len(m.group(1)); p = d.add_paragraph()
        p.paragraph_format.space_before = Pt(8 if lvl <= 2 else 5); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
        if lvl == 1: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        runs(p, m.group(2), size={1: 13, 2: 11, 3: 10, 4: 9.5}[lvl], color=NAR)
        for r in p.runs: r.bold = True
    elif ln.startswith('>'):
        p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(0.5); p.paragraph_format.space_after = Pt(3)
        runs(p, ln.lstrip('> ').strip(), size=8.5, color=GRIS, italic=True)
    elif re.match(r'^\s*\d+\. ', ln):
        p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(0.6); p.paragraph_format.first_line_indent = Cm(-0.6); p.paragraph_format.space_after = Pt(2)
        runs(p, ln.strip())
    elif re.match(r'^\s*[-*] ', ln):
        p = d.add_paragraph(style='List Bullet'); p.paragraph_format.space_after = Pt(1.5)
        runs(p, re.sub(r'^\s*[-*] ', '', ln))
    else:
        p = d.add_paragraph(); p.paragraph_format.space_after = Pt(4)
        runs(p, ln.strip())
    i += 1

d.save(OUT); print('OK', OUT)
