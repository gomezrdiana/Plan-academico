# -*- coding: utf-8 -*-
"""Pagina de venta (una hoja horizontal) con los tres planes de la suscripcion, para explicar al cliente (5/12/2026).

Pieza EXTERNA: ambas tarifas con igual visibilidad, sin palabras prohibidas (externo, MCER certificado, homologacion,
suficiencia, rapido, facil, nativos, descuento, sin intereses, cupos limitados, garantia), pie ETDH, linea oficial, sin direccion.
Nombre del plan basico: EXPLORER (propuesta 5/12; se cambia en NOMBRE_BASICO).
Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/2_FINAL/COMERCIAL/PAGINA_VENTA_PLANES_SUSCRIPCION_word.docx (PDF con Word).
LA PIEZA QUE SE ENTREGA es PAGINA_VENTA_PLANES_SUSCRIPCION.pdf, generada desde el .html con Edge; esta version Word es respaldo editable.
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NOMBRE_BASICO = 'Explorer'
NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x66, 0x66, 0x66); BLANCO = RGBColor(0xFF, 0xFF, 0xFF)
CREMA = 'FFF8E7'; NARF = 'E54C09'; AMAR = 'FBC900'; GRISF = 'F2F2F2'
OUT = (r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos'
       r'\PROGRAMA SUBSCRIPCION\2_FINAL\COMERCIAL\PAGINA_VENTA_PLANES_SUSCRIPCION_word.docx')
PIE = ('Global Teacher S.A.S. – Heiiu English Academy · Institución de educación para el trabajo y el desarrollo humano · Licencia Res. 1683 de 2012 · '
       'Programas de inglés Nivel A1, A2, B1 y B2 registrados mediante Res. 2253 del 26/08/2025 de la Secretaría de Educación de Bucaramanga · '
       'Certificado de conocimientos académicos en el área de inglés por nivel · Institución sujeta a inspección y vigilancia de la Secretaría de Educación de Bucaramanga · '
       'Contrato a 12 meses con tarifa preferencial o sin permanencia, a su elección · '
       'Los exámenes de nivel son de la academia y su resultado depende del desempeño · 317 717 3641 · heiiu.com')

d = Document()
sec = d.sections[0]; sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = sec.page_height, sec.page_width
sec.top_margin = Cm(0.9); sec.bottom_margin = Cm(0.7); sec.left_margin = Cm(1.2); sec.right_margin = Cm(1.2)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(9)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


def cell_text(c, lines, size=9, bold_first=False, color=None, center=False, after=0):
    c.paragraphs[0].text = ''
    first = True
    for ln in lines:
        p = c.paragraphs[0] if first else c.add_paragraph()
        p.paragraph_format.space_after = Pt(after)
        if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        b = False; s = size
        if isinstance(ln, tuple):
            ln, b, s = ln
        r = p.add_run(ln); r.font.size = Pt(s); r.bold = b or (bold_first and first)
        if color: r.font.color.rgb = color
        first = False


def t(txt, size=9, color=None, center=False, bold=False, after=2):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(txt); r.font.size = Pt(size); r.bold = bold
    if color: r.font.color.rgb = color


# ---------- encabezado ----------
t('heiiu  · english academy', size=11, color=NAR, bold=True, center=True, after=0)
t('INGLÉS POR SESIONES: ELIGE TU RITMO', size=18, color=NAR, bold=True, center=True, after=0)
t('Programa por suscripción · Sesiones de 2 horas que usted reserva cada semana · Inicio de clases: 12 de enero de 2027', size=9.5, color=GRIS, center=True, after=0)
t('Lunes a viernes, 8:00 a 12:00 y 2:00 a 6:00 · Sábados, 8:00 a 12:00 · La parrilla se amplía con nuevos horarios según la demanda y se anuncia con anticipación.', size=8.5, color=GRIS, center=True, after=5)

# ---------- tres tarjetas ----------
tb = d.add_table(rows=2, cols=3); tb.style = 'Table Grid'
planes = [
    (NOMBRE_BASICO, NARF, 'Para quien tiene pocas horas libres', [
        ('Hasta 6 sesiones por semana (1)', True, 10), 'máximo 2 al día · hasta 48 horas al mes',
        'Mínimo de asistencia: 4 sesiones por semana (2)', 'Examen de nivel: se paga por nivel (3)', 'Libro del nivel (4)', 'Hasta 3 diplomas de asistencia al año (5)']),
    ('Dreamer', AMAR, 'Para quien puede venir casi todos los días', [
        ('Hasta 10 sesiones por semana (1)', True, 10), 'máximo 2 al día · hasta 80 horas al mes',
        'Mínimo de asistencia: 8 sesiones por semana (2)', 'Incluye el examen del nivel A2 (3)', 'Libro del nivel (4)', 'Hasta 5 diplomas de asistencia al año (5)']),
    ('Heiiuer', NARF, 'Para quien quiere darla toda', [
        ('Hasta 15 sesiones por semana (1)', True, 10), 'máximo 3 al día · hasta 120 horas al mes + 4 horas de tutoría personal (presencial o virtual)',
        'Mínimo de asistencia: 10 sesiones por semana (2)', 'Incluye el examen del nivel B2 (3)', 'Libros de A1, A2 y B1 incluidos (4)', 'Hasta 9 diplomas de asistencia al año (5)']),
]
for j, (nombre, color, para, lineas) in enumerate(planes):
    c = tb.rows[0].cells[j]; shd(c, color); c.width = Cm(8.7)
    cell_text(c, [(nombre.upper(), True, 15), (para, False, 9)], color=BLANCO if color == NARF else None, center=True)
    c2 = tb.rows[1].cells[j]; c2.width = Cm(8.7); shd(c2, CREMA if j != 1 else 'FFFBEA')
    cell_text(c2, lineas, size=9, center=True, after=1)
d.add_paragraph().paragraph_format.space_after = Pt(1)

# ---------- precios ----------
t('PRECIOS (6): USTED ELIGE ENTRE DOS TARIFAS, LAS DOS CON LAS MISMAS CONDICIONES DE VISIBILIDAD', size=10, color=NAR, bold=True, after=1)
pt = d.add_table(rows=4, cols=7); pt.style = 'Table Grid'
hdr = ['Plan', 'Contrato 12 meses, mensual\n(firmando hasta el 11/01/2027)', 'Sin permanencia, mensual\n(hasta el 11/01/2027)', 'Anual de contado\n(hasta el 11/01/2027)',
       'Contrato 12 meses, mensual\n(desde el 12/01/2027)', 'Sin permanencia, mensual\n(desde el 12/01/2027)', 'Anual de contado\n(desde el 12/01/2027)']
filas = [[NOMBRE_BASICO, '$299.000', '$433.550', '$2.990.000', '$329.000', '$477.050', '$3.290.000'],
         ['Dreamer', '$439.000', '$636.550', '$4.390.000', '$479.000', '$694.550', '$4.790.000'],
         ['Heiiuer', '$649.000', '$941.050', '$6.490.000', '$699.000', '$1.013.550', '$6.990.000']]
anchos = [2.6, 4.1, 3.9, 3.6, 4.1, 3.9, 3.6]
for j, h in enumerate(hdr):
    c = pt.rows[0].cells[j]; c.width = Cm(anchos[j]); shd(c, CREMA); cell_text(c, [(h, True, 8)], center=True)
for i, fila in enumerate(filas, 1):
    for j, v in enumerate(fila):
        c = pt.rows[i].cells[j]; c.width = Cm(anchos[j]); cell_text(c, [(v, j == 0 or True, 9.5)], center=(j > 0))
t('Formas de pago: transferencia a las cuentas oficiales de la academia, crédito educativo con las entidades aliadas y las demás que le indique su asesor.', size=8, color=GRIS, after=4)

# ---------- cómo funciona + escalera ----------
two = d.add_table(rows=1, cols=2)
izq, der = two.rows[0].cells; izq.width = Cm(12.6); der.width = Cm(13.4)
cell_text(izq, [
    ('CÓMO FUNCIONA', True, 10),
    '1. Prueba de ubicación: entra en su nivel (A1, A2, B1 o B2) el día que quiera.',
    '2. Cada semana reserva sus sesiones dentro de su plan. Cada sesión es un escenario distinto: una entrevista, un hotel, una reunión de trabajo, entre muchos otros.',
    '3. En cada sesión: 20 minutos de guía del docente y 100 de práctica real, con corrección en el uso. Con cada reserva recibe la hoja de ruta digital del escenario.',
    '4. Completa las horas y los contenidos de su nivel, con su portafolio de videos, y presenta el examen de nivel el día de exámenes del mes. Si aprueba, recibe su certificado y sigue al siguiente nivel con los mismos horarios.',
    '5. Cada 160 horas de práctica recibe un diploma de asistencia. Cada sesión empieza con la virtud de la quincena: aquí se forma el carácter tanto como el inglés.',
], size=8.5, after=1.5)
for p in izq.paragraphs[:1]:
    for r in p.runs: r.font.color.rgb = NAR
cell_text(der, [('SU RUTA: MES EN QUE PUEDE PRESENTAR EL EXAMEN DE CADA NIVEL, SI VA A RITMO PLENO', True, 10)], after=2)
for r in der.paragraphs[0].runs: r.font.color.rgb = NAR
et = der.add_table(rows=5, cols=4); et.style = 'Table Grid'
efilas = [['Nivel (horas)', NOMBRE_BASICO, 'Dreamer', 'Heiiuer'],
          ['A1 (90 h)', 'mes 2', 'mes 2', 'semana 3'],
          ['A2 (110 h)', 'mes 5', 'mes 3', 'mes 2'],
          ['B1 (175 h)', 'mes 8', 'mes 5', 'mes 4'],
          ['B2 (200 h)', 'mes 12', 'mes 8', 'mes 5']]
for i, fila in enumerate(efilas):
    for j, v in enumerate(fila):
        c = et.rows[i].cells[j]; c.width = Cm([3.4, 3.3, 3.3, 3.3][j])
        cell_text(c, [(v, i == 0 or j == 0, 9)], center=(j > 0))
        if i == 0: shd(c, CREMA)
p = der.add_paragraph(); p.paragraph_format.space_before = Pt(2)
r = p.add_run('Es la ruta, no una promesa: cada persona avanza a su ritmo y no hay tiempo máximo por nivel. El examen lo aplica un evaluador distinto a su docente y su resultado depende de su desempeño.'); r.font.size = Pt(8); r.font.color.rgb = GRIS

d.add_paragraph().paragraph_format.space_after = Pt(1)
t('NOTAS', size=8.5, color=NAR, bold=True, after=0)
for n_ in [
    '(1) Las sesiones se reservan cada semana dentro de la parrilla publicada; las no usadas no se acumulan. Si una sesión no alcanza 4 reservas, se le reubica sin costo y la sesión se repone.',
    '(2) El mínimo de asistencia no genera ningún cobro. En Dreamer y Heiiuer, el mes en que no se cumple no suma horas para el examen incluido.',
    '(3) Examen incluido: Dreamer, el del nivel A2 si completa 200 horas asistidas en máximo 6 meses; Heiiuer, el del nivel B2 si completa 575 horas en máximo 12 meses. Fuera del plazo, o en los demás niveles, el derecho de examen es A1 $150.000, A2 $150.000, B1 $200.000, B2 $300.000 (contratos firmados desde el 12 de enero de 2027: $165.000, $165.000, $220.000, $330.000). El certificado del nivel se expide al aprobar el examen, con las horas y los contenidos del nivel completos.',
    '(4) Libros: A1 $215.000, A2 $215.000, B1 $165.000 (el nivel B2 no tiene libro). Cada libro se adquiere al iniciar su nivel y puede pagarse en 2 cuotas con la mensualidad. Los tres juntos, pagados de una vez: $500.000. Contratos firmados desde el 12 de enero de 2027: $235.000, $235.000, $180.000; los tres $550.000. Además, todos reciben la hoja de ruta digital de cada escenario.',
    '(5) El diploma de asistencia es un reconocimiento interno por cada 160 horas de práctica; no es un certificado de aptitud ocupacional ni acredita nivel de inglés.',
    '(6) Los precios de lanzamiento (planes, exámenes, libros y material) se conservan los 12 meses del contrato. Anual de contado: paga 10 meses y recibe 12; en retiro, los meses cursados se liquidan a tarifa sin permanencia y se devuelve el resto. Contrato a 12 meses: en retiro solo se liquida el beneficio recibido por la tarifa preferencial, nunca las cuotas faltantes. Retracto: 5 días hábiles. Material de trabajo $50.000 (contratos firmados desde el 12 de enero de 2027: $55.000; kit de bienvenida y hojas de ruta digitales), incluido en Heiiuer.',
]:
    t(n_, size=7, color=GRIS, after=0)
d.add_paragraph().paragraph_format.space_after = Pt(1)
t(PIE, size=6.5, color=GRIS, center=True)
d.save(OUT); print('OK', OUT)
