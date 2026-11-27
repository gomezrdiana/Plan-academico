# -*- coding: utf-8 -*-
"""Hoja de visita del docente que lidera las alianzas Business y Student Partner (diciembre 2026).

Reemplaza en la practica a PROPUESTA_PILOTO_ALIANZAS_DOCENTE (5/10, 60 dias, tuteo). Por rol, en usted.
El respaldo juridico sigue siendo el ANEXO_PILOTO_ALIANZAS_EMPRESARIALES_DOCENTE_v1 (contratos/).
Salida: recursos/comercial/B2B/HOJA_VISITA_ALIANZAS_DOCENTE_v1.docx (PDF con Word).
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77)
d = Document()
for s in d.sections:
    s.top_margin = Cm(1.2); s.bottom_margin = Cm(1.0); s.left_margin = Cm(1.7); s.right_margin = Cm(1.7)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(10)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


def h(txt, size=12, before=7):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(2)
    r = p.add_run(txt); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAR


def t(txt, bold=False, after=3, size=10, color=None):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    r = p.add_run(txt); r.bold = bold; r.font.size = Pt(size)
    if color: r.font.color.rgb = color


def b(txt, after=1.5):
    p = d.add_paragraph(style='List Bullet'); p.paragraph_format.space_after = Pt(after)
    r = p.add_run(txt); r.font.size = Pt(10)


def chk(txt):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(1.5); p.paragraph_format.left_indent = Cm(0.3)
    r = p.add_run('☐  ' + txt); r.font.size = Pt(10)


def tabla(filas, anchos):
    tb = d.add_table(rows=len(filas), cols=len(filas[0])); tb.style = 'Table Grid'
    for i, fila in enumerate(filas):
        for j, txt in enumerate(fila):
            c = tb.rows[i].cells[j]; c.width = Cm(anchos[j])
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            r = p.add_run(txt); r.font.size = Pt(9)
            if i == 0: r.bold = True; shd(c, 'FFF8E7')
    d.add_paragraph().paragraph_format.space_after = Pt(1)


h('HOJA DE VISITA — ALIANZAS HEIIU BUSINESS PARTNER Y STUDENT PARTNER', 14, before=0)
t('Heiiu English Academy · Para el docente que lidera las alianzas · del 1 al 18 de diciembre de 2026 · Uso interno. '
  'El respaldo de esta hoja es el otrosí del piloto de alianzas firmado con su contrato docente.', color=GRIS, size=9, after=5)

h('1. Qué lleva usted')
t('Dos cartas firmadas por gerencia, con el nombre de la empresa ya puesto. Nunca una carta en blanco ni una condición que no esté aquí.')
t('BUSINESS PARTNER (la empresa premia a su gente sin tocar presupuesto). Lo que usted puede afirmar: la alianza no le cuesta nada a la empresa. '
  'Todo colaborador que presente la carta de postulación de su empresa entra a la beca de convenio del Fondo de Becas Heiiu (columna Transformación: 45% de contado, 36% a cuotas) en el programa completo de A1 a B2. '
  'Además, cada trimestre la empresa elige hasta tres colaboradores para la Beca con el nombre de la empresa: 45% aunque paguen a cuotas, libros incluidos y prioridad de cupo; si todos cumplen, el trimestre siguiente son cinco. '
  'El beneficio cubre también al cónyuge y a los hijos desde los 12 años. La empresa solo firma el convenio, designa un contacto de talento humano y emite las cartas de postulación.', after=3)
t('STUDENT PARTNER (la empresa conoce talento con inglés verificado). Lo que usted puede afirmar: cuando la empresa abra una vacante que requiera inglés, Heiiu le presenta a sus egresados destacados, con nivel certificado por evaluador externo y su video de presentación en inglés. '
  'Sin costo, sin exclusividad y sin ninguna obligación de contratar. La empresa solo indica los perfiles que suele necesitar y un contacto de talento humano. '
  'Nunca se habla de prácticas, pasantías ni aprendices: son egresados para vacantes ordinarias.', after=3)
t('Si la empresa quiere pagar la formación de su equipo (plan empresa): de 3 a 7 cupos usted cierra con la orden estándar a tarifa corporativa, $4.782.800 por cupo del programa completo, de contado o 30% inicial y 3 cuotas. '
  'Ocho cupos o más, clases en la empresa, horarios propios u otros plazos: "eso se lo presenta gerencia; le agendo 20 minutos".', bold=True)

h('2. La visita, en 15 minutos')
tabla([
    ['Min', 'Qué pasa', 'Qué dice usted'],
    ['0-2', 'Quién es Heiiu', 'Academia presencial de Bucaramanga, licencia desde 2012, certificación ICONTEC. La única academia presencial de Bucaramanga con garantía de aprendizaje por escrito: si el estudiante cumple su parte y no avanza, se le devuelve el valor del nivel.'],
    ['2-7', 'Business Partner', 'Entrega la carta. "Si su empresa quiere premiar a su gente sin tocar presupuesto, firmamos la alianza hoy." Las condiciones del punto 1, nada más.'],
    ['7-10', 'Student Partner (solo si hay vitrina lista)', 'Entrega la carta. "Y cuando abra una vacante con inglés, le presentamos a nuestros destacados con video. Usted decide."'],
    ['10-13', 'Preguntas', '"¿Qué cuesta?": nada, es beca del Fondo. "¿Qué ganan ustedes?": estudiantes que llegan recomendados por su jefe. "¿Y el descuento en plata?": no hay descuentos; hay beca con reglas iguales para todos.'],
    ['13-15', 'Cierre obligatorio', 'Convenio estándar firmado por la empresa, o reunión de 20 minutos con gerencia agendada con fecha y hora, o nombre y correo del decisor que falta. Toda visita termina con algo.'],
], [1.1, 3.6, 12.0])

h('3. A quién sí y a quién no')
b('SÍ: empresas donde trabajan nuestros estudiantes y sus familias (la carta la puede llevar el propio estudiante y usted hace la visita); fondos de empleados y cooperativas que no estén en la lista excluida; para Student Partner, clínicas, hoteles, call centers y agencias de turismo.')
b('NO: las empresas que ya están en conversación con la academia (gerencia le entrega la lista antes de la primera visita; en diciembre son las del tablero de alianzas), Cajasan y Comultrasan. Nada en frío por WhatsApp: la primera entrada es visita o correo, y por teléfono solo para agendar.')

h('4. Qué se espera en tres semanas (acumulado)')
tabla([
    ['Qué', 'Viernes 4/12', 'Viernes 11/12', 'Viernes 18/12'],
    ['Empresas contactadas (decisor real, con respuesta)', '3', '6', '9'],
    ['Reuniones hechas con el decisor', '1', '3', '4'],
    ['Convenios firmados por la empresa', '—', '1', '2'],
    ['Reuniones de 20 minutos agendadas con gerencia', '1', '2', '3'],
    ['Matrículas que llegan por una alianza (esto paga comisión)', '—', '—', '1'],
], [9.0, 2.5, 2.5, 2.7])
t('Martes 8 de diciembre es festivo. El viernes 18/12 gerencia revisa el tracker contra esta tabla y define cómo sigue enero.', color=GRIS, size=9)

h('5. Las reglas')
b('Lenguaje de la casa: "beca", nunca "descuento", "gratis" ni "patrocinio". Nada de "rápido", "fácil", empleo, visas ni resultados garantizados; la garantía se dice como está escrita.')
b('No negocia, no cotiza, no promete condiciones distintas de esta hoja. No recibe dinero. Solo firma la empresa; por la academia firma gerencia.')
b('Tracker el mismo día de cada contacto (empresa, decisor, fecha, canal, estado, próximo paso con fecha). Lo que no está en el tracker no existe ni paga comisión.')
b('Reporte diario de 3 líneas a gerencia a las 6:00 p. m.: a quién visitó, reuniones, qué necesita. Revisión de 15 minutos los viernes.')
b('Visitas fuera de sus horas de clase. Sus clases no se tocan.')

h('6. Cómo se le paga (lo dice el otrosí; aquí solo el resumen)')
b('5% del recaudo de cada matrícula nueva que llegue por un convenio con una empresa que usted registró y abrió, durante los 12 meses siguientes a la firma del convenio, cierre quien cierre.')
b('Plan empresa: 5% del recaudo del primer año si lo cierra usted con la orden estándar; 3% si lo agenda y lo cierra gerencia.')
b('Se liquida cada mes, contra cuenta de cobro, cuando el pago ya pasó el plazo legal de retracto.')

h('7. Antes de la primera visita (todo marcado)')
for x in ['Contrato docente v3.1 y otrosí del piloto de alianzas firmados.',
          'Lista de empresas excluidas entregada por gerencia.',
          'En la maleta: cartas Business y Student Partner v4 firmadas, convenio Business Partner v1, carta de postulación, orden del plan empresa, esta hoja.',
          'Student Partner solo se ofrece si gerencia confirmó que hay egresados destacados con video listos.',
          'Tracker instalado con las primeras 10 empresas objetivo escritas.',
          'Ensayo con gerencia aprobado: pasó "¿qué cuesta?", "¿qué ganan?" y "deme el descuento en plata" sin regalar nada.',
          'Horario de visitas definido, sin cruce con clases; hora del reporte diario acordada.']:
    chk(x)

d.add_paragraph()
t('Leído y aceptado:   Docente: ______________________________        Gerencia: ______________________________        Fecha: ____ / 12 / 2026', size=10)

out = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\B2B\HOJA_VISITA_ALIANZAS_DOCENTE_v1.docx'
d.save(out); print('OK', out)
