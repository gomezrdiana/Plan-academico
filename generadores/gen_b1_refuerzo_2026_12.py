#!/usr/bin/env python3
import os as _hos, sys as _hsys
_hsys.path.insert(0, _hos.path.dirname(_hos.path.dirname(_hos.path.abspath(__file__))))
"""Refuerzo extraordinario B1 1 a 1 (dic-2026): 3 guias hoja de ruta + nota interna.
Fuente de contenido: Libros/Libro B1.pdf (12 modulos). Correr desde la raiz:
    python -X utf8 generadores/gen_b1_refuerzo_2026_12.py
md_to_pdf no renderiza tablas markdown: este script convierte cada tabla a lineas
de lista en un .md temporal (el PRINT.md fuente no se toca)."""
import os
import re
import tempfile
from gen_a1_a2_clases_pdfs import md_to_pdf

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(D, 'VERSION_2', 'B1_4H', 'REFUERZO_FINAL_2026-12')
GUIAS = os.path.join(BASE, 'GUIAS')
os.makedirs(GUIAS, exist_ok=True)


def _tables_to_lists(md_text):
    out, header = [], None
    for line in md_text.split('\n'):
        s = line.strip()
        if s.startswith('|') and s.endswith('|'):
            cells = [c.strip() for c in s.strip('|').split('|')]
            if all(re.fullmatch(r':?-{3,}:?', c) for c in cells):
                continue
            if header is None:
                header = cells
                out.append('**' + ' · '.join(cells) + '**')
            else:
                out.append('- ' + ' · '.join(cells))
            continue
        header = None
        out.append(line)
    return '\n'.join(out)


def render(md_name, pdf_path):
    src = os.path.join(BASE, md_name)
    with open(src, encoding='utf-8') as f:
        text = _tables_to_lists(f.read())
    fd, tmp = tempfile.mkstemp(suffix='.md')
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        f.write(text)
    try:
        md_to_pdf(tmp, pdf_path)
    finally:
        os.remove(tmp)


for n in (1, 2, 3):
    render(f'REFUERZO_B1_Dia{n}_PRINT.md',
           os.path.join(GUIAS, f'REFUERZO_B1_Dia{n}_GUIA.pdf'))
render('INTERNO_FOCOS_REFUERZO.md', os.path.join(BASE, 'INTERNO_FOCOS_REFUERZO.pdf'))
print('OK: refuerzo B1 dic-2026 (3 guias + nota interna)')
