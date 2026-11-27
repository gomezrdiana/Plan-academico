# -*- coding: utf-8 -*-
"""Plan de seis semanas para el grupo de enero de 2027 — una pagina, uso interno de gerencia.

Salida: recursos/comercial/PLAN_ENERO_2027/PLAN_ENERO_2027_UNA_PAGINA.docx (PDF se exporta con Word).
Documento INTERNO: no circula; roles, no nombres. Las rayas ____ las llena gerencia.
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NARANJA = RGBColor(0xE5, 0x4C, 0x09)
GRIS = RGBColor(0x77, 0x77, 0x77)
CREMA = 'FFF8E7'
OUT = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\PLAN_ENERO_2027'
os.makedirs(OUT, exist_ok=True)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    el = OxmlElement('w:shd'); el.set(qn('w:val'), 'clear'); el.set(qn('w:fill'), color)
    tcPr.append(el)


doc = Document()
for s in doc.sections:
    s.top_margin = Cm(1.0); s.bottom_margin = Cm(0.9); s.left_margin = Cm(1.6); s.right_margin = Cm(1.6)
doc.styles['Normal'].font.name = 'Calibri'
doc.styles['Normal'].font.size = Pt(9.5)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('ENERO 2027 — PLAN DE SEIS SEMANAS'); r.bold = True; r.font.size = Pt(15); r.font.color.rgb = NARANJA
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Documento interno de gerencia · no circula · 27/11/2026 · la decisión la toma el número, no las ganas')
r.font.size = Pt(9); r.font.color.rgb = GRIS


def sec(txt):
    p = doc.add_paragraph(); r = p.add_run(txt); r.bold = True; r.font.size = Pt(11.5); r.font.color.rgb = NARANJA
    p.paragraph_format.space_before = Pt(5); p.paragraph_format.space_after = Pt(1)


def item(txt, bold=False):
    p = doc.add_paragraph(); r = p.add_run(txt); r.font.size = Pt(9.5); r.bold = bold
    p.paragraph_format.space_after = Pt(1)


# ---- LA REGLA (caja crema) ----
t = doc.add_table(rows=1, cols=1); t.style = 'Table Grid'
c = t.rows[0].cells[0]; shd(c, CREMA)
c.paragraphs[0].add_run('LA REGLA').bold = True
for txt in [
    'Meta: ______ matrículas pagadas para el grupo de enero de 2027, antes del viernes 18 de diciembre de 2026.',
    'El número lo fija el punto de equilibrio del mes (arriendo + nómina + servicios) dividido por la cuota promedio. Se escribe aquí el lunes 30/11 y no se mueve.',
    'Si se cumple: la academia sigue y el grupo arranca el ____ de enero de 2027. Si no se cumple: el 18/12 se activa el cierre ordenado con el abogado.',
    'Hasta el 18/12 nadie oye la palabra cierre: ni estudiantes, ni profesores, ni empresas.',
]:
    pp = c.add_paragraph(); rr = pp.add_run(txt); rr.font.size = Pt(9.5)

# ---- CANALES ----
sec('DÓNDE ESTÁ LA PLATA, EN ESTE ORDEN')
item('1. Lo que ya está caliente en el tablero de alianzas (octubre y noviembre): Coopetel (su Consejo de Administración decidía el 27/11; piden un porcentaje por asociado: lo define gerencia en la reunión), Fecolsa (propuesta en Bogotá para aprobación), Colegio Las Américas (comité académico; espacio con padres por autorizar), CIME y La Muela (propuesta enviada, sin respuesta). Correo de seguimiento de gerencia el lunes 30/11 y llamada 48 horas después. Borradores listos en Gmail.', bold=True)
item('   Segunda tanda, miércoles 2/12, con el mismo correo: Fonalmar (propuesta enviada), Corfeinco (170 asociados; propuesta para escalar a Bogotá), Crediservir, Upeco y Santur (reunión hecha, propuesta por enviar). Correos en la hoja EMPRESAS del tablero.')
item('2. Cajasan (convenio vigente): la Unidad de Alianzas pidió en agosto actualizar los datos de la alianza y nadie respondió. Un solo correo: datos al día + pedir espacio en sus actividades o boletín de diciembre para el grupo de enero. Borrador listo en Gmail.')
item('3. Comultrasan (aliada, nunca activada): la gerente de agencia visitada el 4/11 quedó en socializar el programa de referidos con los demás gerentes. Correo de gerencia pidiéndole el contacto que coordina actividades para asociados y una reunión de 20 minutos. Borrador listo en Gmail. Si el 4/12 no hay nombre, se deja.')
item('4. Contacto en la UTS: reunión para presentar Heiiu Student Partner y el grupo de enero a sus estudiantes. Fecha pedida: ____/12.')
item('5. Estudiantes actuales y sus familias: referidos con beca del Fondo y carta Business Partner v4 entregada por el estudiante en la empresa donde trabaja. Nunca en frío.')
item('6. Cartas en frío a gerentes de talento humano: NO en diciembre. Una alianza firmada produce matrículas en dos o tres meses; en estas seis semanas solo cuentan las que ya tienen propuesta o persona adentro.')

# ---- ROLES ----
sec('QUIÉN HACE QUÉ')
item('Gerencia: llamadas y reuniones de los canales 1 a 4; firma de convenios; fija el número el 30/11.')
item('Docente de alianzas: acompaña reuniones y referidos. Primero se firma su anexo; sin anexo, no pacta condiciones ni representa a la academia.')
item('Auxiliar administrativa: lista de leads al día, agenda de citas, respuesta a todo correo en 24 horas, registro de cada contacto en el tablero.')

# ---- CALENDARIO ----
sec('CALENDARIO')
t = doc.add_table(rows=4, cols=2); t.style = 'Table Grid'
filas = [
    ('Semana 1 · 30/11 al 4/12', 'Lunes: fijar el número y la fecha de arranque de enero; enviar los 6 correos. Miércoles y jueves: llamadas de seguimiento. Viernes: referidos activados con los estudiantes actuales; nombre en Comultrasan o se descarta.'),
    ('Semana 2 · 7 al 11/12 (martes 8 festivo)', 'Reuniones de 20 minutos con quien respondió. Cartas de postulación firmadas. Primeras matrículas pagadas del grupo de enero.'),
    ('Semana 3 · 14 al 18/12', 'Cierre de matrículas de diciembre. Viernes 18/12: conteo contra la meta y decisión.'),
    ('Seguimiento fijo', 'Reporte diario de 3 líneas a gerencia (contactos, citas, matrículas). Reunión de 30 minutos lunes y jueves; no se cancela.'),
]
for i, (a, b) in enumerate(filas):
    t.rows[i].cells[0].paragraphs[0].add_run(a).bold = True
    t.rows[i].cells[1].paragraphs[0].add_run(b)
    shd(t.rows[i].cells[0], CREMA)
for row in t.rows:
    row.cells[0].width = Cm(4.6); row.cells[1].width = Cm(12.8)
    for cell in row.cells:
        for pp in cell.paragraphs:
            for rr in pp.runs: rr.font.size = Pt(9)

# ---- REGLAS ----
sec('LO QUE NO SE NEGOCIA EN NINGÚN CORREO NI REUNIÓN')
item('Beca, no descuento. La garantía se dice como está escrita (si cumple su parte y no avanza, se devuelve el valor del nivel); nunca "rápido", "fácil" ni "resultados garantizados". No se promete empleo a nadie. Nada por WhatsApp en frío a empresas: todo por correo y con cita. Las cartas y los convenios los firma gerencia.')

doc.save(os.path.join(OUT, 'PLAN_ENERO_2027_UNA_PAGINA.docx')); print('OK plan')
