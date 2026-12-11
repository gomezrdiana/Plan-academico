# -*- coding: utf-8 -*-
"""Cuadro de decisiones del programa por suscripcion: solo lo decidido, en una tabla facil de leer (4/12/2026).

Resume DECISIONES_GERENCIA_2026-12-03.md (la bitacora completa, con fuentes y pendientes, sigue siendo el .md).
Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/2_FINAL/GERENCIA_Y_FINANZAS/DECISIONES_SUSCRIPCION_CUADRO.docx (PDF con Word).
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77); CREMA = 'FFF8E7'
OUT = (r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos'
       r'\PROGRAMA SUBSCRIPCION\2_FINAL\GERENCIA_Y_FINANZAS\DECISIONES_SUSCRIPCION_CUADRO.docx')

d = Document()
for s in d.sections:
    s.top_margin = Cm(1.0); s.bottom_margin = Cm(0.9); s.left_margin = Cm(1.4); s.right_margin = Cm(1.4)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(9.5)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(0)
r = p.add_run('PROGRAMA POR SUSCRIPCIÓN — LO QUE QUEDÓ DECIDIDO'); r.bold = True; r.font.size = Pt(14); r.font.color.rgb = NAR
p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(6)
r = p.add_run('Decisiones de gerencia del 3 y 4 de diciembre de 2026 · Documento interno · Inicio de clases: martes 12 de enero de 2027'); r.font.size = Pt(9); r.font.color.rgb = GRIS

SECCIONES = [
    ('LOS PLANES', [
        ('Qué se vende', 'Acceso por 12 meses a sesiones presenciales de 2 horas, reservadas cada semana. Contenido: los 4 programas registrados (A1, A2, B1, B2). Los escenarios son la forma de dar la clase.'),
        ('Bandas', 'Las sesiones son por banda, no por nivel: Básica (A1 y A2) y Avanzada (B1 y B2). Cada franja del día es un escenario distinto; cada escenario cubre módulos concretos del libro de cada nivel. El nivel se asigna con prueba de ubicación y todas sus sesiones cuentan para ese nivel.'),
        ('Cómo se cubre el libro', 'Cada estudiante tiene su lista de módulos. Al asistir a un escenario se le marcan los que cubre; la herramienta le muestra los que faltan y él reserva esas franjas. En dos semanas todos los módulos pasan por la parrilla. No hay cohorte: el que entra en junio arranca su lista en cero. Nivel cerrado = horas + módulos + examen.'),
        ('La sesión', '20 minutos de entrada guiada por el docente (ritual de la virtud, frase del día, vocabulario, estructura, ejemplos, modelado) y 100 de práctica en el escenario con corrección en el uso. Ticket de salida y error paper en todas.'),
        ('Tareas y portafolio', 'Por sesión: un video corto en inglés sin leer y el escrito de la hoja de ruta. Para presentar el examen de nivel: horas, módulos y portafolio del nivel con al menos el 70% de las sesiones con video. Sin sanción económica: sin portafolio no hay examen.'),
        ('VATS y liderazgo', 'Se mantienen completos: virtud por quincena del calendario de la academia (igual para las dos bandas), carta al ingresar, cápsula a los 30 días. Es el método, no una promesa.'),
        ('Explorer', '$299.000 al mes · hasta 6 sesiones por semana, máximo 2 por día (48 h al mes) · mínimo 4 sesiones por semana · sin examen incluido · hasta 3 diplomas al año'),
        ('Dreamer', '$439.000 al mes · hasta 10 sesiones por semana, máximo 2 por día (80 h) · mínimo 8 por semana · incluye el examen de A2 · hasta 5 diplomas'),
        ('Heiiuer', '$649.000 al mes · hasta 15 sesiones, máximo 3 por día (120 h + 4 h de tutoría individual, presencial o virtual según disponibilidad) · mínimo 10 por semana · incluye el examen de B2 y los tres libros · hasta 9 diplomas. Se vende desde el 12 de enero: cada banda tiene 4 sesiones al día'),
        ('Horario y sede', 'Lunes a viernes, 8 a 12 y 2 a 6, y sábados de 8 a 12, en la sede. Hasta 16 estudiantes por sesión.'),
        ('Precio de lanzamiento', 'Quien firma hasta el 31 de diciembre de 2026 paga $299.000 / $439.000 / $649.000 y conserva el precio 12 meses. Desde el 1 de enero de 2027: $329.000 / $479.000 / $699.000. Exámenes, supletorio, libros y material también suben desde el 1 de enero (decisión 47) y también se congelan 12 meses para quien firma antes.'),
        ('Sin permanencia', '+45% sobre la tarifa mensual ($433.550 / $636.550; desde el 1/01 $477.050 / $694.550). Se ofrece con el mismo tamaño que la otra y se vende de verdad.'),
        ('Pago anual de contado', 'Paga 10 meses, recibe 12: $2.990.000 / $4.390.000 (desde el 1/01 $3.290.000 / $4.790.000). Una tercera parte se reserva en cuenta aparte.'),
        ('Lo que no hay', 'No hay preventa. No hay recargo por incumplir el mínimo. No hay garantía de aprendizaje. No hay becas del Fondo en 2027. No hay descuentos. No hay clase de prueba.'),
    ]),
    ('CERTIFICADOS, DIPLOMAS Y EXÁMENES', [
        ('Certificado por nivel', 'Uno por nivel (A1, A2, B1, B2), para todo plan, sin costo. Se obtiene con al menos las horas del nivel asistidas (A1 90, A2 110, B1 175, B2 200), los módulos del nivel, el portafolio al 70% y el examen aprobado. Ritmo libre: el A1 puede tomar dos meses o el año entero; solo el examen incluido tiene plazo.'),
        ('Examen de nivel', 'Es el examen propio de Heiiu, escrito y oral, aplicado por alguien distinto al docente (por ahora la auxiliar). No es un examen internacional; la academia no certifica nivel MCER.'),
        ('Precio del examen', 'Si no está incluido en el plan: A1 $150.000 · A2 $150.000 · B1 $200.000 · B2 $300.000 (contratos desde el 1 de enero: $165.000 · $165.000 · $220.000 · $330.000). Cualquier nivel se puede presentar al completar sus horas, o antes si el estudiante se siente preparado (pagando el derecho); el certificado sale al completar las horas. Supletorio $110.000 (desde el 1 de enero: $120.000).'),
        ('Examen incluido', 'Dreamer: el de A2, si completa 200 horas asistidas en máximo 6 meses. Heiiuer: el de B2, con 575 horas en máximo 12 meses. El mes que no cumple el mínimo no suma horas.'),
        ('Cómo se pasa de nivel', 'Lo decide el examen, no las horas. Al completar horas, módulos y portafolio queda habilitado; coordinación lo cita 15 minutos y le ofrece presentar en la ventana mensual o un plan de 4 semanas con los módulos a repetir. El estudiante decide cuándo presenta; mientras no apruebe sigue en su nivel, sin tiempo máximo (decisión 46). Si no aprueba: repite los módulos débiles y vuelve a presentar a las 4 semanas pagando el derecho de examen; sin límite de intentos. Pasar de A1 a A2 no cambia de salón; de A2 a B1 sí cambia de banda, con los mismos horarios. Día de exámenes fijo cada mes. Reservar el examen obliga a presentarlo (se puede cancelar hasta 24 horas antes); quien no cancela y no va paga el supletorio ($110.000) para presentarlo de nuevo, aunque fuera incluido, salvo incapacidad médica certificada.000) por una fecha individual.'),
        ('Diploma de 160 horas', 'Reconocimiento interno de asistencia por cada 160 horas de práctica. Sin costo. Nunca se llama certificado y lleva impreso que no acredita nivel.'),
        ('Palabras prohibidas', '"Certificado cada 160 horas", "examen externo", "homologación", "suficiencia", "A2 en 6 meses", "sin intereses", "cupos limitados", "descuento".'),
    ]),
    ('REGLAS DEL CONTRATO', [
        ('Cobro', 'Cada periodo se paga por adelantado. Sin pago no se pueden reservar sesiones. Sin permanencia: si el mes no se paga en 5 días hábiles, no se debe y el contrato termina; volver es contrato nuevo al precio del día (se pierde el de lanzamiento), conservando horas, certificados y kit. Con permanencia: se liquida la cláusula 16 y volver también es contrato nuevo.'),
        ('Reservas', 'Hasta el viernes anterior; cambios hasta 24 horas antes. Sesión reservada y no asistida cuenta como usada y como inasistencia. Las no usadas no se acumulan.'),
        ('Sesión que no abre', 'No hay mínimo: toda sesión publicada se dicta con las reservas que tenga (11/12). Si la academia cancela una, el estudiante se reubica sin costo y la sesión se repone. Con más de 16 reservados se abre una segunda sesión.'),
        ('Cierre de fin de año', 'Del 18 de diciembre al inicio de clases de enero. Las 12 cuotas se pagan seguidas en su fecha; los 24 días del cierre se agregan al final del contrato. Es el único cierre: Semana Santa y mitad de año se opera.'),
        ('Festivos', 'No hay clase; el estudiante reserva otro día de esa semana. El contrato no se extiende.'),
        ('Retiro con permanencia', 'Se cobra solo el beneficio recibido por la tarifa preferencial en los meses cursados. Nunca las cuotas que faltan. Fórmula en el anexo: (tarifa sin permanencia − tarifa con permanencia) × meses cursados o iniciados; Explorer al mes 4 = $538.200. Se paga en 30 días o, por escrito, hasta en 3 cuotas mensuales; el acta de paz y salvo se firma al terminar de pagar. Con saldo pendiente no se contrata nada nuevo con la academia.'),
        ('Retiro del anual', 'Meses cursados a tarifa sin permanencia; se devuelve el resto.'),
        ('Retracto', '5 días hábiles para todos, también quien firma en la sede y paga de contado (la ley solo lo exige a distancia o financiado; se concede igual que en niveles). Devolución en 15 días.'),
        ('Pagaré', 'Lo firma solo el contrato a 12 meses; sin permanencia no (nada que liquidar) y pago anual tampoco (es de contado; con crédito de cooperativa la deuda es con la cooperativa). Solo por lo exigible (cuotas vencidas y liquidación), con carta de instrucciones y copia. Nunca en blanco por 12 meses. Se anula con el acta de paz y salvo.'),
        ('Al cumplir 12 meses', 'Sigue mes a mes al mismo valor, sin costo adicional; se cancela por el mismo canal. Aviso 30 días antes.'),
        ('Cambio de plan', 'Subir en cualquier momento pagando la diferencia. Bajar una sola vez, después del primer periodo y desde el siguiente, conservando fecha y precio; cesan los beneficios del plan anterior (examen no presentado, tutoría, libros y material no entregados); lo entregado queda con el estudiante. Anual: meses cursados a tarifa del plan anterior, excedente como saldo a favor.'),
        ('Quien termina B2 antes', 'Sigue en sesiones de práctica de su nivel; el contrato es por 12 meses.'),
        ('Libros y material', 'El libro lo usa el docente para el mapa de contenidos; el estudiante lo compra si quiere: A1 $215.000, A2 $215.000, B1 $165.000 (B2 no tiene libro); los tres juntos $500.000; contratos desde el 1 de enero: $235.000, $235.000, $180.000, los tres $550.000. Cada libro, uno por uno, en 2 cuotas con la mensualidad; los tres juntos solo de contado. Se entrega al iniciar su nivel. En el Heiiuer van incluidos. En la venta no se dice "opcional": lo aclara la asesora si preguntan. Todos reciben la hoja de ruta de cada escenario, en digital, con la reserva. Material de trabajo: $50.000 al inicio (desde el 1 de enero: $55.000) = kit de bienvenida (tula, cuaderno, lapicero) + hojas digitales; incluido en el Heiiuer.'),
        ('Estudiantes del programa de niveles', 'Se liquida como un retiro: lo cursado (niveles aprobados a tarifa individual, nivel en curso por horas) menos lo pagado. Si pagó más, el sobrante se abona a mensualidades. Si pagó menos, debe la diferencia, no las cuotas del contrato viejo; la paga de contado o hasta en 3 cuotas con las primeras mensualidades. El contrato anterior cierra a paz y salvo al completar el pago, con acta de migración.'),
        ('Contrato', 'Contrato propio de 26 cláusulas (borrador para el abogado). El de 34 cláusulas queda para el programa de niveles. Intransferible; menores firman con representante legal. Sin pausas por viajes o trabajo; única excepción: incapacidad médica de la EPS de 15 días o más (sin cuota, se extiende, tope 45 días al año; pasado el tope el estudiante retoma o termina sin liquidación con devolución de los días pagados no usados).'),
    ]),
    ('OPERACIÓN DE ENERO', [
        ('Qué se abre', 'Los tres planes. Parrilla de dos docentes: uno con la banda Básica (A1 y A2) en 4 franjas (8-10, 10-12, 2-4, 4-6) y otro con la banda Avanzada (B1 y B2) en las mismas 4 franjas. Sábados: 2 franjas por banda (8-10 y 10-12).'),
        ('Mapa de contenidos', 'El docente líder entrega antes del 12 de enero: catálogo de escenarios por banda con sus módulos por nivel, regla de rotación de dos semanas, hoja de ruta por escenario con la mini explicación, prueba de ubicación y rol de arranque para el A1 que empieza de cero. Es lo que sostiene el certificado.'),
        ('Contra el aburrimiento', 'Cuatro ciclos de 12 semanas al año con escenarios que no se repiten; hitos visibles (diploma cada 160 h, examen y certificado por nivel); cierre de ciclo con presentación, video o encuentro de bandas.'),
        ('Docentes', 'Hora cátedra por prestación de servicios: $18.000 desde el 12 de enero (antes $17.000). $20.000 el mes en que cumpla las tres: cero llegadas tarde, reportes y asistencia el mismo día, promedio de 8 o más por sesión. Pasa a planta con dos meses seguidos de 100 horas abiertas.'),
        ('Quién aplica el examen', 'La auxiliar administrativa por ahora; después se evalúa pagarlo por hora cátedra.'),
        ('Herramienta', 'Reservas, asistencia y conteo con una herramienta nueva, lista el 12 de enero. Respaldo: formulario y hoja de la auxiliar.'),
    ]),
    ('VENTA Y COMISIONES', [
        ('Quién vende', 'La asesora comercial (básico + comisión), el docente líder solo por alianzas y referidos, y la pauta digital con cita por llamada. En diciembre y enero se vende con el edificio cerrado.'),
        ('Comisión', 'Vendedor sin fijo: 10% de cada cuota recaudada los primeros 6 meses y 10% del anual. Vendedor con básico: 5% y 5%, con meta mínima que pague su básico. Alianzas: 5% del recaudo 12 meses según otrosí.'),
        ('Reglas', 'Se paga contra plata recaudada y después del retracto. Del mes 7 en adelante no hay comisión. Una venta, un dueño. Venta con promesa no autorizada no paga.'),
        ('Caja', 'Sí: pago anual de contado y crédito del estudiante con Comultrasan o Cajasan (la academia recibe de contado). No: factoring de facturas de estudiantes. Tarjeta sin recargo al cliente; la comisión del asesor se calcula sobre el neto de pasarela.'),
    ]),
    ('NÚMEROS Y META', [
        ('Fijos de enero', '$20,2 M al mes (arriendo corriente $7,0 M, auxiliar y seguridad social $4,4 M, pauta $3,0 M, contador y plataformas $2,8 M, anualidades y comunicaciones $1,2 M, con el 10% de enero). El sueldo de gerencia no se paga. Falta el básico de la asesora.'),
        ('Equilibrio', '79 estudiantes con mezcla Explorer y Dreamer, comisiones incluidas. Cada Heiiuer vendido lo baja.'),
        ('Meta', '60 matrículas pagadas para el 12 de enero. Mínimo para abrir el 12: 30 pagadas al 11 de enero; si no, se abre el 18 con lo que haya y se sigue vendiendo.'),
        ('El 18 de diciembre', 'Ya no es fecha de cierre de la empresa. "No se va a cerrar; debemos ser capaces de vender esto, de contado o a cuotas."'),
        ('La noche', 'El programa de niveles nocturno paga la mora de arriendo (unos $15 M al mes hasta abril), no los fijos de la suscripción.'),
        ('Si enero arranca corto', 'Con 30 estudiantes hacen falta unos $18 M de caja hasta mayo. No hay recorte posible salvo la plataforma. La fuente de esa caja está sin definir.'),
        ('Precio registrado', 'Verificado en el SIET: $8.696.000 por las 575 horas del programa. Es el ancla para defender la permanencia. Las tarifas nuevas, exámenes y libros se reportan al SIET antes del 12 de enero.'),
        ('Próxima revisión de precios', 'Octubre de 2027, para 2028. Ahí se decide si la tarifa sin permanencia sube a 60%.'),
    ]),
]

for titulo, filas in SECCIONES:
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
    r = p.add_run(titulo); r.bold = True; r.font.size = Pt(11); r.font.color.rgb = NAR
    tb = d.add_table(rows=0, cols=2); tb.style = 'Table Grid'
    for tema, dec in filas:
        row = tb.add_row()
        c0, c1 = row.cells; c0.width = Cm(4.0); c1.width = Cm(14.2); shd(c0, CREMA)
        p0 = c0.paragraphs[0]; p0.paragraph_format.space_after = Pt(0); r0 = p0.add_run(tema); r0.bold = True; r0.font.size = Pt(8.5)
        p1 = c1.paragraphs[0]; p1.paragraph_format.space_after = Pt(0); r1 = p1.add_run(dec); r1.font.size = Pt(8.5)

p = d.add_paragraph(); p.paragraph_format.space_before = Pt(8)
r = p.add_run('Lo que sigue pendiente y quién lo resuelve está en la última sección del reporte ejecutivo v2.1 y en el banco de preguntas. La bitácora completa, con fuentes y fechas, es DECISIONES_GERENCIA_2026-12-03.md.')
r.font.size = Pt(8.5); r.font.color.rgb = GRIS

d.save(OUT); print('OK', OUT)
