# -*- coding: utf-8 -*-
"""Renderiza los PDFs del vacacional de ninos (7 a 12)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from gen_a1_a2_clases_pdfs import md_to_pdf
sys.path.insert(0, os.path.join(ROOT, 'generadores', 'comercial'))
from gen_hoja_nicho_bloques import build  # dibuja tablas (md_to_pdf no)
D = os.path.join(ROOT, 'recursos', 'comercial', 'productos', 'VACACIONAL_KIDS')
for name in ['FICHA_VACACIONAL_PADRES', 'PLAN_SEMANAS_PROFE', 'MENSAJES_VACACIONAL', 'FICHA_INSCRIPCION_NINO', 'HOJA_VACACIONAL_4_SEMANAS', 'NUMEROS_VACACIONAL_SOCIO', 'BLOQUE_ASISTENTE_VACACIONAL', 'BRIEF_PAUTA_VACACIONAL', 'GUIONES_VIDEOS_VACACIONAL']:
    render = build if name in ('PLAN_SEMANAS_PROFE', 'HOJA_VACACIONAL_4_SEMANAS', 'NUMEROS_VACACIONAL_SOCIO', 'BLOQUE_ASISTENTE_VACACIONAL', 'BRIEF_PAUTA_VACACIONAL', 'GUIONES_VIDEOS_VACACIONAL') else md_to_pdf
    md, pdf = os.path.join(D, name + '.md'), os.path.join(D, name + '.pdf')
    try:
        render(md, pdf)
    except PermissionError:  # PDF abierto: se genera _v2 y luego se regenera sobre el original
        pdf = pdf.replace('.pdf', '_v2.pdf'); render(md, pdf); print('  (abierto, generado _v2)')
    print(name, os.path.getsize(pdf), 'bytes')
