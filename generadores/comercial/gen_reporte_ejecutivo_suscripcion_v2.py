# -*- coding: utf-8 -*-
"""Reporte Ejecutivo v2 del programa por suscripcion (academia de ingles por escenarios), 3/12/2026.

Reemplaza al 'Reporte Ejecutivo - Academia de Ingles por Escenarios (2).pdf' (v1, noviembre) aplicando las
decisiones de gerencia de DECISIONES_GERENCIA_2026-12-03.md (sin preventa, inicio 12/01/2027, Heiiuer 120 h,
certificado por nivel + diploma de 160 h, examen de nivel incluido, minimo en dias sin cobro, sin garantia,
pago anual 10x12, cierre vacacional no cobrado, pie de publicidad ETDH).
Documento INTERNO de gerencia: por roles, no circula. Los originales de gerencia (v1) no se tocan.
Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/2_FINAL/GERENCIA_Y_FINANZAS/REPORTE_EJECUTIVO_SUSCRIPCION_v2.docx (PDF con Word).
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77); CREMA = 'FFF8E7'
OUT = (r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos'
       r'\PROGRAMA SUBSCRIPCION\2_FINAL\GERENCIA_Y_FINANZAS\REPORTE_EJECUTIVO_SUSCRIPCION_v2.docx')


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
t('Documento interno de gerencia · no circula · 3 de diciembre de 2026 (v2.1, tarde) · reemplaza al Reporte Ejecutivo v1 de noviembre. '
  'Inicio de clases: martes 12 de enero de 2027. Sesiones por bandas (Básica A1-A2, Avanzada B1-B2); se venden los tres planes desde el inicio.', size=9, color=GRIS, center=True, after=6)

caja('EN UNA FRASE', [
    'La suscripción da acceso, por 12 meses, a los cuatro programas de inglés registrados (A1, A2, B1, B2; Res. 2253 de 2025), '
    'dictados con la metodología de escenarios prácticos, en tres planes que se diferencian por velocidad (horas y días por semana) '
    'y por el examen de nivel incluido. El estudiante recibe un certificado Heiiu al terminar cada nivel y un diploma de asistencia '
    'por cada 160 horas de práctica. El examen de nivel es el propio de Heiiu, aplicado por un evaluador distinto al docente; la academia no certifica nivel MCER.',
])

# ================= 1. QUE CAMBIA =================
h('1. Qué cambia frente a la v1 y por qué')
tabla([
    ['Tema', 'Decía la v1', 'Queda en la v2', 'Por qué'],
    ['Preventa', '30 cupos a $179.000 / $259.000 / $389.000', 'Eliminada', 'Decisión de gerencia; evita precio con fecha y cupo (riesgo SIC)'],
    ['Certificados', '"Certificado de conocimiento académico cada 160 h por escenario" (3 / 5 / 9)', 'Certificado Heiiu por nivel (4, para todo plan) + diploma de asistencia cada 160 h (3 / 5 / 9)', 'El certificado legal sale al culminar un programa registrado; los escenarios no están registrados'],
    ['Examen', '"Homologación MCER", "examen de suficiencia", $150.000 plano', 'Examen de nivel propio de Heiiu (evaluador distinto al docente). Incluido: Dreamer A2, Heiiuer B2, si cumple horas y plazo. Para los demás: A1 $150.000, A2 $150.000, B1 $200.000, B2 $300.000. Se puede presentar cualquier nivel al completar sus horas', 'La academia no certifica nivel MCER (reversado en la entrevista del 3/12 noche)'],
    ['Heiiuer', '124 h/mes (120 + 4 tutoría); "acceso total 6h/6d"', '6 h/día, hasta 6 días/sem, tope 120 h/mes + 4 h tutoría', 'Decisión de gerencia 3/12'],
    ['Asistencia', 'Sin mínimo', 'Mínimo en días por semana, sin cobro; el mes incumplido no suma para el examen', 'Un recargo sería cláusula abusiva (Ley 1480 arts. 42-43)'],
    ['Garantía', 'No la mencionaba', 'La suscripción no tiene garantía de aprendizaje; sigue solo en el programa de niveles', 'Decisión de gerencia'],
    ['Permanencia', 'Contrato 12 meses; alternativa +45%', 'Igual, y en retiro se cobra solo el descuento recibido; pagaré solo por lo exigible', 'Ley 1480 art. 41; cláusulas abusivas'],
    ['Pago anual', 'No existía', 'De contado paga 10 meses y recibe 12', 'Decisión de gerencia'],
    ['Precio de lanzamiento', 'No existía', 'Quien firma hasta el 31/12/2026 paga $299.000 / $439.000 / $649.000 y lo conserva 12 meses; desde el 1/01 rigen $329.000 / $479.000 / $699.000. Exámenes, supletorio, libros y material suben ~10% desde el 1/01 y también quedan congelados 12 meses para quien firma antes (decisión 47). Próxima revisión: octubre de 2027', 'Decisión de gerencia 3/12; fecha publicada y cumplida, sin cupos limitados'],
    ['Calendario', 'Excel: apertura 19-31/01 (11 días)', 'Inicio 12/01/2027; cierre 18/12 al 11/01 no se cobra y no cuenta', 'Decisión de gerencia'],
    ['Unidad de venta', 'Horas por día', 'Sesiones de 2 horas por semana, con tope por día', 'Quien trabaja no tiene 4 horas seguidas; una sesión sí'],
    ['Operación de arranque', 'L-S 8-6, 5 docentes de planta, 12 por salón', 'L-V 8-12 y 2-6 más sábados 8-12, docentes por hora cátedra, hasta 16 por salón, sesiones por banda de niveles, los tres planes desde el 12/01', 'Los costos van detrás de los estudiantes'],
], [2.3, 4.6, 5.6, 5.3])

# ================= 2. PLANES =================
h('2. Los tres planes')
tabla([
    ['', 'Explorer', 'Dreamer', 'Heiiuer'],
    ['Precio de lanzamiento: contrato 12 meses firmado hasta el 31/12/2026', '$299.000', '$439.000', '$649.000'],
    ['   sin permanencia (+45%)', '$433.550', '$636.550', '$941.050'],
    ['   pago anual de contado (paga 10, recibe 12)', '$2.990.000', '$4.390.000', '$6.490.000'],
    ['Precio desde el 1/01/2027: contrato 12 meses', '$329.000', '$479.000', '$699.000'],
    ['   sin permanencia (+45%)', '$477.050', '$694.550', '$1.013.550'],
    ['   pago anual de contado', '$3.290.000', '$4.790.000', '$6.990.000'],
    ['Sesiones de 2 horas por semana', 'hasta 6', 'hasta 10', 'hasta 15'],
    ['Máximo de sesiones por día', '2', '2', '3'],
    ['Tope de horas al mes', '48', '80', '120 + 4 h de tutoría personal (presencial o virtual, según disponibilidad)'],
    ['Mínimo de asistencia (sesiones por semana)', '4', '8', '10'],
    ['Disponible desde', '12/01/2027', '12/01/2027', '12/01/2027 (usa 3 de las 4 franjas diarias de su banda)'],
    ['Si no cumple el mínimo', 'Aviso', 'El mes no suma horas para el examen', 'El mes no suma horas para el examen'],
    ['Contenido', 'Los 4 niveles, A1 a B2', 'Los 4 niveles, A1 a B2', 'Los 4 niveles, A1 a B2'],
    ['Certificados Heiiu por nivel', 'Hasta 4 (los que apruebe)', 'Hasta 4 (los que apruebe)', 'Hasta 4 (los que apruebe)'],
    ['Diplomas de asistencia (160 h) en 12 meses', 'hasta 3', 'hasta 5', 'hasta 9'],
    ['Examen de nivel incluido', 'Ninguno: paga cada examen (A1 y A2 $150.000, B1 $200.000, B2 $300.000)', 'El examen de A2; los demás los paga', 'El examen de B2; los demás los paga'],
    ['Libros', 'Opcionales, aparte (en cuotas)', 'Opcionales, aparte (en cuotas)', 'Los tres incluidos'],
    ['Horario', 'Lunes a viernes, 8 a 12 y 2 a 6; sábados, 8 a 12', 'Lunes a viernes, 8 a 12 y 2 a 6; sábados, 8 a 12', 'Lunes a viernes, 8 a 12 y 2 a 6; sábados, 8 a 12'],
], [5.0, 4.2, 4.3, 4.3], primera_col_bold=True)
t('El estudiante reserva sus sesiones de la semana hasta el viernes anterior, dentro del tope de su plan; cambios hasta 24 horas antes. Las sesiones no usadas no se acumulan, '
  'salvo las que la academia no pudo ofrecer (sesión cerrada, cancelación, festivo), que se reponen. Hasta 16 estudiantes por salón. '
  'Frase del contrato: "hasta 6 sesiones de 2 horas por semana, máximo 2 por día, según la parrilla publicada".', size=9, color=GRIS)

# ================= 3. CERTIFICADOS, DIPLOMAS Y EXAMEN =================
d.add_page_break()
h('3. Certificados, diplomas y examen de nivel: tres cosas distintas', before=0)
tabla([
    ['', 'Certificado Heiiu por nivel', 'Diploma de 160 horas', 'Examen de nivel'],
    ['Qué es', 'Certificado de conocimientos académicos del programa registrado (A1 90 h, A2 110 h, B1 175 h, B2 200 h; Res. 2253 de 2025)', 'Reconocimiento interno de asistencia por cada 160 horas de práctica en escenarios', 'Examen estandarizado aplicado por un evaluador distinto al docente del grupo; su resultado dice el nivel MCER'],
    ['Cómo se obtiene', 'Asistir al menos las horas del nivel asistidas (A1 90, A2 110, B1 175, B2 200), cubrir sus módulos, portafolio al 70% y aprobar el examen Heiiu del nivel. Sin tiempo máximo por nivel: cada quien a su ritmo', 'Sumar 160 horas asistidas (no pagadas)', 'Dreamer: 200 h asistidas + A2 aprobado en máx. 6 meses. Heiiuer: 575 h + B2 aprobado en máx. 12 meses'],
    ['Costo', 'El certificado no se cobra; se cobra el derecho de examen cuando no está incluido', 'Incluido', 'Incluido: A2 en Dreamer, B2 en Heiiuer (con horas y plazo). Para los demás: A1 $150.000, A2 $150.000, B1 $200.000, B2 $300.000. Repetir: después de 4 semanas pagando el derecho de examen; supletorio $110.000 (fecha individual o reserva no presentada)'],
    ['Qué NO puede decir', '"Cada 160 horas", nivel MCER certificado', '"Certificado", nivel A2/B2', '"Homologación", "suficiencia", "A2 en 6 meses"'],
], [2.6, 5.4, 4.6, 5.2], primera_col_bold=True)
t('Pie obligatorio del diploma: "Reconocimiento interno de asistencia. No es un certificado de aptitud ocupacional ni acredita nivel de inglés."', size=9, color=GRIS)

h('Escalera de certificados por nivel: mes en que el estudiante puede obtenerlo', size=10.5, before=4)
tabla([
    ['Certificado (horas acumuladas)', 'Explorer 48 h/mes', 'Dreamer 80 h/mes', 'Heiiuer 120 h/mes', 'Explorer con mínimo (32 h)', 'Dreamer con mínimo (64 h)', 'Heiiuer con mínimo (80 h)'],
    ['A1 (90 h)', 'mes 2', 'mes 2', 'mes 1', 'mes 3', 'mes 2', 'mes 2'],
    ['A2 (200 h)', 'mes 5', 'mes 3', 'mes 2', 'mes 7', 'mes 4', 'mes 3'],
    ['B1 (375 h)', 'mes 8', 'mes 5', 'mes 4', 'mes 12', 'mes 6', 'mes 5'],
    ['B2 (575 h)', 'mes 12', 'mes 8', 'mes 5', 'no alcanza en 12 meses', 'mes 9', 'mes 8'],
], [3.4, 2.3, 2.3, 2.3, 2.6, 2.5, 2.4], primera_col_bold=True)
t('Al vender el Explorer se dice tal cual: a ritmo pleno llega a B2 en el mes 12; con la asistencia mínima se queda en B1. Es la ruta, no una promesa de nivel.', size=9, color=GRIS)

# ================= 4. REGLAS DEL CONTRATO =================
h('4. Reglas del contrato (base del documento de condiciones)')
for x in [
    'Permanencia: contrato a 12 meses con tarifa preferencial, o sin permanencia al +45%. En retiro anticipado se cobra únicamente el descuento recibido (fórmula la valida el abogado), nunca las cuotas que faltan.',
    'Pagaré: solo por lo exigible (cuotas vencidas y liquidación), con carta de instrucciones y copia al estudiante. Nunca en blanco ni por los 12 meses.',
    'Retracto: 5 días hábiles para todos los contratos, también en la sede y de contado (voluntario, decisión 49; la ley solo lo exige a distancia o financiado); devolución en máximo 15 días. La frase va en el contrato y en el mensaje de venta.',
    'Pago anual de contado: paga 10 meses y recibe 12. En retiro, los meses usados se liquidan a tarifa sin permanencia y se devuelve el resto.',
    'Cierre vacacional (18 de diciembre al inicio de clases de enero): no se cobra. Los 12 meses son 12 periodos con servicio.',
    'Mínimo de asistencia en sesiones por semana, sin cobro. Conteo semanal visible al estudiante.',
    'No hay mínimo de reservas: toda sesión publicada se dicta. Si la academia cancela una, reubica al estudiante sin costo y esa sesión se repone.',
    'Cierre vacacional publicado en el calendario anual: no se prestan clases; las 12 cuotas se pagan consecutivas en su fecha y los 24 días del cierre se agregan al final del contrato (decisión 41, 7/12: la caja de enero no se mueve).',
    'Horas no usadas no se acumulan, salvo las que la academia no pudo ofrecer, que se reponen.',
    'Prórroga: al vencer los 12 meses, mes a mes sin costo adicional, con cancelación por el mismo canal de la compra.',
    'Menores de edad: firma el representante legal. Cobranza conforme a la Ley 2300 de 2023. PQR con respuesta en 15 días hábiles.',
    'Sin garantía de aprendizaje. La garantía por escrito sigue solo en el programa de niveles.',
    'Cobro: cada periodo se paga por adelantado; sin pago no hay reserva de sesiones. Sesión reservada y no asistida cuenta como usada y como inasistencia (cancelación libre hasta 24 h antes).',
    'Cambio de plan: subir en cualquier momento pagando la diferencia; bajar una sola vez desde el periodo siguiente, conservando fecha y precio, sin los beneficios del plan anterior no usados (decisión 38). Festivos: no hay clase y el estudiante reserva otro día de esa semana.',
    'El Fondo de Becas no aplica a la suscripción en 2027. Migración desde el programa de niveles: lo pagado y no cursado se abona a mensualidades, lo pendiente se paga primero, el contrato anterior cierra a paz y salvo.',
    'Tarjeta: sin recargo al cliente; el costo de la pasarela lo absorbe la academia y la comisión del asesor se liquida sobre el recaudo neto.',
    'Tareas: por sesión, un video corto en inglés y el escrito de la hoja de ruta. Para presentar el examen de nivel se exige, además de horas y módulos, el portafolio del nivel con al menos el 70% de las sesiones con video. No hay sanción económica por no hacer tarea.',
    'Libros: el docente los usa para el mapa de contenidos; el estudiante los compra si quiere (A1 $215.000, A2 $215.000, B1 $165.000; B2 no tiene libro; los tres $500.000; cada libro en 2 cuotas con la mensualidad; el paquete solo de contado; entrega al iniciar el nivel; en el Heiiuer los tres van incluidos; en la venta no se dice "opcional"). Todos reciben la hoja de ruta de cada escenario en digital, con la reserva. Material de trabajo $50.000 al inicio: kit de bienvenida (tula, cuaderno, lapicero) más las hojas digitales; incluido en el Heiiuer. Libros y material se reportan al SIET como otros cobros.',
    'Quien termina B2 antes del mes 12 sigue en sesiones de práctica de su nivel hasta completar los 12 periodos. El contrato es por 12 meses.',
    'Cierre vacacional: solo diciembre (del 18 de diciembre al inicio de clases de enero). Semana Santa y mitad de año la academia opera con normalidad.',
    'Contrato propio para este programa, construido por el abogado a partir de este documento. El contrato de 34 cláusulas sigue siendo el del programa de niveles.',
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
    ['"Incluye una presentación del examen de nivel A2 (Dreamer) o B2 (Heiiuer) si cumple las condiciones; el resultado depende del examen"', '"Homologación MCER", "examen de suficiencia", "A2 en 6 meses", "B2 en 12 meses"'],
    ['"Tarifa preferencial con contrato a 12 meses, o sin permanencia al +45%"', '"Sin intereses", precios con fecha límite o cupos limitados'],
    ['"Programa de niveles con garantía de aprendizaje por escrito" (solo ese programa)', 'Garantía en la suscripción; resultados prometidos; empleo o visa'],
], [8.9, 8.9])

# ================= 6. ARRANQUE DE ENERO =================
h('6. Arranque de enero: parrilla, docentes, comisiones y caja')
t('Parrilla de lunes a sábado, por BANDAS (decisión del 4/12 con el docente líder): Básica (A1 y A2) y Avanzada (B1 y B2). Cada franja es un escenario distinto del catálogo; dentro de la sesión cada estudiante trabaja el contenido de su nivel con su hoja de ruta y un rol distinto. '
  'Cada banda tiene 4 franjas al día de lunes a viernes y 2 el sábado (8-10 y 10-12), así que un Dreamer usa 2 y un Heiiuer 3. Dos docentes por hora cátedra; el de la banda Avanzada solo cobra las sesiones que abren.', after=3)
tabla([
    ['Hora', 'Docente 1 · Banda Básica (A1 y A2)', 'Docente 2 · Banda Avanzada (B1 y B2)'],
    ['8 a 10', 'Escenario 1 del día', 'Escenario 1 del día'], ['10 a 12', 'Escenario 2 del día', 'Escenario 2 del día'], ['2 a 4', 'Escenario 3 del día', 'Escenario 3 del día'], ['4 a 6', 'Escenario 4 del día', 'Escenario 4 del día'],
], [3.0, 7.4, 7.4])
tabla([
    ['Regla de operación', 'Cómo'],
    ['Sesión que abre', 'Toda sesión publicada, con las reservas que tenga (decisión del 11/12). Costo: la hora cátedra se paga por sesión dictada, tenga 1 o 16 estudiantes'],
    ['Sesión que se llena', 'Al pasar de 16 reservados se abre una segunda a la misma hora, en otro salón, con otro docente por hora cátedra. Con 2 estudiantes la sesión ya se paga'],
    ['Capacidad de la parrilla de enero', 'Unos 80 estudiantes entre Explorer y Dreamer (104 si todos fueran Explorer; 64 si todos fueran Dreamer). Techo físico: 5 salones a la vez'],
    ['Hora cátedra', '$18.000 desde el 12/01/2027 (antes $17.000). $20.000 en cada mes en que el docente cumpla: cero llegadas tarde (registro de la auxiliar), reportes y asistencia entregados el mismo día, y promedio de 8 o más estudiantes por sesión abierta. Un docente completo, a 40 h/semana, recibe unos $3.100.000 al mes a $18.000'],
    ['Paso a planta', 'Cuando un docente complete dos meses seguidos con 100 horas abiertas o más'],
    ['Heiiuer', 'Se vende desde el 12/01: usa 3 de las 4 franjas diarias de su banda. Si una banda se llena, se abre una segunda sesión en la misma franja con otro docente'],
    ['Nivel y contenido', 'El nivel se asigna al ingreso con prueba de ubicación (A1 si empieza de cero). Cada franja es un escenario distinto que cubre módulos concretos del libro de cada nivel; en dos semanas todos los módulos pasan por la parrilla. Cada estudiante tiene su lista de módulos: se le marcan al asistir y reserva los que le faltan. Nivel cerrado = horas + módulos + examen. Sin el catálogo escenario → módulos no hay cómo certificar'],
    ['La sesión', '20 minutos de entrada guiada por el docente (ritual de la virtud, frase del día, vocabulario, estructura, ejemplos, modelado) y 100 de práctica en el escenario con corrección en el uso. La explicación ocurre en la sesión, no se deja a la disciplina del estudiante'],
    ['Cómo se pasa de nivel', 'Lo decide el examen. Al completar horas, módulos y portafolio el estudiante queda habilitado; coordinación lo cita 15 minutos: presenta en la ventana mensual o toma un plan de 4 semanas con los módulos a repetir y tutoría opcional. El estudiante decide cuándo presenta; mientras no apruebe sigue en su nivel, sin tiempo máximo (decisión 46). Si no aprueba, repite los módulos débiles y vuelve a presentar a las 4 semanas pagando el derecho de examen; sin límite de intentos. Día de exámenes fijo al mes. Reservar el examen obliga a presentarlo (cancelación hasta 24 h antes); quien no cancela y no va paga el supletorio ($110.000) para presentarlo de nuevo, aunque fuera incluido, salvo incapacidad médica certificada. De A1 a A2 no cambia de salón; de A2 a B1 cambia de banda'],
    ['Tareas, portafolio y VATS', 'Por sesión: video corto en inglés sin leer y escrito de la hoja de ruta, al portafolio del estudiante. Para presentar el examen de nivel: horas, módulos y portafolio con al menos el 70% de las sesiones con video. Virtud por quincena del calendario de la academia, carta al ingresar, cápsula a los 30 días, ticket de salida y error paper. Sin sanción económica y sin venderlo como garantía'],
], [4.2, 13.6], primera_col_bold=True)

h('Comisiones de venta (anexo para el abogado)', size=10.5, before=4)
tabla([
    ['Quién', 'Comisión', 'Explorer mes a mes', 'Explorer anual de contado'],
    ['Vendedor sin fijo (contratista)', '10% de cada cuota recaudada, los primeros 6 meses; 10% del pago anual', '$179.400 en 6 meses', '$299.000 una vez'],
    ['Vendedor con básico', '5% de cada cuota recaudada, los primeros 6 meses; 5% del pago anual. Meta mínima mensual que pague su básico', '$89.700 en 6 meses', '$149.500 una vez'],
    ['Docente de alianzas (otrosí firmado)', '5% del recaudo durante los 12 meses del contrato del estudiante que llega por un convenio que él abrió, cierre quien cierre', '$179.400 en 12 meses', '$149.500 una vez'],
], [3.6, 7.6, 3.3, 3.3], primera_col_bold=True)
t('Reglas: se paga mes vencido contra recaudo y después de los 5 días hábiles de retracto; del mes 7 en adelante no hay comisión; si el estudiante se retira, la comisión para ese mes; '
  'una venta tiene un solo dueño (el primero que la registró en el tracker); venta con promesa no autorizada no paga comisión; el contador define si la comisión es salario u honorarios según el contrato.', size=9, color=GRIS)

h('Caja: lo que da plata el día de la firma y lo que no', size=10.5, before=4)
tabla([
    ['Vía', 'Sirve', 'Por qué'],
    ['Pago anual de contado (paga 10, recibe 12)', 'Sí', 'Entra el año completo el día 1. Retiro: meses usados a tarifa sin permanencia, se devuelve el resto'],
    ['Crédito del estudiante con Comultrasan o Cajasan (convenios firmados, tasa preferencial)', 'Sí', 'La academia recibe el año de contado; el riesgo de no pago es de la cooperativa. Hay que activar el procedimiento con cada entidad antes del 12/01'],
    ['Factura a empresa (plan empresa) descontada en banco', 'Sí', 'Factura electrónica a una empresa con plazo; se descuenta si hace falta caja antes de los 30-60 días'],
    ['Factoring de facturas de estudiantes', 'No', 'Casi siempre es con recurso: si el estudiante no paga, la academia devuelve la plata y se queda con la cartera. Con retracto o retiro, la factura deja de deberse y el factoring cobra a la academia'],
], [6.0, 1.6, 10.2], primera_col_bold=True)

# ================= 7. OPERACION Y FINANZAS =================
h('7. Finanzas: el modelo a régimen y el arranque real')
t('Operación: lunes a viernes de 8:00 a. m. a 12:00 m. y de 2:00 p. m. a 8:30 p. m., sábados de 8:00 a. m. a 12:00 m., 26 días por mes regular; 5 salones en horas pico y 2-3 en franja valle; '
  '12 estudiantes por salón; capacidad de unos 210 suscriptores activos. 5 docentes de planta (salario base $2.800.000, factor 1,7) en dos turnos '
  'de 42 horas semanales sin horas extras, más hora cátedra a $22.000 para relevos y tutorías. Gastos fijos indirectos: $40.000.000 al mes.', after=3)
fil = [['Rubro (mes regular)', 'Conservador (130 est.)', 'Base (180 est.)', 'Óptimo (210 est.)'],
       ['Suscriptores Explorer / Dreamer / Heiiuer', '65 / 45 / 20', '90 / 63 / 27', '105 / 73 / 32'],
       ['Ingresos (suscripciones + complementarios)'] + [pesos(x) for x in ING],
       ['Costo docente directo'] + ['-' + pesos(x) for x in COSTO],
       ['Gastos fijos (OpEx)'] + ['-' + pesos(OPEX)] * 3,
       ['EBITDA mensual'] + [('-' if x < 0 else '') + pesos(abs(x)) for x in EBITDA],
       ['EBITDA anualizado 2027 (10 meses regulares + enero 17/26 + diciembre 55%)'] + [('-' if x < 0 else '') + pesos(abs(x)) for x in ANUAL]]
tabla(fil, [7.0, 3.6, 3.6, 3.6], primera_col_bold=True)
t('Esa tabla es el modelo a régimen (5 docentes de planta, $40 M de fijos, los tres planes): equilibrio en 178 suscriptores. El arranque real se calcula en la hoja '
  'Arranque_Escalonado del Excel v2 con los fijos de la proyección de pagos de gerencia y docentes por hora cátedra:', size=9, color=GRIS)
tabla([
    ['Arranque de enero (hoja Arranque_Escalonado)', 'Valor'],
    ['Fijos mensuales reales (arriendo $7,0 M, auxiliar y seguridad social $4,4 M, pauta $3,0 M, contador y plataformas $2,8 M, anualidades y comunicaciones $1,2 M), con el 10% de enero', '$20,2 M. No incluye la mora acumulada de 2025-2026, los créditos personales de la proyección ni el básico de la asesora'],
    ['Parrilla completa de 2 docentes por hora cátedra', '$6,3 M al mes a $18.000 (16 h/día, 22 días)'],
    ['Ingreso promedio por estudiante (60% Explorer, 40% Dreamer)', '$355.000'],
    ['Estudiantes para empatar en enero', '79, ya descontadas las comisiones de venta del 5% (sin ellas, 75). Falta sumar el básico de la asesora, celda por llenar'],
    ['Si el 12/01 arrancan 30 y entran 20 por mes', 'Empata en mayo; la caja baja hasta -$18 M'],
    ['Si arrancan 60 y entran 20 por mes', 'Empata en febrero; la caja baja menos de $3 M'],
    ['Meta y mínimo (decisión de gerencia, reversada el 3/12 noche)', 'Meta: 60 matrículas pagadas para el 12/01. El 18/12 ya no es fecha de cierre de la empresa: se sigue vendiendo en diciembre y enero. Mínimo para abrir el 12/01: 30 pagadas al 11/01; si no, se abre el 18/01 con lo que haya. La noche va a la mora de arriendo, no a los fijos. Fuente de la caja si enero arranca corto: sin identificar'],
], [7.2, 10.6], primera_col_bold=True)
t('Complementarios (valores de lanzamiento; desde el 1/01/2027 suben a $165.000 / $165.000 / $220.000 / $330.000, supletorio $120.000, material $55.000, libros $235.000 / $235.000 / $180.000, paquete $550.000): exámenes de nivel $150.000 / $150.000 / $200.000 / $300.000, supletorio $110.000, tutoría $50.000 por hora, material de trabajo $50.000 por año, libros opcionales $215.000 / $215.000 / $165.000. La deuda acumulada de la proyección de pagos no se paga con los márgenes del programa en 2027: es una negociación aparte con el arrendador y el contador.', size=9, color=GRIS)

# ================= 8. PENDIENTES =================
h('8. Qué falta para terminar el documento y arrancar')
tabla([
    ['Quién', 'Qué', 'Para cuándo'],
    ['Gerencia', 'Tarifa sin permanencia: queda en +45% (la revisión SIC la defiende porque cae en el rango del precio histórico por hora). Gerencia mencionó +60%: subirla a $526.400 la saca de ese rango y debilita la defensa. Confirmar 45%', '____ /12'],
    ['Gerencia', 'Aporte neto mensual de los programas de la noche (recaudo de cuotas menos docentes nocturnos): dato para la hoja Arranque_Escalonado', '____ /12'],
    ['Gerencia', 'Fijos de enero: cuáles de los tres grandes (arriendo, nómina administrativa, pauta) se tocan y en cuánto', '____ /12'],
    ['Gerencia', 'Básico de la asesora comercial para los fijos; fuente de la caja si enero arranca con menos de 60; docente líder de planta sí o no', '____ /12'],
    ['Gerencia', 'Herramienta nueva de reservas, asistencia y conteo funcionando el 12/01; mientras tanto, formulario y hoja de la auxiliar', 'antes del 12/01/2027'],
    ['Gerencia', 'Calendario 2027 publicado antes de la primera matrícula: cierre del 18/12/2027 al inicio de clases de enero de 2028; festivos sin clase', 'antes de vender'],
    ['Gerencia + docente líder', 'Parrilla de enero firmada: bloques de 2 horas por nivel, mañana y tarde, y qué docente cubre cada bloque', '____ /12'],
    ['Gerencia', 'Activar con Comultrasan y Cajasan el crédito del estudiante para el programa nuevo (procedimiento, documentos, a quién se envía)', 'antes del 12/01/2027'],
    ['Gerencia + abogado', 'Documento de condiciones y contrato: sesiones y parrilla, permanencia, pagaré, prórroga, menores, retracto, cierre vacacional, texto del diploma; anexo de comisiones; otrosí de hora cátedra $18.000/$20.000 con sus condiciones', 'antes de la primera firma'],
    ['Gerencia + abogado', 'Consulta escrita a la Secretaría de Educación: escenarios dentro del plan de estudios registrado y jornada. (A1/A2 bajo 160 h es de baja prioridad: la propia Secretaría los registró así)', '____ /12'],
    ['Administración', 'Reportar al SIET los costos 2025-2026 y los precios de la suscripción; corregir la dirección de la sede (Res. 2253 vs SIET)', 'antes del 12/01/2027'],
    ['Comercial', 'Corregir en las dos propuestas B2B que citan "Resolución 1581-1131" (es la Res. 2253 de 2025). Todo material nuevo del programa usa solo las frases de la sección 5 y lleva el pie ETDH', 'antes de publicar'],
    ['Docente líder', 'Encargo escrito (ENCARGO_DOCENTE_LIDER_SUSCRIPCION): catálogo de escenarios por banda con módulos por nivel, rotación de dos semanas, hoja de ruta por escenario con mini explicación, estructura 20/100 de la sesión, ciclos de 12 semanas y cierre de ciclo, rol de arranque del A1, prueba de ubicación', 'antes del 12/01/2027'],
    ['Académico', 'Examen Heiiu por nivel con su rúbrica; conteo semanal de sesiones y horas por estudiante', 'antes del 12/01/2027'],
], [3.0, 11.3, 3.5])

# parrafo final minimo: Word exige un parrafo tras la ultima tabla y, si no se controla, abre una pagina en blanco
_p = d.paragraphs[-1]; _p.paragraph_format.space_before = Pt(0); _p.paragraph_format.space_after = Pt(0); _p.paragraph_format.line_spacing = Pt(1)

d.save(OUT); print('OK', OUT)
