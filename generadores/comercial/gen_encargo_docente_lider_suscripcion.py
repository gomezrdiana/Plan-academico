# -*- coding: utf-8 -*-
"""Encargo de una pagina al docente lider del programa por suscripcion (5/12/2026). Por rol, en usted.

Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/2_FINAL/ACADEMICO/ENCARGO_DOCENTE_LIDER_SUSCRIPCION.docx (PDF con Word).
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77); CREMA = 'FFF8E7'
OUT = (r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos'
       r'\PROGRAMA SUBSCRIPCION\2_FINAL\ACADEMICO\ENCARGO_DOCENTE_LIDER_SUSCRIPCION.docx')

d = Document()
for s in d.sections:
    s.top_margin = Cm(1.2); s.bottom_margin = Cm(1.0); s.left_margin = Cm(1.7); s.right_margin = Cm(1.7)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(9.5)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


def h(txt, size=11, before=6):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(2)
    r = p.add_run(txt); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAR


def t(txt, size=9.5, color=None, center=False, bold=False, after=3):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(txt); r.font.size = Pt(size); r.bold = bold
    if color: r.font.color.rgb = color


def tabla(filas, anchos, size=9):
    tb = d.add_table(rows=len(filas), cols=len(filas[0])); tb.style = 'Table Grid'
    for i, fila in enumerate(filas):
        for j, txt in enumerate(fila):
            c = tb.rows[i].cells[j]; c.width = Cm(anchos[j]); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            r = p.add_run(txt); r.font.size = Pt(size)
            if i == 0: r.bold = True; shd(c, CREMA)
            elif j == 0: r.bold = True
    d.add_paragraph().paragraph_format.space_after = Pt(1)


t('ENCARGO AL DOCENTE LÍDER — PROGRAMA POR SUSCRIPCIÓN', bold=True, size=13.5, color=NAR, center=True, after=0)
t('Heiiu English Academy · Documento interno · 5 de diciembre de 2026 · Entregables para el 12 de enero de 2027', size=9, color=GRIS, center=True, after=6)

t('Usted responde por el diseño académico del programa por suscripción. Lo que gerencia ya decidió y no se discute: sesiones de 2 horas por bandas (Básica: A1 y A2; Avanzada: B1 y B2); cada franja del día es un escenario distinto; el contenido de cada nivel es el del libro oficial y del programa registrado; el certificado es por nivel y exige horas, módulos cubiertos y examen de nivel aprobado; el libro es su herramienta y la del estudiante que lo compre, pero la guía de todos es la hoja de ruta de cada escenario. Lo que usted diseña es cómo eso ocurre en el aula.', after=5)

h('1. Lo que debe entregar, y cuándo', before=2)
tabla([
    ['#', 'Entregable', 'Qué debe tener', 'Fecha'],
    ['1', 'Catálogo de escenarios de cada banda', 'Mínimo 24 escenarios por banda. Para cada uno: nombre, situación, roles, y los módulos del libro de cada nivel que cubre (A1 y A2 en la Básica; B1 y B2 en la Avanzada). Ningún módulo del libro puede quedar sin escenario.', '18/12'],
    ['2', 'Regla de rotación de la parrilla', 'Cómo se asignan los escenarios a las 4 franjas diarias de cada banda para que en dos semanas todos los módulos de cada nivel pasen al menos una vez. Cuatro ciclos de 12 semanas en el año sin repetir escenario.', '18/12'],
    ['3', 'Hoja de ruta por escenario', 'Una o dos páginas: vocabulario, estructura con mini explicación y ejemplos, rol de cada nivel, lo que se prepara, la tarea, y los módulos que cubre. Es lo que recibe todo estudiante; se imprime en la sede.', 'Las 8 primeras el 18/12; el resto del primer ciclo el 8/01'],
    ['4', 'Estructura de la sesión', 'Guion fijo de 120 minutos: 20 de entrada guiada por el docente (vocabulario, estructura, ejemplos, modelado) y 100 de práctica en el escenario con corrección en el uso. Ticket de salida y error paper como hoy.', '18/12'],
    ['5', 'Rol de arranque del A1 que empieza de cero', 'Qué hace y qué se le exige en sus dos primeras semanas dentro de la banda Básica, para que participe sin frenar a los A2.', '18/12'],
    ['6', 'Prueba de ubicación', 'Escrita y oral, 20 minutos, que asigne A1, A2, B1 o B2. Quién la aplica y la rúbrica.', '18/12'],
    ['7', 'Examen de nivel y rúbrica', 'Uno por nivel, escrito y oral, con rúbrica para que lo aplique y califique alguien distinto al docente de la sesión. Formato de la revisión de 15 minutos al habilitarse y del plan de 4 semanas con módulos a repetir; informe escrito de secciones débiles cuando no aprueba.', '8/01'],
    ['8', 'Cierre de ciclo', 'Qué pasa en la semana 12 de cada ciclo: presentación, video o encuentro de las dos bandas. Una página.', '8/01'],
    ['9', 'Tareas, portafolio y VATS', 'Formato de la tarea de cada sesión (video corto en inglés sin leer + escrito de la hoja de ruta), canal de entrega y conteo del portafolio. Calendario de virtudes por quincena para todo 2027, igual para las dos bandas, con el ritual de 5 a 7 minutos dentro de los 20 de entrada, la frase del día, la carta al ingresar y la cápsula a los 30 días.', '18/12'],
], [0.7, 4.0, 10.1, 2.6])

h('2. Las reglas que no se pueden romper')
for x in [
    'Todo escenario está amarrado a módulos del libro. Un escenario "suelto", sin nivel y sin módulos, no entra al catálogo.',
    'La explicación ocurre en la sesión, en los primeros 20 minutos. No se deja a la disciplina del estudiante en casa; la tarea refuerza.',
    'La formación en virtudes, el liderazgo y la autodisciplina no son un adorno: abren cada sesión y se evidencian en el portafolio. Sin portafolio al 70% no hay examen de nivel.',
    'Los documentos del programa no llevan nombres de metodologías ni nombres de estudiantes. Las hojas de ruta son material de la academia.',
    'Los docentes no comunican resultados de exámenes; lo hace coordinación por escrito.',
    'Nada en las hojas ni en el aula promete nivel, tiempo de certificación, empleo ni visa. Se dice "certificado del nivel" y nunca "externo", "homologación" ni "suficiencia".',
]:
    p = d.add_paragraph(style='List Bullet'); p.paragraph_format.space_after = Pt(1.5); r = p.add_run(x); r.font.size = Pt(9.5)

h('3. Cómo se revisa')
t('Reunión de 30 minutos con gerencia los jueves hasta el 8 de enero. El 18 de diciembre se revisan los entregables 1 a 6 y 9 contra esta hoja; lo que no esté se corrige antes del cierre. El 8 de enero se revisan el 3 completo, el 7 y el 8. Con los ocho entregables aprobados se publica la parrilla de la primera semana.', after=6)
t('Recibido:   Docente líder: ______________________________        Gerencia: ______________________________        Fecha: ____ / 12 / 2026', size=9.5)

d.save(OUT); print('OK', OUT)
