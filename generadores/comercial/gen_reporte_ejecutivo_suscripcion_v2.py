# -*- coding: utf-8 -*-
"""Reporte Ejecutivo v2 del programa por suscripcion (academia de ingles por escenarios), 3/12/2026.

Reemplaza al 'Reporte Ejecutivo - Academia de Ingles por Escenarios (2).pdf' (v1, noviembre) aplicando las
decisiones de gerencia de DECISIONES_GERENCIA_2026-12-03.md (sin preventa, inicio 12/01/2027, Heiiuer 120 h,
certificado por nivel + diploma de 160 h, examen externo incluido, minimo en dias sin cobro, sin garantia,
pago anual 10x12, cierre vacacional no cobrado, pie de publicidad ETDH).
Documento INTERNO de gerencia: por roles, no circula. Los originales de gerencia (v1) no se tocan.
Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/REPORTE_EJECUTIVO_SUSCRIPCION_v2.docx (PDF con Word).
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77); CREMA = 'FFF8E7'
OUT = (r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos'
       r'\PROGRAMA SUBSCRIPCION\REPORTE_EJECUTIVO_SUSCRIPCION_v2.docx')


def pesos(n):
    return '$' + f'{int(round(n)):,}'.replace(',', '.')


# ---- numeros del modelo (iguales a la v1: precios y mezcla no cambian) ----
ING = [52836667, 73018333, 85380000]          # ingresos operacionales mes regular
COSTO = [31360667, 32020667, 32482667]         # costo docente directo (valor que arroja el Excel; el PDF v1 traia 30.040.667 en Conservador, inconsistente con su propio Excel)
OPEX = 40000000
EBITDA = [i - c - OPEX for i, c in zip(ING, COSTO)]
# anualizado v2: 10 meses regulares + enero parcial (17 de 26 dias de ingreso, costo completo)
# + diciembre al 55% de ingreso con costo completo. Formula simplificada, igual a la del Excel v2.
ANUAL = [e * 10 + (i * 17 / 26 - c - OPEX) + (i * 0.55 - c - OPEX) for i, c, e in zip(ING, COSTO, EBITDA)]

d = Document()
for s in d.sections:
    s.top_margin = Cm(1.2); s.bottom_margin = Cm(1.0); s.left_margin = Cm(1.6); s.right_margin = Cm(1.6)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(9.5)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


def h(txt, size=11.5, before=6):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(2)
    r = p.add_run(txt); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAR


def t(txt, bold=False, after=3, size=9.5, color=None, center=False):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(txt); r.bold = bold; r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    return p


def b(txt, after=1.5):
    p = d.add_paragraph(style='List Bullet'); p.paragraph_format.space_after = Pt(after)
    r = p.add_run(txt); r.font.size = Pt(9.5)


def tabla(filas, anchos, size=8.5, primera_col_bold=False):
    tb = d.add_table(rows=len(filas), cols=len(filas[0])); tb.style = 'Table Grid'
    for i, fila in enumerate(filas):
        for j, txt in enumerate(fila):
            c = tb.rows[i].cells[j]; c.width = Cm(anchos[j])
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            r = p.add_run(txt); r.font.size = Pt(size)
            if i == 0: r.bold = True; shd(c, CREMA)
            elif j == 0 and primera_col_bold: r.bold = True
    d.add_paragraph().paragraph_format.space_after = Pt(1)


def caja(titulo, lineas):
    tb = d.add_table(rows=1, cols=1); tb.style = 'Table Grid'
    c = tb.rows[0].cells[0]; shd(c, CREMA)
    p = c.paragraphs[0]; r = p.add_run(titulo); r.bold = True; r.font.size = Pt(9.5)
    for x in lineas:
        pp = c.add_paragraph(); pp.paragraph_format.space_after = Pt(0); rr = pp.add_run(x); rr.font.size = Pt(9)
    d.add_paragraph().paragraph_format.space_after = Pt(1)


# ================= PORTADA CORTA =================
t('REPORTE EJECUTIVO v2 — PROGRAMA POR SUSCRIPCIÓN', bold=True, size=15, color=NAR, center=True, after=0)
t('Academia de inglés por escenarios · Heiiu English Academy', size=10, color=GRIS, center=True, after=0)
t('Documento interno de gerencia · no circula · 3 de diciembre de 2026 · reemplaza al Reporte Ejecutivo v1 de noviembre. '
  'Inicio de clases: martes 12 de enero de 2027.', size=9, color=GRIS, center=True, after=6)

caja('EN UNA FRASE', [
    'La suscripción da acceso, por 12 meses, a los cuatro programas de inglés registrados (A1, A2, B1, B2; Res. 2253 de 2025), '
    'dictados con la metodología de escenarios prácticos, en tres planes que se diferencian por velocidad (horas y días por semana) '
    'y por el examen externo incluido. El estudiante recibe un certificado Heiiu al terminar cada nivel y un diploma de asistencia '
    'por cada 160 horas de práctica. El nivel de inglés lo acredita solo el examen externo.',
])

# ================= 1. QUE CAMBIA =================
h('1. Qué cambia frente a la v1 y por qué')
tabla([
    ['Tema', 'Decía la v1', 'Queda en la v2', 'Por qué'],
    ['Preventa', '30 cupos a $179.000 / $259.000 / $389.000', 'Eliminada', 'Decisión de gerencia; evita precio con fecha y cupo (riesgo SIC)'],
    ['Certificados', '"Certificado de conocimiento académico cada 160 h por escenario" (3 / 5 / 9)', 'Certificado Heiiu por nivel (4, para todo plan) + diploma de asistencia cada 160 h (3 / 5 / 9)', 'El certificado legal sale al culminar un programa registrado; los escenarios no están registrados'],
    ['Examen', '"Homologación MCER", "examen de suficiencia"', 'Examen externo de nivel incluido (Dreamer A2, Heiiuer B2) si cumple horas, nivel y plazo', 'La academia no certifica nivel MCER; lo hace el evaluador externo'],
    ['Heiiuer', '124 h/mes (120 + 4 tutoría); "acceso total 6h/6d"', '6 h/día, hasta 6 días/sem, tope 120 h/mes + 4 h tutoría', 'Decisión de gerencia 3/12'],
    ['Asistencia', 'Sin mínimo', 'Mínimo en días por semana, sin cobro; el mes incumplido no suma para el examen', 'Un recargo sería cláusula abusiva (Ley 1480 arts. 42-43)'],
    ['Garantía', 'No la mencionaba', 'La suscripción no tiene garantía de aprendizaje; sigue solo en el programa de niveles', 'Decisión de gerencia'],
    ['Permanencia', 'Contrato 12 meses; alternativa +45%', 'Igual, y en retiro se cobra solo el descuento recibido; pagaré solo por lo exigible', 'Ley 1480 art. 41; cláusulas abusivas'],
    ['Pago anual', 'No existía', 'De contado paga 10 meses y recibe 12', 'Decisión de gerencia'],
    ['Calendario', 'Excel: apertura 19-31/01 (11 días)', 'Inicio 12/01/2027; enero con 17 días hábiles; cierre 18/12 al 11/01 no se cobra', 'Decisión de gerencia'],
], [2.3, 4.6, 5.6, 5.3])

# ================= 2. PLANES =================
h('2. Los tres planes')
tabla([
    ['', 'Beginner', 'Dreamer', 'Heiiuer'],
    ['Precio mensual, contrato 12 meses', '$299.000', '$439.000', '$649.000'],
    ['Sin permanencia (+45%)', '$433.550', '$636.550', '$941.050'],
    ['Pago anual de contado (paga 10, recibe 12)', '$2.990.000', '$4.390.000', '$6.490.000'],
    ['Horas por día', 'hasta 4', 'hasta 4', 'hasta 6'],
    ['Días por semana', 'hasta 3', 'hasta 5', 'hasta 6'],
    ['Tope de horas al mes', '48', '80', '120 + 4 h de tutoría personal'],
    ['Mínimo de asistencia (días por semana)', '2 de 3', '4 de 5', '4 de 6'],
    ['Si no cumple el mínimo', 'Aviso', 'El mes no suma horas para el examen', 'El mes no suma horas para el examen'],
    ['Contenido', 'Los 4 niveles, A1 a B2', 'Los 4 niveles, A1 a B2', 'Los 4 niveles, A1 a B2'],
    ['Certificados Heiiu por nivel', 'Hasta 4 (los que apruebe)', 'Hasta 4 (los que apruebe)', 'Hasta 4 (los que apruebe)'],
    ['Diplomas de asistencia (160 h) en 12 meses', 'hasta 3', 'hasta 5', 'hasta 9'],
    ['Examen externo incluido', 'Ninguno ($150.000 aparte)', 'Una presentación del examen A2', 'Una presentación del examen B2'],
    ['Horario', 'Lunes a sábado, 8:00 a. m. a 6:00 p. m.', 'Lunes a sábado, 8:00 a. m. a 6:00 p. m.', 'Lunes a sábado, 8:00 a. m. a 6:00 p. m.'],
], [5.0, 4.2, 4.3, 4.3], primera_col_bold=True)
t('Las horas no usadas en el mes no se acumulan, salvo las que la academia no pudo ofrecer (cupo lleno, cancelación, festivo), que se reponen. '
  'Máximo 12 estudiantes por salón.', size=9, color=GRIS)

# ================= 3. CERTIFICADOS, DIPLOMAS Y EXAMEN =================
d.add_page_break()
h('3. Certificados, diplomas y examen externo: tres cosas distintas', before=0)
tabla([
    ['', 'Certificado Heiiu por nivel', 'Diploma de 160 horas', 'Examen externo de nivel'],
    ['Qué es', 'Certificado de conocimientos académicos del programa registrado (A1 90 h, A2 110 h, B1 175 h, B2 200 h; Res. 2253 de 2025)', 'Reconocimiento interno de asistencia por cada 160 horas de práctica en escenarios', 'Examen estandarizado aplicado por un evaluador externo; su resultado dice el nivel MCER'],
    ['Cómo se obtiene', 'Cursar las horas del nivel con asistencia mínima del 80% y aprobar el examen Heiiu del nivel', 'Sumar 160 horas asistidas (no pagadas)', 'Dreamer: 200 h asistidas + A2 aprobado en máx. 6 meses. Heiiuer: 575 h + B2 aprobado en máx. 12 meses'],
    ['Costo', 'Incluido, sin derecho de certificación', 'Incluido', 'Una presentación incluida en Dreamer y Heiiuer; $150.000 en los demás casos y para repetir'],
    ['Qué NO puede decir', '"Cada 160 horas", nivel MCER certificado', '"Certificado", nivel A2/B2', '"Homologación", "suficiencia", "A2 en 6 meses"'],
], [2.6, 5.4, 4.6, 5.2], primera_col_bold=True)
t('Pie obligatorio del diploma: "Reconocimiento interno de asistencia. No es un certificado de aptitud ocupacional ni acredita nivel de inglés."', size=9, color=GRIS)

h('Escalera de certificados por nivel: mes en que el estudiante puede obtenerlo', size=10.5, before=4)
tabla([
    ['Certificado (horas acumuladas)', 'Beginner 48 h/mes', 'Dreamer 80 h/mes', 'Heiiuer 120 h/mes', 'Beginner con mínimo (32 h)', 'Dreamer con mínimo (64 h)', 'Heiiuer con mínimo (80 h)'],
    ['A1 (90 h)', 'mes 2', 'mes 2', 'mes 1', 'mes 3', 'mes 2', 'mes 2'],
    ['A2 (200 h)', 'mes 5', 'mes 3', 'mes 2', 'mes 7', 'mes 4', 'mes 3'],
    ['B1 (375 h)', 'mes 8', 'mes 5', 'mes 4', 'mes 12', 'mes 6', 'mes 5'],
    ['B2 (575 h)', 'mes 12', 'mes 8', 'mes 5', 'no alcanza en 12 meses', 'mes 9', 'mes 8'],
], [3.4, 2.3, 2.3, 2.3, 2.6, 2.5, 2.4], primera_col_bold=True)
t('Al vender el Beginner se dice tal cual: a ritmo pleno llega a B2 en el mes 12; con la asistencia mínima se queda en B1. Es la ruta, no una promesa de nivel.', size=9, color=GRIS)

# ================= 4. REGLAS DEL CONTRATO =================
h('4. Reglas del contrato (base del documento de condiciones)')
for x in [
    'Permanencia: contrato a 12 meses con tarifa preferencial, o sin permanencia al +45%. En retiro anticipado se cobra únicamente el descuento recibido (fórmula la valida el abogado), nunca las cuotas que faltan.',
    'Pagaré: solo por lo exigible (cuotas vencidas y liquidación), con carta de instrucciones y copia al estudiante. Nunca en blanco ni por los 12 meses.',
    'Retracto: 5 días hábiles en compras a distancia o financiadas; devolución en máximo 15 días. La frase va en el contrato y en el mensaje de venta.',
    'Pago anual de contado: paga 10 meses y recibe 12. En retiro, los meses usados se liquidan a tarifa sin permanencia y se devuelve el resto.',
    'Cierre vacacional (18 de diciembre al inicio de clases de enero): no se cobra. Los 12 meses son 12 periodos con servicio.',
    'Mínimo de asistencia en días por semana, sin cobro. Conteo semanal visible al estudiante.',
    'Horas no usadas no se acumulan, salvo las que la academia no pudo ofrecer, que se reponen.',
    'Prórroga: al vencer los 12 meses, mes a mes sin costo adicional, con cancelación por el mismo canal de la compra.',
    'Menores de edad: firma el representante legal. Cobranza conforme a la Ley 2300 de 2023. PQR con respuesta en 15 días hábiles.',
    'Sin garantía de aprendizaje. La garantía por escrito sigue solo en el programa de niveles.',
]:
    b(x)

# ================= 5. PUBLICIDAD =================
h('5. Lo que toda pieza de venta debe llevar y lo que no puede decir')
caja('PIE OBLIGATORIO EN TODA PUBLICIDAD (ETDH)', [
    'Global Teacher S.A.S. – Heiiu English Academy. Institución de educación para el trabajo y el desarrollo humano. Licencia de funcionamiento '
    'Res. 1683 de 2012. Programas de inglés Nivel A1, A2, B1 y B2 registrados mediante Res. 2253 del 26/08/2025 de la Secretaría de Educación de Bucaramanga. '
    'Certificado de conocimientos académicos en el área de inglés por nivel. Institución sujeta a inspección y vigilancia de la Secretaría de Educación de Bucaramanga.',
])
tabla([
    ['Sí se puede decir', 'No se puede decir'],
    ['"Programa por escenarios prácticos: cada clase es una situación real simulada"', '"Inmersión en escenarios reales", "aprende rápido / fácil", "nativos"'],
    ['"Certificado Heiiu al terminar cada nivel (A1, A2, B1, B2)"', '"Certificado cada 160 horas", "certificamos A2 / B2"'],
    ['"Diploma de asistencia por cada 160 horas de práctica"', '"Certificado" para el diploma'],
    ['"Incluye una presentación del examen externo de nivel A2 (Dreamer) o B2 (Heiiuer) si cumple las condiciones; el resultado depende del examen"', '"Homologación MCER", "examen de suficiencia", "A2 en 6 meses", "B2 en 12 meses"'],
    ['"Tarifa preferencial con contrato a 12 meses, o sin permanencia al +45%"', '"Sin intereses", precios con fecha límite o cupos limitados'],
    ['"Programa de niveles con garantía de aprendizaje por escrito" (solo ese programa)', 'Garantía en la suscripción; resultados prometidos; empleo o visa'],
], [8.9, 8.9])

# ================= 6. OPERACION Y FINANZAS =================
h('6. Operación y finanzas (sin cambios de fondo frente a la v1)')
t('Operación: lunes a sábado de 8:00 a. m. a 6:00 p. m., 26 días por mes regular; 5 salones en horas pico y 2-3 en franja valle; '
  '12 estudiantes por salón; capacidad de unos 210 suscriptores activos. 5 docentes de planta (salario base $2.800.000, factor 1,7) en dos turnos '
  'de 42 horas semanales sin horas extras, más hora cátedra a $22.000 para relevos y tutorías. Gastos fijos indirectos: $40.000.000 al mes.', after=3)
fil = [['Rubro (mes regular)', 'Conservador (130 est.)', 'Base (180 est.)', 'Óptimo (210 est.)'],
       ['Suscriptores Beginner / Dreamer / Heiiuer', '65 / 45 / 20', '90 / 63 / 27', '105 / 73 / 32'],
       ['Ingresos (suscripciones + complementarios)'] + [pesos(x) for x in ING],
       ['Costo docente directo'] + ['-' + pesos(x) for x in COSTO],
       ['Gastos fijos (OpEx)'] + ['-' + pesos(OPEX)] * 3,
       ['EBITDA mensual'] + [('-' if x < 0 else '') + pesos(abs(x)) for x in EBITDA],
       ['EBITDA anualizado 2027 (10 meses regulares + enero 17/26 + diciembre 55%)'] + [('-' if x < 0 else '') + pesos(abs(x)) for x in ANUAL]]
tabla(fil, [7.0, 3.6, 3.6, 3.6], primera_col_bold=True)
t('Punto de equilibrio mensual: 178 suscriptores. Sin preventa no hay caja anticipada: el arranque de enero requiere capital de trabajo para los gastos fijos '
  'del cierre vacacional. Complementarios: examen externo $150.000, supletorio $110.000, tutoría $50.000 por hora. Detalle en Modelo_Financiero_Academia_Escenarios_2027_v2.xlsx.', size=9, color=GRIS)

# ================= 7. PENDIENTES =================
h('7. Pendientes antes de vender')
tabla([
    ['Quién', 'Qué', 'Para cuándo'],
    ['Gerencia', 'Libros: se usan como contenido de cada nivel; decidir si se cobran aparte (como hoy) o van incluidos en algún plan', '____ /12'],
    ['Gerencia', 'Quien termina B2 antes del mes 12: cierra el contrato pagando solo los meses usados, o sigue con práctica libre', '____ /12'],
    ['Gerencia + abogado', 'Documento de condiciones y contrato: fórmula de permanencia, pagaré, prórroga, menores, retracto, texto del diploma', 'antes de la primera firma'],
    ['Gerencia + abogado', 'Consulta escrita a la Secretaría de Educación: escenarios dentro del plan registrado, certificado parcial, jornada sabatina, A1/A2 bajo 160 h', '____ /12'],
    ['Administración', 'Reportar al SIET los costos 2025-2026 y los precios de la suscripción; corregir la dirección de la sede (Res. 2253 vs SIET)', 'antes del 12/01/2027'],
    ['Comercial', 'Sacar de todo material "certificado cada 160 horas", "suficiencia", "homologación" y "Resolución 1581-1131"; poner el pie de la sección 5', 'antes de publicar'],
    ['Académico', 'Mapa de escenarios por nivel sobre el libro oficial; examen Heiiu por nivel; conteo semanal de horas y días por estudiante', 'antes del 12/01/2027'],
], [3.0, 11.3, 3.5])

d.save(OUT); print('OK', OUT)
