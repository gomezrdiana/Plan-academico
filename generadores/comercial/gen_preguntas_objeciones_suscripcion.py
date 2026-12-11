# -*- coding: utf-8 -*-
"""Banco de preguntas, objeciones y riesgos del programa por suscripcion (3/12/2026, noche).

Pedido de gerencia: "todas las posibles preguntas para que el financiero, el comercial y todos estemos con las
respuestas claras a posibles objeciones o problemas; sobre todo que no nos saltemos algo negativo para las finanzas".
Cada fila: pregunta, respuesta con lo decidido hoy (DECISIONES_GERENCIA_2026-12-03.md), y estado:
DECIDIDO / PENDIENTE (quien decide) / RIESGO (no esta cubierto en el modelo).
Documento INTERNO, por roles, no circula.
Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/2_FINAL/GERENCIA_Y_FINANZAS/PREGUNTAS_OBJECIONES_RIESGOS_SUSCRIPCION.docx (PDF con Word).
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77); CREMA = 'FFF8E7'
ROJO = 'FBE4E4'; VERDE = 'E8F4E8'; AMAR = 'FFF4CC'
OUT = (r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos'
       r'\PROGRAMA SUBSCRIPCION\2_FINAL\GERENCIA_Y_FINANZAS\PREGUNTAS_OBJECIONES_RIESGOS_SUSCRIPCION.docx')

d = Document()
sec = d.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = sec.page_height, sec.page_width
for s in d.sections:
    s.top_margin = Cm(1.2); s.bottom_margin = Cm(1.0); s.left_margin = Cm(1.5); s.right_margin = Cm(1.5)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(9)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


def h(txt, size=12, before=8):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(2)
    r = p.add_run(txt); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAR


def t(txt, size=9, color=None, center=False, bold=False, after=3):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(txt); r.font.size = Pt(size); r.bold = bold
    if color: r.font.color.rgb = color


def bloque(filas):
    """filas: (pregunta, respuesta, estado). estado empieza por DECIDIDO / PENDIENTE / RIESGO."""
    tb = d.add_table(rows=1, cols=4); tb.style = 'Table Grid'
    anchos = [0.8, 7.0, 13.6, 4.6]
    for j, txt in enumerate(['#', 'Pregunta u objeción', 'Respuesta con lo decidido hoy', 'Estado']):
        c = tb.rows[0].cells[j]; c.width = Cm(anchos[j]); shd(c, CREMA)
        r = c.paragraphs[0].add_run(txt); r.bold = True; r.font.size = Pt(8.5)
    for i, (q, a, e) in enumerate(filas, 1):
        row = tb.add_row()
        for j, txt in enumerate([str(i), q, a, e]):
            c = row.cells[j]; c.width = Cm(anchos[j]); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            r = p.add_run(txt); r.font.size = Pt(8.5)
            if j == 1: r.bold = True
        color = VERDE if e.startswith('DECIDIDO') else (ROJO if e.startswith('RIESGO') else AMAR)
        shd(row.cells[3], color)
    d.add_paragraph().paragraph_format.space_after = Pt(2)


# ================= PORTADA =================
t('PREGUNTAS, OBJECIONES Y RIESGOS — PROGRAMA POR SUSCRIPCIÓN', size=15, color=NAR, center=True, bold=True, after=0)
t('Para el financiero, el comercial, coordinación, experiencia al cliente y los docentes · Documento interno de gerencia · no circula · 3 de diciembre de 2026 (noche)', size=9, color=GRIS, center=True, after=2)
t('Cómo leerlo: verde = ya está decidido y la respuesta es la que se da; amarillo = falta una decisión (dice quién); rojo = algo que el modelo financiero NO tiene cubierto hoy y puede costar plata. '
  'Fuente de las respuestas: DECISIONES_GERENCIA_2026-12-03.md y REPORTE_EJECUTIVO_SUSCRIPCION_v2. Las respuestas al cliente usan solo frases de la sección 5 del reporte.', size=8.5, color=GRIS, after=4)

# ================= 0. LO QUE EL MODELO NO TIENE =================
h('0. Primero lo rojo: lo que el modelo financiero no tiene y puede ser negativo', 12, before=2)
bloque([
    ('Las comisiones de venta no están en el Excel', 'Decidido: 10% de cada cuota los primeros 6 meses (5% si el vendedor tiene básico) y 5% del recaudo 12 meses en alianzas. Equivale a un 5% de los ingresos de suscripción. Ya están en la hoja Arranque_Escalonado (fila de comisiones del 5%); en el P&L a régimen (180 estudiantes, unos $3,6 M al mes) todavía no. El básico de la asesora tiene fila en los fijos de arranque, en cero hasta que gerencia dé el valor.', 'RIESGO parcial. Financiero: comisiones en el P&L a régimen; gerencia: valor del básico.'),
    ('El examen de nivel lo aplica la auxiliar administrativa', 'Decidido el 3/12 noche: el examen es el propio de Heiiu (no hay evaluador internacional ni costo externo) y por ahora lo aplica la auxiliar. A régimen son hasta 60 exámenes al mes con parte oral. Riesgo de calidad y de tiempo de la auxiliar, no de plata.', 'RIESGO operativo. Gerencia: quién califica la parte oral y con qué rúbrica; cuándo pasa a hora cátedra.'),
    ('Impago y deserción asumidos en cero', 'El modelo supone que todos pagan los 12 meses. En el programa actual hay cartera vencida. Si el 10% de las cuotas no entra, el equilibrio sube de 79 a unos 88 estudiantes.', 'RIESGO. Regla operativa: sin pago del periodo no hay reserva de sesiones (el sistema lo bloquea). Financiero: provisión del 5-10%.'),
    ('La caja del pago anual se puede gastar antes de prestarse', 'Un Explorer anual pone $2.990.000 el día 1, pero son 12 meses de servicio. Si enero se paga con esa plata, en el mes 8 ese estudiante no genera ingreso y sí costo. Además, si se retira, hay que devolverle el resto en plata.', 'RIESGO. Regla recomendada: de cada anual se reserva al menos la tercera parte (los últimos 4 meses) en una cuenta aparte; el contador lo registra como ingreso diferido.'),
    ('Devoluciones por retracto y por retiro del anual', 'Retracto: devolver en 15 días a quien se arrepiente en 5 días hábiles. Retiro del anual: se devuelve lo no usado liquidando a tarifa sin permanencia. Ambas salen de caja.', 'RIESGO. Regla: los ingresos de la primera semana de cada estudiante no se tocan hasta que pase el retracto.'),
    ('Costo de la pasarela de pagos', 'Si las cuotas entran por tarjeta, PSE o pasarela, hay una comisión (del orden del 2% al 4% más IVA) que el modelo no tiene. No se puede trasladar al estudiante como recargo.', 'RIESGO. Financiero: definir medio de pago principal (débito automático / transferencia) y meter el costo.'),
    ('Hora cátedra con parrilla fija puede ser relación laboral (gerencia decidió seguir por prestación)', 'Dos docentes con horario fijo de lunes a sábado, 8 horas diarias entre semana y 4 el sábado, cumpliendo instrucciones, parecen trabajadores subordinados aunque el contrato diga prestación de servicios. Si se declara laboral, el costo real es la hora más prestaciones y seguridad social (cerca de 1,5 veces).', 'RIESGO. Abogado laboral: forma de contrato de los docentes de arranque. Financiero: escenario con factor 1,5 sobre la hora cátedra.'),
    ('La deuda acumulada no está en el modelo', 'La proyección de pagos trae unos $130 M por pagar, la mayor parte arriendo de 2025 y 2026, con compromiso de pago en abril. Gerencia decidió que lo paga la noche (~$15 M al mes). Si la noche no da ese monto, la mora cae sobre la caja de la suscripción.', 'RIESGO. Gerencia: recaudo real de la noche y costo de sus docentes; plan B con el arrendador si no alcanza.'),
    ('Capacidad por franja, no total', 'La parrilla de enero aguanta unos 80 estudiantes en total, pero si 50 son A1 de la tarde, no caben en una sesión de 16. Las sesiones que no se pueden ofrecer se reponen: eso es un pasivo.', 'RIESGO. Comercial: cupo de venta por nivel y franja; abrir segunda sesión al pasar de 16 reservados.'),
    ('La mezcla puede ser peor que 60/40', 'Si todos compran Explorer, el ingreso por estudiante baja de $355.000 a $299.000 y el equilibrio sube de 79 a 94.', 'RIESGO. Comercial: vender el Dreamer de frente (examen A2 incluido); financiero: sensibilidad en el Excel.'),
    ('Pauta y costo por matrícula sin dato', 'Con $3 M de pauta y la meta de 60 matrículas en diciembre, el costo por matrícula tendría que ser de $50.000. Septiembre a noviembre tuvieron pauta y cero matrículas.', 'RIESGO. Gestor de pauta: costo por lead y leads por matrícula de los últimos 3 meses antes de confiar en la rampa.'),
    ('IVA y tratamiento tributario de lo nuevo', 'Los servicios de educación de instituciones reconocidas por el Estado están excluidos de IVA. Diplomas, tutorías, exámenes de nivel y libros pueden tener tratamiento distinto.', 'PENDIENTE. Contador: confirmar IVA y retenciones de cada línea antes de facturar.'),
    ('Diciembre y enero con fijos completos', 'Diciembre opera al 55% y enero 17 días, pero arriendo y nómina van completos. Está en el Excel v2. Lo que no está: si el 12/01 arrancan menos de 60, la caja mínima crece (con 30 son $16 M).', 'DECIDIDO (modelo). PENDIENTE: fuente de los $16 M si enero arranca con 30.'),
])

# ================= 1. FINANCIERO =================
h('1. Preguntas del financiero')
bloque([
    ('¿Cuál es el punto de equilibrio?', 'A régimen (modelo completo, 3 planes, 5 docentes de planta, $40 M de fijos): 178 estudiantes. En el arranque real (fijos $20,2 M, dos docentes por hora cátedra, Explorer y Dreamer, comisiones del 5%): 79 estudiantes.', 'DECIDIDO'),
    ('¿Cuántos estudiantes el 12 de enero?', 'Meta: 60 matrículas pagadas. Mínimo para abrir el 12/01: 30 pagadas al 11/01; si no, se abre el 18/01 con lo que haya. El 18/12 ya no es fecha de cierre de la empresa; se sigue vendiendo en diciembre y enero. Con 30, caja mínima $18 M hasta mayo.', 'DECIDIDO (3/12 noche). RIESGO: fuente de esos $18 M sin identificar.'),
    ('¿Cuáles son los fijos de enero y de dónde salen?', 'Arriendo corriente $7,0 M; auxiliar con prestaciones ~$3,0 M y seguridad social de gerencia ~$1,4 M; pauta $3,0 M; contador, plataforma, bancos y equipo $2,8 M; anualidades $0,9 M; comunicaciones $0,3 M. Total $18,3 M más 10% de enero = $20,2 M. El sueldo de gerencia no se paga.', 'DECIDIDO. PENDIENTE: contador confirma su mensual y si el sueldo de gerencia sale de nómina.'),
    ('¿Qué paga la suscripción y qué paga la noche?', 'La suscripción paga la casa (fijos de arriba). La noche (programa de niveles) paga la mora de arriendo, unos $15 M al mes hasta abril.', 'DECIDIDO. PENDIENTE: recaudo real de la noche.'),
    ('¿Cómo se cobran las cuotas?', 'Por periodos mensuales con servicio, 12 por contrato, por adelantado al inicio de cada periodo. Sin pago no hay reserva de sesiones.', 'DECIDIDO (3/12 noche)'),
    ('¿Qué ingresos adicionales hay?', 'Exámenes de nivel a quien no los tiene incluidos: A1 $150.000, A2 $150.000, B1 $200.000, B2 $300.000 (contratos desde el 1/01/2027: $165.000, $165.000, $220.000, $330.000); supletorio $110.000 ($120.000 desde el 1/01); tutoría $50.000 por hora; material de trabajo $50.000 por año (todos); libros opcionales A1 y A2 $215.000, B1 $165.000 (costo $49.000, $41.000 y $21.500). Diplomas y certificados no se cobran.', 'DECIDIDO (5/12)'),
    ('¿Qué pasa con la caja en diciembre de cada año?', 'Cierre del 18/12 a enero: no se cobra al estudiante, el contrato se extiende. Ingresos de diciembre al 55%, fijos completos. El modelo lo incluye.', 'DECIDIDO'),
    ('¿Hay preventa o anticipos?', 'No hay preventa. Hay precio de lanzamiento hasta el 31/12/2026 (planes, exámenes, libros y material, congelados 12 meses para quien firma antes) y pago anual de contado (paga 10, recibe 12).', 'DECIDIDO'),
    ('¿Cuánto cuesta cada docente y cuándo se pasa a planta?', 'Hora cátedra $18.000 desde el 12/01; $20.000 el mes en que cumpla puntualidad, reportes y promedio de 8 por sesión. Parrilla completa de 2 docentes: $6,3 M al mes. Pasa a planta con dos meses seguidos de 100 horas abiertas.', 'DECIDIDO'),
    ('¿Se puede hacer factoring de las facturas de los estudiantes?', 'No. Casi siempre es con recurso: si el estudiante no paga, la academia devuelve la plata. Sí se puede descontar una factura a una empresa (plan empresa). La vía real de caja es el crédito del estudiante con Comultrasan o Cajasan.', 'DECIDIDO'),
    ('¿Qué se reporta al SIET y cuándo?', 'Las tarifas de la suscripción con y sin permanencia, el anual, los libros como otros cobros y los costos 2025-2026, antes del 12/01/2027. Hoy en el SIET solo está el programa de 575 h a $8.696.000.', 'PENDIENTE. Administración.'),
])

# ================= 2. COMERCIAL =================
h('2. Objeciones del cliente y respuesta autorizada (comercial)')
bloque([
    ('"¿Cuánto cuesta?"', 'Se muestran siempre las dos tarifas con el mismo tamaño: contrato 12 meses $299.000 / $439.000 (lanzamiento hasta el 31/12; desde el 1/01 $329.000 / $479.000) y sin permanencia $433.550 / $636.550 (desde el 1/01 $477.050 / $694.550). Anual de contado: paga 10 y recibe 12.', 'DECIDIDO'),
    ('"¿Por qué me amarran 12 meses?"', 'No es amarre: es una tarifa preferencial por contrato a 12 meses. Si prefiere sin permanencia, existe y se le vende. El estudiante marca en un formato cuál eligió, con las dos cifras a la vista.', 'DECIDIDO'),
    ('"¿Y si un mes no pago y vuelvo al siguiente?"', 'Sin permanencia: el mes no pagado (5 días hábiles de plazo) no se debe, pero el contrato termina. Volver es un contrato nuevo al precio vigente ese día: se pierde el precio de lanzamiento; conserva horas, certificados y el kit. Con permanencia: se liquida el beneficio de los meses cursados y también vuelve con contrato nuevo.', 'DECIDIDO (8/12, decisión 48)'),
    ('"¿Y si me retiro a mitad de año?"', 'Se liquida solo el descuento recibido en los meses usados (nunca las cuotas que faltan); la fórmula exacta la fija el contrato. Además tiene 5 días hábiles de retracto con devolución en 15 días, sea como sea que haya contratado.', 'DECIDIDO (fórmula la valida el abogado)'),
    ('"¿Qué certificado me dan?"', 'Certificado Heiiu de conocimientos académicos por cada nivel (A1, A2, B1, B2), programas registrados por la Res. 2253 de 2025, al asistir al menos las horas del nivel, cubrir sus módulos, tener el portafolio al 70% y aprobar el examen Heiiu. Sin tiempo máximo por nivel. Además, un diploma de asistencia por cada 160 horas. El nivel MCER lo acredita solo el examen de nivel.', 'DECIDIDO'),
    ('"¿Me garantizan el A2 o el B2?"', 'No. El Dreamer incluye una presentación del examen de nivel de A2 y el Heiiuer una del B2, si cumple horas, nivel y plazo; el resultado depende del examen. Nunca "homologación", "suficiencia" ni "A2 en 6 meses".', 'DECIDIDO'),
    ('"¿En cuánto tiempo llego a B2?"', 'Es una ruta, no una promesa: a ritmo pleno el Explorer llega a B2 en el mes 12, el Dreamer en el 8. Con la asistencia mínima el Explorer se queda en B1. Se muestra la escalera del reporte.', 'DECIDIDO'),
    ('"¿Tienen garantía de aprendizaje?"', 'La suscripción no. La garantía por escrito es del programa de niveles. No se mezclan.', 'DECIDIDO'),
    ('"No tengo 4 horas seguidas"', 'No las necesita: son sesiones de 2 horas. Explorer hasta 6 por semana (máximo 2 por día), Dreamer hasta 10. Reserva su semana hasta el viernes anterior.', 'DECIDIDO'),
    ('"¿Y si una semana no puedo ir?"', 'No paga nada extra. Las sesiones no usadas no se acumulan. Hay un mínimo de asistencia (Explorer 4 sesiones por semana, Dreamer 8); si no lo cumple, el mes no suma horas para el examen de nivel incluido.', 'DECIDIDO'),
    ('"¿Puedo congelar por viaje o vacaciones?"', 'No hay pausas ni congelamientos por viajes, trabajo o razones personales. Única excepción: incapacidad médica de la EPS de 15 días o más, avisada en 5 días hábiles: sin cuota, el contrato se extiende, tope 45 días al año; si dura más, retoma o termina sin liquidación con devolución de los días pagados no usados (decisiones 42 y 52). El cierre de diciembre se paga en su fecha y sus 24 días se agregan al final (decisión 41).', 'DECIDIDO (7/12)'),
    ('"¿Hay clase de prueba?"', 'No hay clase de prueba. Se ofrece visita a la sede con cita para conocer una sesión desde afuera y la asesoría por llamada.', 'DECIDIDO (regla de la casa)'),
    ('"¿Profesores nativos?" / "¿Sirve para la visa o el trabajo?"', 'No se prometen nativos, empleo, visa ni resultados. Se habla del método, los certificados y el examen de nivel.', 'DECIDIDO (regla de la casa)'),
    ('"¿Me hacen descuento?"', 'No hay descuentos. Hay precio de lanzamiento hasta el 31/12 y pago anual de contado. ¿Aplica el Fondo de Becas a la suscripción? Hoy no está decidido.', 'DECIDIDO (3/12 noche): no aplica en 2027.'),
    ('"¿Puedo cambiar de plan?"', 'Subir de plan en cualquier momento (paga la diferencia desde ese periodo y conserva su fecha de inicio); bajar una sola vez, desde el periodo siguiente, conservando fecha y precio; pierde los beneficios del plan anterior no usados; lo entregado queda (decisión 38, 7/12).', 'DECIDIDO (3/12 noche)'),
    ('"¿Puedo cederle el cupo a alguien?"', 'No. El contrato es personal e intransferible, igual que en el programa de niveles.', 'DECIDIDO (misma regla cl. 17)'),
    ('"Mi hijo es menor de edad"', 'Firma el representante legal. Mismo contrato, misma tarifa.', 'DECIDIDO (abogado redacta)'),
    ('"¿Incluye el libro?"', 'No. Todos reciben la hoja de ruta digital de cada escenario con su reserva; el material de trabajo ($50.000, incluido en Heiiuer) es el kit de bienvenida más esas hojas. El libro del nivel es opcional y recomendado: A1 $215.000, A2 $215.000, B1 $165.000; B2 no tiene libro; cada libro en 2 cuotas con la mensualidad; los tres juntos $500.000 solo pagados de una vez. Se entrega al iniciar el nivel. En el Heiiuer van incluidos. La asesora los vende; si el cliente pregunta, aclara que sin libro también se puede certificar.', 'DECIDIDO (5/12)'),
    ('"¿Y si soy lento? ¿Puedo tomarme el año en el A1?"', 'Sí. No hay tiempo máximo por nivel: cumple el mínimo de asistencia de su plan y avanza a su ritmo; el certificado llega cuando completa horas, módulos, portafolio y examen. Lo único con plazo es el examen incluido en Dreamer y Heiiuer; vencido, lo paga.', 'DECIDIDO (5/12)'),
    ('"¿Cuándo necesito cada libro?"', 'A ritmo pleno: Explorer A1 al entrar, A2 hacia el mes 3, B1 hacia el mes 5. Dreamer: A2 hacia el mes 2, B1 hacia el mes 4. Heiiuer: A2 hacia la semana 4, B1 hacia la semana 8. Cada quien va a su ritmo; el libro se compra al iniciar el nivel.', 'DECIDIDO (5/12)'),
    ('"¿Hay horario de noche o sábado?"', 'Sábado sí: la suscripción es de lunes a viernes de 8 a 12 y de 2 a 6, y los sábados de 8 a 12. Noche no: la noche sigue con el programa de niveles.', 'DECIDIDO (11/12: sábados incluidos)'),
    ('"¿Cuántos alumnos hay por salón?"', 'Hasta 16 por sesión. Es el único dato de cupo que se da, porque consta en el modelo y en el contrato.', 'DECIDIDO'),
    ('"¿Qué es un escenario?"', 'Una situación real simulada (una entrevista, un hotel, una reunión) en la que se practica el contenido del nivel. Nunca "inmersión en escenarios reales".', 'DECIDIDO'),
    ('"¿Puedo pagar el anual a cuotas?"', 'El anual es de contado. Si quiere cuotas, está el plan mensual, o el crédito con Comultrasan o Cajasan a tasa preferencial, con el que la academia recibe el año de contado.', 'DECIDIDO. PENDIENTE: activar el procedimiento con las cooperativas.'),
    ('"¿Y el Heiiuer?"', 'Se vende desde el 12 de enero. Cada banda tiene 4 franjas al día y el Heiiuer usa 3; incluye el examen de B2 si cumple horas y plazo.', 'DECIDIDO (4/12, bandas)'),
    ('"¿La tutoría del Heiiuer es presencial?"', 'Puede ser presencial o virtual, según disponibilidad. Son 4 horas al mes, individuales.', 'DECIDIDO (11/12)'),
    ('"¿Voy a estar en clase con gente de otro nivel?"', 'Las sesiones son por banda: Básica (A1 y A2) o Avanzada (B1 y B2). El escenario es el mismo y cada uno trabaja el contenido de su nivel con su libro y un rol distinto. Nadie de A1 comparte sesión con B2.', 'DECIDIDO (4/12)'),
    ('"Yo ya soy estudiante del programa de niveles, ¿me paso?"', 'Hay casos abiertos (saldos, pagarés, niveles a medias). Falta una regla única de migración: qué se abona, qué se liquida, qué certificado se entrega del programa anterior.', 'DECIDIDO (3/12 noche): lo pagado y no cursado se abona a mensualidades; lo pendiente se paga primero; el contrato anterior cierra a paz y salvo con el certificado del nivel aprobado.'),
    ('"¿Puedo pagar con tarjeta?"', 'Sí, sin recargo: cobrar más por tarjeta está prohibido. El costo de la pasarela lo absorbe la academia y la comisión del asesor se liquida sobre el neto. Nunca se menciona recargo ni "en efectivo" en piezas.', 'DECIDIDO (5/12)'),
    ('"¿Qué pasa si la academia cierra una sesión?"', 'No hay mínimo de reservas: toda sesión publicada se dicta. Si la academia cancela una, el estudiante se reubica sin costo y esa sesión se repone.', 'DECIDIDO (11/12: sin mínimo)'),
])

# ================= 3. ACADEMICO / OPERACION =================
h('3. Preguntas de coordinación, docentes y operación')
bloque([
    ('¿Cómo entra un estudiante nuevo en marzo o en junio y cubre el libro?', 'Decidido el 5/12: sesiones por banda; cada franja es un escenario distinto que cubre módulos concretos del libro de cada nivel; en dos semanas todos los módulos pasan por la parrilla. Cada estudiante tiene su lista de módulos: se le marcan al asistir y reserva los que le faltan. No hay cohorte. Nivel cerrado = horas + módulos + examen. Entra con prueba de ubicación (A1 si empieza de cero).', 'DECIDIDO (5/12). PENDIENTE: docente líder entrega el catálogo y la rotación; gerencia define quién aplica la prueba de ubicación.'),
    ('"¿Hay tareas?"', 'Sí: por sesión, un video corto en inglés y el escrito de la hoja de ruta, que forman el portafolio. Para presentar el examen de nivel el portafolio debe estar al menos al 70%. No hay cobro por no hacer tarea. La formación en virtudes abre cada sesión.', 'DECIDIDO (5/12)'),
    ('"¿Y si la gente no estudia en casa?" (riesgo de deserción)', 'La explicación no se deja a la disciplina del estudiante: los primeros 20 minutos de cada sesión son entrada guiada por el docente (vocabulario, estructura, ejemplos, modelado) y los 100 restantes práctica. La hoja de ruta y la tarea refuerzan, no son requisito para seguir la sesión.', 'DECIDIDO (5/12)'),
    ('¿Cuándo se presenta el examen Heiiu de cada nivel y cómo se pasa al que no quiere pasar?', 'Al completar horas, módulos y portafolio queda habilitado; coordinación lo cita 15 minutos: presenta en la ventana mensual o toma un plan de 4 semanas con los módulos a repetir. El estudiante decide cuándo presenta; mientras no apruebe sigue en su nivel, sin tiempo máximo (decisión 46). Si no aprueba, repite los módulos débiles y vuelve a presentar a las 4 semanas pagando el derecho de examen; sin límite de intentos. Nadie se queda por miedo: el examen decide, y pasar de nivel no cambia salón ni horario.', 'DECIDIDO (5/12). PENDIENTE: coordinación fija la ventana mensual.'),
    ('¿Quién lleva el conteo de sesiones, horas y mínimos?', 'Conteo semanal visible al estudiante. Hace falta la herramienta: reservas, asistencia, horas acumuladas por nivel, diplomas de 160 h y condición del examen de nivel.', 'PENDIENTE. Gerencia quiere una herramienta nueva, lista el 12/01; respaldo: formulario y hoja de la auxiliar.'),
    ('¿Cómo funciona la reserva y el no-show?', 'Reserva hasta el viernes anterior; cambios hasta 24 horas antes. Recomendación: la sesión reservada y no asistida cuenta como usada y como inasistencia.', 'DECIDIDO (3/12 noche): cuenta como usada y como inasistencia; cancelación libre hasta 24 h antes.'),
    ('¿Qué pasa si un docente falta?', 'Dos docentes en la parrilla: uno cubre al otro en la franja; si no, la sesión se repone. Falta el protocolo de reemplazo y quién lo autoriza.', 'PENDIENTE. Coordinación.'),
    ('¿Qué debe cumplir el docente para los $20.000?', 'Las tres del mes: cero llegadas tarde (registro de la auxiliar), reportes y asistencia entregados el mismo día, promedio de 8 o más estudiantes por sesión abierta.', 'DECIDIDO'),
    ('¿Los festivos?', 'No hay clase. El estudiante reserva otro día de la semana dentro de su tope; el contrato no se extiende por festivos (solo por el cierre de diciembre).', 'DECIDIDO (3/12 noche)'),
    ('¿Se mezclan estudiantes de la noche con los de la suscripción?', 'No. La suscripción es de día, lunes a sábado; la noche sigue con el programa de niveles y sus docentes.', 'DECIDIDO'),
    ('¿Qué se le dice a los estudiantes actuales sobre 2027?', 'Nada más allá del grupo de enero. Nada sobre la situación de la empresa. La suscripción se anuncia cuando exista el contrato.', 'DECIDIDO (regla de la casa)'),
])

# ================= 4. LEGAL =================
h('4. Legal y regulatorio')
bloque([
    ('¿Con qué contrato se firma?', 'Contrato propio para la suscripción, construido por el abogado desde el documento de condiciones. El de 34 cláusulas queda para el programa de niveles. Nadie firma antes.', 'PENDIENTE. Abogado.'),
    ('¿Qué lleva toda pieza de publicidad?', 'El pie ETDH: licencia Res. 1683 de 2012, programas registrados Res. 2253 de 2025, tipo de certificado, inspección y vigilancia de la Secretaría de Educación de Bucaramanga. Y solo frases de la sección 5 del reporte.', 'DECIDIDO'),
    ('¿Pagaré?', 'Solo por lo exigible (cuotas vencidas y liquidación), con carta de instrucciones y copia. Nunca en blanco ni por 12 meses.', 'DECIDIDO (abogado redacta)'),
    ('¿Prórroga al vencer los 12 meses?', 'Mes a mes sin costo adicional, con cancelación por el mismo canal de la compra.', 'DECIDIDO (abogado redacta)'),
    ('¿Datos personales en las reservas?', 'Las reservas, asistencias y conteos son datos personales: autorización de tratamiento en el contrato y acceso restringido por rol.', 'PENDIENTE. Abogado: cláusula de datos; administración: quién ve qué.'),
    ('¿La organización por escenarios cabe en el plan de estudios registrado?', 'Consulta escrita a la Secretaría (escenarios dentro del plan registrado y jornada). Mientras tanto se vende sobre los 4 programas registrados.', 'PENDIENTE. Gerencia + abogado.'),
    ('¿La dirección de la sede?', 'La Res. 2253 trae una dirección distinta a la del SIET y de la sede real. Corregir ante la Secretaría.', 'PENDIENTE. Gerencia.'),
    ('¿PQR y cobranza?', 'PQR con respuesta en 15 días hábiles. Cobranza conforme a la Ley 2300 de 2023 (horarios, canales, sin acoso).', 'DECIDIDO (abogado redacta)'),
    ('¿La comisión del vendedor es salario?', 'Si es empleado, sí (prestaciones y seguridad social). Si es contratista, honorarios contra cuenta de cobro. El contador lo define por contrato antes de la primera liquidación.', 'DECIDIDO'),
    ('¿Los diplomas de 160 h pueden traer problemas?', 'No, si nunca se llaman "certificado", no llevan nivel y traen el pie: "Reconocimiento interno de asistencia. No es un certificado de aptitud ocupacional ni acredita nivel de inglés."', 'DECIDIDO'),
])

# ================= 5. LO QUE FALTA, EN ORDEN =================
h('5. Las decisiones que faltan, en el orden en que las necesita el documento de condiciones')
bloque([
    ('Fuente de la caja de enero a abril si se arranca con 30-50', 'Entre $5 M y $18 M. Sin fuente identificada ni recorte posible; se mitiga con anuales de contado y crédito de cooperativas.', 'RIESGO. Gerencia.'),
    ('Básico de la asesora comercial', 'Entra a los fijos de arranque; cambia el equilibrio de 75.', 'PENDIENTE. Gerencia.'),
    ('Beca del Fondo: aplica o no a la suscripción', 'Define qué se le dice a quien pide descuento y a las empresas aliadas.', 'PENDIENTE. Gerencia.'),
    ('Recaudo real de la noche y costo de sus docentes', 'Define si la mora de arriendo queda cubierta hasta abril.', 'PENDIENTE. Gerencia.'),
    ('Forma de contratación de los docentes de arranque', 'Decidido: hora cátedra por prestación, como hoy; el abogado revisa el riesgo laboral de la parrilla fija.', 'PENDIENTE. Abogado laboral.'),
    ('Medio de pago principal y costo de pasarela', 'Va al Excel.', 'PENDIENTE. Financiero.'),
    ('Herramienta de reservas y conteo', 'Sin ella no se puede operar el 12/01.', 'PENDIENTE. Administración.'),
])

d.save(OUT); print('OK', OUT)
