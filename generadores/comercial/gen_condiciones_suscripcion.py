# -*- coding: utf-8 -*-
"""Documento de condiciones del programa por suscripcion (4/12/2026).

Dos salidas en recursos/comercial/productos/PROGRAMA SUBSCRIPCION/2_FINAL/LEGAL/:
 1. CONDICIONES_SUSCRIPCION_HOJA_ESTUDIANTE_v1.docx  -> la hoja que lee y firma el estudiante (externa; usted;
    las dos tarifas con el mismo tamano; casilla de eleccion; pie ETDH). Sin corchetes: rayas ____.
 2. CONDICIONES_SUSCRIPCION_NOTAS_ABOGADO_v1.docx    -> texto base y puntos a validar para el contrato propio (interno).
Fuente: DECISIONES_GERENCIA_2026-12-03.md (32 decisiones). PDF con Word.
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77); CREMA = 'FFF8E7'
BASE = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos\PROGRAMA SUBSCRIPCION\2_FINAL\LEGAL'
PIE_ETDH = ('Global Teacher S.A.S. – Heiiu English Academy. Institución de educación para el trabajo y el desarrollo humano. '
            'Licencia de funcionamiento Res. 1683 de 2012. Programas de inglés Nivel A1, A2, B1 y B2 registrados mediante Res. 2253 del 26/08/2025 '
            'de la Secretaría de Educación de Bucaramanga. Certificado de conocimientos académicos en el área de inglés por nivel. '
            'Institución sujeta a inspección y vigilancia de la Secretaría de Educación de Bucaramanga. '
            'Carrera 27 # 48-49, segundo piso, Bucaramanga · 317 717 3641 · heiiu.com')


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


class Doc:
    def __init__(self, size=10):
        self.d = Document()
        for s in self.d.sections:
            s.top_margin = Cm(1.3); s.bottom_margin = Cm(1.1); s.left_margin = Cm(1.8); s.right_margin = Cm(1.8)
        self.d.styles['Normal'].font.name = 'Calibri'; self.d.styles['Normal'].font.size = Pt(size)
        self.size = size

    def h(self, txt, size=12, before=7):
        p = self.d.add_paragraph(); p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(2)
        r = p.add_run(txt); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAR

    def t(self, txt, bold=False, after=3, size=None, color=None, center=False):
        p = self.d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
        if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(txt); r.bold = bold; r.font.size = Pt(size or self.size)
        if color: r.font.color.rgb = color
        return p

    def n(self, num, txt, after=2):
        p = self.d.add_paragraph(); p.paragraph_format.space_after = Pt(after); p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.first_line_indent = Cm(-0.6)
        r = p.add_run(f'{num}. '); r.bold = True; r.font.size = Pt(self.size)
        r = p.add_run(txt); r.font.size = Pt(self.size)

    def tabla(self, filas, anchos, size=None, bold_first_col=False, header=True):
        tb = self.d.add_table(rows=len(filas), cols=len(filas[0])); tb.style = 'Table Grid'
        for i, fila in enumerate(filas):
            for j, txt in enumerate(fila):
                c = tb.rows[i].cells[j]; c.width = Cm(anchos[j]); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
                r = p.add_run(txt); r.font.size = Pt(size or self.size - 0.5)
                if header and i == 0: r.bold = True; shd(c, CREMA)
                elif j == 0 and bold_first_col: r.bold = True
        self.d.add_paragraph().paragraph_format.space_after = Pt(1)
        return tb

    def caja(self, titulo, lineas, size=None):
        tb = self.d.add_table(rows=1, cols=1); tb.style = 'Table Grid'
        c = tb.rows[0].cells[0]; shd(c, CREMA)
        p = c.paragraphs[0]; r = p.add_run(titulo); r.bold = True; r.font.size = Pt(size or self.size)
        for x in lineas:
            pp = c.add_paragraph(); pp.paragraph_format.space_after = Pt(0); rr = pp.add_run(x); rr.font.size = Pt(size or self.size)
        self.d.add_paragraph().paragraph_format.space_after = Pt(1)


# =====================================================================
# 1. HOJA DEL ESTUDIANTE
# =====================================================================
D = Doc(9); d = D.d
for _s in d.sections:
    _s.top_margin = Cm(1.0); _s.bottom_margin = Cm(0.8); _s.left_margin = Cm(1.5); _s.right_margin = Cm(1.5)
D.t('heiiu', bold=True, size=18, color=NAR, center=True, after=0)
D.t('· english academy ·', size=9, color=GRIS, center=True, after=4)
D.t('CONDICIONES DEL PROGRAMA DE INGLÉS POR SUSCRIPCIÓN', bold=True, size=13, color=NAR, center=True, after=0)
D.t('Versión 1 · vigente desde el 4 de diciembre de 2026 · Este documento resume las condiciones del programa y hace parte del contrato de suscripción. Léalo completo antes de firmar.', size=9, color=GRIS, center=True, after=6)

D.h('1. Qué es el programa')
D.t('Es un programa presencial de inglés con contrato a 12 meses, en el que usted reserva cada semana sus sesiones de práctica de 2 horas. '
    'El contenido corresponde a los programas de inglés Nivel A1, A2, B1 y B2 registrados ante la Secretaría de Educación de Bucaramanga (Res. 2253 de 2025). '
    'Cada sesión se desarrolla como una situación real simulada (una entrevista, un hotel, una reunión de trabajo) en la que se practica el contenido del nivel. '
    'Las sesiones se organizan en dos bandas: Básica (niveles A1 y A2) y Avanzada (niveles B1 y B2). El escenario de la semana es el mismo para la banda y cada estudiante trabaja el contenido de su nivel con su libro. '
    'Su nivel se asigna al ingreso con una prueba de ubicación. Las clases se dictan en la sede, de lunes a viernes, de 8:00 a. m. a 12:00 m. y de 2:00 p. m. a 8:30 p. m., y los sábados de 8:00 a. m. a 12:00 m. Inicio de clases: 12 de enero de 2027.')

D.h('2. Los planes')
D.tabla([
    ['', 'Explorer', 'Dreamer', 'Heiiuer'],
    ['Sesiones de 2 horas por semana', 'hasta 6', 'hasta 10', 'hasta 15'],
    ['Máximo de sesiones por día', '2', '2', '3'],
    ['Horas de clase al mes', 'hasta 48', 'hasta 80', 'hasta 120, más 4 horas de tutoría personal individual (presencial o virtual, según disponibilidad)'],
    ['Mínimo de asistencia por semana', '4 sesiones', '8 sesiones', '10 sesiones'],
    ['Examen de nivel incluido (ver punto 5)', 'Ninguno', 'El examen del nivel A2', 'El examen del nivel B2'],
    ['Diplomas de asistencia por cada 160 horas', 'hasta 3 en el año', 'hasta 5 en el año', 'hasta 9 en el año'],
    ['Libros (ver punto 6)', 'Opcionales, aparte', 'Opcionales, aparte', 'Los tres incluidos'],
], [5.4, 3.6, 3.8, 4.4], bold_first_col=True)

D.h('3. Precios: usted elige entre dos tarifas')
D.t('La tarifa con contrato a 12 meses es una tarifa preferencial. La tarifa sin permanencia le permite retirarse en cualquier momento sin liquidación. Las dos se ofrecen por igual.', after=3)
D.t('Para contratos firmados hasta el 31 de diciembre de 2026 (precio de lanzamiento, que se conserva durante los 12 meses):', bold=True, after=1)
D.tabla([
    ['Plan', 'Contrato a 12 meses (mensual)', 'Sin permanencia (mensual)', 'Pago anual de contado (paga 10 meses, recibe 12)'],
    ['Explorer', '$299.000', '$433.550', '$2.990.000'],
    ['Dreamer', '$439.000', '$636.550', '$4.390.000'],
    ['Heiiuer', '$649.000', '$941.050', '$6.490.000'],
], [2.6, 4.6, 4.6, 5.4], bold_first_col=True)
D.t('Para contratos firmados desde el 1 de enero de 2027:', bold=True, after=1)
D.tabla([
    ['Plan', 'Contrato a 12 meses (mensual)', 'Sin permanencia (mensual)', 'Pago anual de contado (paga 10 meses, recibe 12)'],
    ['Explorer', '$329.000', '$477.050', '$3.290.000'],
    ['Dreamer', '$479.000', '$694.550', '$4.790.000'],
    ['Heiiuer', '$699.000', '$1.013.550', '$6.990.000'],
], [2.6, 4.6, 4.6, 5.4], bold_first_col=True)
D.t('Los valores no incluyen el material de trabajo anual ni los libros (punto 6), ni los exámenes de nivel que no estén incluidos en su plan (punto 5). Formas de pago: transferencia a las cuentas oficiales de la academia, crédito educativo con las entidades aliadas y las demás que le indique su asesor.', size=9, color=GRIS)

D.h('4. Cómo funciona mes a mes')
D.n(1, 'El contrato comprende doce periodos mensuales con servicio. Cada periodo se paga por adelantado, al inicio del periodo. Sin el pago del periodo no es posible reservar sesiones. Sin permanencia, el mes no pagado dentro de los 5 días hábiles siguientes a su fecha termina el contrato (punto 7).')
D.n(2, 'Usted reserva sus sesiones de la semana siguiente hasta el viernes anterior, dentro del tope de su plan y según la parrilla publicada. Puede cambiar una reserva hasta 24 horas antes de la sesión. La sesión reservada y no asistida cuenta como sesión usada y como inasistencia.')
D.n(3, 'Las sesiones no usadas en la semana o en el mes no se acumulan. Si la academia no puede ofrecer una sesión reservada (por ejemplo, por una cancelación de la academia), usted es reubicado sin costo en otra sesión del mismo nivel y esa sesión se repone.')
D.n(4, 'Cada sesión admite hasta 16 participantes.')
D.n(5, 'Tareas y portafolio: cada sesión deja una tarea corta: un video en inglés y el escrito de la hoja de ruta, que se entregan por el canal de la academia y forman su portafolio. Para presentar el examen de un nivel debe tener, además de las horas y los contenidos del nivel, el portafolio con al menos el 70% de las sesiones asistidas con video entregado. No hay cobro por no hacer tarea.')
D.n(6, 'Mínimo de asistencia: el plan tiene un mínimo de sesiones por semana (punto 2). No cumplirlo no genera ningún cobro. En los planes Dreamer y Heiiuer, el mes en que no se cumple el mínimo no suma horas para el examen de nivel incluido. Usted puede ver su conteo semanal de sesiones y horas.')
D.n(7, 'Cierre de fin de año: la academia cierra del 18 de diciembre hasta el inicio de clases de enero, según el calendario publicado. Durante el cierre no se prestan clases; las cuotas se siguen pagando en su fecha y los días del cierre se agregan al final del contrato, así recibe 12 meses completos. Los días festivos no hay clase; usted reserva otro día de esa misma semana dentro de su tope. Semana Santa y mitad de año la academia opera con normalidad.')
D.n(8, 'Cambio de plan: Subir en cualquier momento pagando la diferencia desde ese periodo. Bajar una sola vez en el contrato, en cualquier modalidad, después del primer periodo y con efecto desde el periodo siguiente, conservando la fecha de inicio, los 12 periodos y el precio de lanzamiento; desde el cambio cesan los beneficios del plan anterior (examen incluido no presentado, tutoría, libros y material no entregados); los libros y el kit ya entregados quedan con el estudiante sin cobro ni devolución y los certificados obtenidos conservan su validez. En pago anual: los meses cursados se cuentan a la tarifa mensual de 12 meses del plan anterior, el resto se abona a los meses del nuevo plan y el excedente queda como saldo a favor para exámenes, libros o meses extra, no en dinero.')
D.n(9, 'Al vencer los 12 meses, el contrato continúa mes a mes al mismo valor, sin costo adicional, y usted puede cancelarlo en cualquier momento por el mismo canal por el que contrató.')
D.n(10, 'El contrato es personal e intransferible. Si el estudiante es menor de edad, firma su representante legal. No hay pausas por viajes ni trabajo; la única excepción es una incapacidad médica de la EPS de 15 días o más: no se cobra cuota y el contrato se extiende (tope 45 días al año; si la incapacidad dura más, usted elige retomar o terminar sin liquidación, con devolución de los días pagados y no usados).')

D.h('5. Certificados, diplomas y exámenes de nivel')
D.tabla([
    ['', 'Certificado Heiiu por nivel', 'Diploma de asistencia', 'Examen de nivel'],
    ['Qué es', 'Certificado de conocimientos académicos en el área de inglés del nivel cursado (A1, A2, B1 o B2), programa registrado mediante Res. 2253 de 2025', 'Reconocimiento interno de asistencia por cada 160 horas de práctica cumplidas', 'Examen escrito y oral del nivel, aplicado por un evaluador distinto al docente de sus sesiones. Decide la obtención del certificado'],
    ['Cómo se obtiene', 'Asistiendo al menos las horas del nivel asistidas (A1 90, A2 110, B1 175, B2 200), cubriendo sus contenidos, con el portafolio del nivel al día y aprobando el examen de nivel. Cada estudiante avanza a su ritmo; no hay tiempo máximo por nivel', 'Sumando 160 horas asistidas', 'Se puede presentar al completar las horas del nivel correspondiente, o antes si usted se siente preparado (pagando el derecho de examen); el certificado se expide al completar las horas'],
    ['Costo', 'Sin costo', 'Sin costo', 'Incluido en el plan Dreamer el examen del nivel A2 (200 horas asistidas y nivel cursado en máximo 6 meses desde el inicio) y en el plan Heiiuer el examen del nivel B2 (575 horas asistidas en máximo 12 meses). En los demás casos: A1 $150.000, A2 $150.000, B1 $200.000, B2 $300.000 (contratos firmados desde el 1 de enero de 2027: $165.000, $165.000, $220.000, $330.000)'],
], [2.4, 5.2, 4.2, 5.4], bold_first_col=True, size=9)
D.t('Cuando usted completa las horas, los contenidos y el portafolio de su nivel, coordinación lo cita a una revisión de 15 minutos y le recomienda presentar el examen en la siguiente fecha mensual o, si lo prefiere, un plan de 4 semanas para repasar los contenidos que le falten. Usted decide cuándo presenta; mientras no apruebe sigue en su nivel, sin tiempo máximo. Si no aprueba, coordinación le indica por escrito qué repasar y puede volver a presentarlo después de 4 semanas pagando el derecho de examen; no hay límite de intentos. Pasar de A1 a A2 no cambia su salón ni su horario; de A2 a B1 pasa a la banda Avanzada con los mismos horarios. '
    'El resultado del examen depende del desempeño del estudiante. Día de exámenes fijo cada mes. Reservar el examen obliga a presentarlo (se puede cancelar hasta 24 horas antes); quien no cancela y no va paga el supletorio ($110.000; contratos desde el 1 de enero de 2027: $120.000) para presentarlo de nuevo, aunque fuera incluido, salvo incapacidad médica certificada. '
    'El diploma de asistencia es un reconocimiento interno: no es un certificado de aptitud ocupacional ni acredita nivel de inglés. La academia no certifica niveles del Marco Común Europeo; sus programas están referenciados a él.', size=9, color=GRIS)

D.h('6. Material de trabajo y libros')
D.n(1, 'Material de trabajo: $50.000 (contratos firmados desde el 1 de enero de 2027: $55.000), que se paga al inicio junto con el primer periodo (incluido en el plan Heiiuer). Comprende el kit de bienvenida (morral, cuaderno y lapicero), que recibe en su primera sesión, y la hoja de ruta digital de cada escenario, que recibe con la confirmación de cada reserva: vocabulario, estructura, su rol, lo que debe preparar y la tarea.')
D.n(2, 'Libro del nivel: se adquiere al iniciar cada nivel. A1 $215.000, A2 $215.000, B1 $165.000; el nivel B2 no tiene libro. Cada libro puede pagarse en 2 cuotas junto con la mensualidad y se entrega una vez pagado; en caso de retiro solo se cobran los libros ya entregados. Los tres juntos, pagados de una vez: $500.000. Contratos firmados desde el 1 de enero de 2027: $235.000, $235.000, $180.000; los tres $550.000. En el plan Heiiuer los tres libros están incluidos. El libro se recomienda para aprovechar mejor las sesiones; en todo caso usted recibe la hoja de ruta digital de cada escenario y puede presentar el examen y certificar su nivel.')

d.add_page_break()
D.h('7. Retiro, retracto y permanencia', before=0)
D.n(1, 'Retracto: puede retractarse dentro de los 5 días hábiles siguientes a la firma o al primer pago, sea cual sea la forma en que contrató, y la academia devuelve lo pagado en un plazo máximo de 15 días.')
D.n(2, 'Contrato a 12 meses: si se retira antes de cumplirlos, se liquida únicamente el beneficio recibido por la tarifa preferencial: (tarifa sin permanencia − tarifa con permanencia de su plan) × meses cursados o iniciados. Ejemplo Explorer, retiro en el mes 4: ($433.550 − $299.000) × 4 = $538.200. Nunca se cobran las cuotas que faltan.')
D.n(3, 'Sin permanencia: puede retirarse en cualquier momento avisando por escrito; no hay liquidación. Si un mes no se paga dentro de los 5 días hábiles siguientes a su fecha, no lo debe y el contrato termina. Volver después es un contrato nuevo al precio vigente ese día; conserva sus horas, certificados y material.')
D.n(4, 'Pago anual: en caso de retiro, los meses cursados se liquidan a la tarifa sin permanencia y se devuelve el saldo.')
D.n(5, 'Toda solicitud se presenta por escrito al correo de Experiencia al Cliente y se responde en un plazo máximo de 15 días hábiles.')

D.h('8. Su elección (marque una opción)')
D.tabla([
    ['☐  Contrato a 12 meses', 'Plan: ____________   Valor mensual: $______________'],
    ['☐  Sin permanencia', 'Plan: ____________   Valor mensual: $______________'],
    ['☐  Pago anual de contado', 'Plan: ____________   Valor total: $______________'],
], [5.0, 12.2], header=False)
D.t('Declaro que recibí y leí estas condiciones, que se me presentaron las dos tarifas (con y sin permanencia) con las mismas condiciones de visibilidad y que elegí libremente la opción marcada.', after=6)
D.t('Estudiante: _______________________________   C.C. ____________________   Fecha: ____ / ____ / ________', after=4)
D.t('Representante legal (si aplica): _______________________________   C.C. ____________________', after=4)
D.t('Por la academia: _______________________________', after=6)
D.t(PIE_ETDH, size=7.5, color=GRIS, center=True)
d.save(BASE + r'\CONDICIONES_SUSCRIPCION_HOJA_ESTUDIANTE_v1.docx'); print('OK hoja estudiante')

# =====================================================================
# 2. NOTAS PARA EL ABOGADO
# =====================================================================
D = Doc(10); d = D.d
D.t('CONDICIONES DEL PROGRAMA POR SUSCRIPCIÓN — TEXTO BASE Y PUNTOS A VALIDAR PARA EL CONTRATO', bold=True, size=13, color=NAR, center=True, after=0)
D.t('Documento interno para el abogado · 4 de diciembre de 2026 · Acompaña a CONDICIONES_SUSCRIPCION_HOJA_ESTUDIANTE_v1. '
    'Se necesita un contrato propio para este programa; el contrato de matrícula de 34 cláusulas sigue para el programa de niveles.', size=9, color=GRIS, center=True, after=6)

D.h('1. Lo que ya decidió gerencia y debe quedar en el contrato (no se negocia con el estudiante)')
D.tabla([
    ['Tema', 'Decisión', 'Lo que el abogado valida o redacta'],
    ['Objeto', 'Suscripción a 12 periodos mensuales con servicio para los programas registrados A1-B2 (Res. 2253 de 2025); sesiones de 2 h reservadas semanalmente según parrilla publicada; hasta 16 por sesión.', 'Redacción del objeto sin prometer nivel, resultado ni fecha de certificación.'],
    ['Permanencia', 'Contrato a 12 meses con tarifa preferencial o alternativa sin permanencia al +45%. En retiro anticipado solo se cobra el beneficio recibido; nunca cuotas faltantes. Sin permanencia: el periodo no pagado a 5 días hábiles termina el contrato sin deuda; volver es contrato nuevo al precio del día (decisión 48, 8/12).', 'Fórmula de liquidación ya escrita en el anexo (decisión 54, 8/12): (tarifa sin permanencia − tarifa con permanencia) × meses cursados o iniciados; validar frente a la Ley 1480 art. 41. Lectura recomendada en la revisión SIC: descuento mensual × meses cursados × (meses faltantes ÷ 12). Formato de elección con ambas tarifas a la vista.'],
    ['Pagaré', 'Solo por lo exigible (cuotas vencidas y liquidación), con carta de instrucciones y copia al estudiante. Nunca en blanco por 12 meses.', 'Texto del pagaré y carta de instrucciones.'],
    ['Retracto', '5 días hábiles para todos, también en la sede y de contado (voluntario, decisión 49 del 8/12; igual que el contrato de niveles); devolución en 15 días.', 'Redacción como derecho concedido más allá del art. 47 de la Ley 1480; aviso en el mensaje de venta (Ley 2439 de 2024).'],
    ['Pago anual', 'Paga 10 meses, recibe 12. Retiro: meses cursados a tarifa sin permanencia, se devuelve el resto.', 'Cláusula de liquidación del anual; tratamiento como ingreso diferido lo define el contador.'],
    ['Cobro y reservas', 'Periodo pagado por adelantado; sin pago no hay reserva. Reserva hasta el viernes anterior; cambio hasta 24 h antes; no-show cuenta como sesión usada e inasistencia.', 'Que el bloqueo de reservas por no pago no se lea como sanción; es condición de acceso al servicio.'],
    ['Sesiones no ofrecidas', 'No hay mínimo de reservas: toda sesión publicada se dicta (decisión del 11/12). Si la academia cancela una, reubicación sin costo y reposición.', 'Cláusula de reposición: evitar un pasivo abierto (plazo para usar la reposición).'],
    ['Cierre y festivos', 'Cierre solo diciembre (18/12 a inicio de enero): no se cobra, el periodo se extiende. Festivos: sin clase, reserva otro día de la semana, sin extensión.', 'Calendario anual como anexo del contrato.'],
    ['Prórroga', 'Al vencer los 12 meses, mes a mes sin costo adicional; cancelación por el mismo canal.', 'Ley 1480 art. 43 num. 14 (renovación automática).'],
    ['Cambio de plan', 'Subir siempre; bajar una sola vez desde el periodo siguiente conservando fecha y precio; cesan beneficios del plan anterior; lo entregado queda; anual se reliquida y el excedente es saldo a favor (decisión 38, 7/12).', 'Redacción; que el saldo a favor sin devolución en dinero no se lea como retención indebida (es cambio voluntario del estudiante, no retiro).'],
    ['Certificados y exámenes', 'Certificado de conocimientos académicos por nivel (horas del nivel asistidas + módulos + portafolio 70% + examen aprobado; sin tiempo máximo por nivel), sin costo. Examen de nivel propio de Heiiu aplicado por evaluador distinto al docente; incluido A2 en Dreamer (200 h, 6 meses) y B2 en Heiiuer (575 h, 12 meses); en los demás casos A1 $150.000, A2 $150.000, B1 $200.000, B2 $300.000 (desde el 1/01/2027: $165.000, $165.000, $220.000, $330.000; supletorio $110.000 → $120.000). Diploma interno de 160 h sin costo.', 'Que el contrato no use "externo", "homologación", "suficiencia" ni "MCER certificado". Reporte de estos valores al SIET como costos de certificación antes del 12/01/2027.'],
    ['Sin garantía', 'La suscripción no tiene garantía de aprendizaje.', 'Que ningún texto del contrato ni del anexo de garantía del programa de niveles se aplique por remisión.'],
    ['Libros', 'Aparte, al precio del anexo vigente al firmar, fijo 12 meses (hasta el 31/12/2026: $215.000, $215.000, $165.000, paquete $500.000; desde el 1/01: $235.000, $235.000, $180.000, paquete $550.000); material $50.000 → $55.000.', 'Otros cobros al SIET con los valores desde el 1/01.'],
    ['Menores', 'Firma el representante legal.', 'Cláusula.'],
    ['Datos personales', 'Reservas, asistencia y conteos son datos personales.', 'Autorización de tratamiento y finalidades (reservas, certificación, cobranza).'],
    ['PQR y cobranza', 'Respuesta en 15 días hábiles; cobranza conforme a la Ley 2300 de 2023.', 'Cláusulas.'],
    ['Migración desde el programa de niveles', 'Lo pagado y no cursado se abona a mensualidades; lo pendiente se paga primero; el contrato anterior se cierra a paz y salvo con el certificado del nivel aprobado.', 'Otrosí o acta de terminación del contrato anterior + contrato nuevo.'],
], [3.0, 7.6, 6.6], size=8.5, bold_first_col=True)

D.h('2. Puntos abiertos que el abogado debe resolver antes de la primera firma')
for x in [
    'Fórmula de permanencia definitiva y texto del formato de elección (las dos tarifas con igual visibilidad; el estudiante marca).',
    'Docentes de la parrilla fija por prestación de servicios: riesgo de relación laboral (horario fijo de lunes a sábado). Concepto y, si aplica, forma de contrato alternativa.',
    'Anexo de comisiones de venta: 10% de cada cuota recaudada durante 6 meses (vendedor sin fijo) o 5% (con básico); 10%/5% del pago anual; pago contra recaudo después del retracto; naturaleza salarial u honorarios según contrato.',
    'Otrosí de hora cátedra: $18.000 desde el 12/01/2027; $20.000 el mes en que el docente cumpla puntualidad, reportes y promedio de 8 por sesión; condiciones medibles y no discrecionales.',
    'Texto del diploma de 160 horas con su pie: "Reconocimiento interno de asistencia. No es un certificado de aptitud ocupacional ni acredita nivel de inglés."',
    'Retracto y tasa efectiva anual en el programa financiado actual (contratos vigentes del programa de niveles).',
    'Consulta escrita a la Secretaría de Educación: organización por escenarios dentro del plan de estudios registrado y jornada.',
]:
    p = d.add_paragraph(style='List Bullet'); p.paragraph_format.space_after = Pt(1.5); r = p.add_run(x); r.font.size = Pt(10)

D.h('3. Lo que el contrato no puede decir')
D.t('"Certificado cada 160 horas" · "examen externo" · "homologación MCER" · "examen de suficiencia" · "A2 en 6 meses" o "B2 en 12 meses" · "sin intereses" · "cupos limitados" · "clase de prueba" · recargo por tarjeta · '
    'cualquier promesa de nivel, empleo, visa o resultado · la palabra "descuento" (hay precio de lanzamiento y pago anual, no descuentos).')
d.save(BASE + r'\CONDICIONES_SUSCRIPCION_NOTAS_ABOGADO_v1.docx'); print('OK notas abogado')
