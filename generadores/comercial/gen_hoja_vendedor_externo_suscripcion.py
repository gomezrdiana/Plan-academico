# -*- coding: utf-8 -*-
"""HOJA DEL VENDEDOR EXTERNO (freelance) - programa por suscripcion. Decision 65 (16/12/2026):
comision unica sobre el PRIMER pago de cada matricula en firme, por tramos segun el numero de
matriculas del mes: 1-15 = 17 %, 16-30 = 22 %, 31+ = 25 %. Nada despues del primer pago.
Salida: 2_FINAL/COMERCIAL/HOJA_VENDEDOR_EXTERNO_SUSCRIPCION_word.docx (RESPALDO; la pieza que se entrega es el .html renderizado con Edge a .pdf).
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x66, 0x66, 0x66)
OUT = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos\PROGRAMA SUBSCRIPCION\2_FINAL\COMERCIAL'

PLANES = [  # nombre, 12 meses, sin permanencia, anual (precio de lanzamiento, contratos hasta el 31/12/2026)
    ('Explorer', 299000, 433550, 2990000),
    ('Dreamer', 439000, 636550, 4390000),
    ('Heiiuer', 649000, 941050, 6490000),
]
PLANES_2027 = [('Explorer', 329000, 477050, 3290000), ('Dreamer', 479000, 694550, 4790000), ('Heiiuer', 699000, 1013550, 6990000)]
TRAMOS = [(1, 15, 0.17), (16, 30, 0.22), (31, None, 0.25)]


def pesos(v):
    return '$' + f'{int(round(v)):,}'.replace(',', '.')


def comision_mes(n, primer_pago):
    """total del mes con n matriculas iguales, por tramos"""
    total = 0
    for a, b, pct in TRAMOS:
        if n < a:
            break
        hasta = n if b is None else min(n, b)
        total += (hasta - a + 1) * primer_pago * pct
    return total


d = Document()
for s in d.sections:
    s.top_margin = Cm(0.8); s.bottom_margin = Cm(0.5); s.left_margin = Cm(1.2); s.right_margin = Cm(1.2)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(9)


def t(txt, bold=False, size=9, color=None, after=2, before=0, center=False, italic=False):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(txt); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    return p


def h(txt):
    return t(txt, bold=True, size=10, color=NAR, before=4, after=1)


def b(txt, size=8.8):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(0.5); p.paragraph_format.left_indent = Cm(0.3)
    p.paragraph_format.first_line_indent = Cm(-0.3)
    partes = txt.split('**')
    for i, parte in enumerate(partes):
        r = p.add_run(('·  ' if i == 0 else '') + parte); r.font.size = Pt(size); r.bold = (i % 2 == 1)
    return p


def tabla(filas, anchos, header=True, size=8.5):
    tb = d.add_table(rows=len(filas), cols=len(filas[0])); tb.style = 'Table Grid'; tb.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, fila in enumerate(filas):
        for j, val in enumerate(fila):
            c = tb.cell(i, j); c.width = Cm(anchos[j]); p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0); p.paragraph_format.space_before = Pt(0)
            if j > 0: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(str(val)); r.font.size = Pt(size); r.bold = (header and i == 0) or (j == 0 and i > 0 and header)
            if header and i == 0: r.font.color.rgb = NAR
    d.add_paragraph().paragraph_format.space_after = Pt(0)
    return tb


t('heiiu  ·  english academy', bold=True, size=11, color=NAR, center=True, after=0)
t('HOJA DEL VENDEDOR EXTERNO · PROGRAMA DE INGLÉS POR SUSCRIPCIÓN', bold=True, size=13.5, color=NAR, center=True, after=0)
t('Sin horario · por comisión de venta · vendedor independiente (sin sede, sin salario, sin exclusividad) · vigente desde el 16 de diciembre de 2026', size=8.5, color=GRIS, center=True, after=5)

h('1. QUÉ VENDES')
b('Un programa **presencial** de inglés por sesiones de 2 horas que el estudiante reserva cada semana (lunes a viernes 8:00 a 12:00 y 2:00 a 8:30; sábados 8:00 a 12:00; inicio 12 de enero de 2027). Tres planes y dos tarifas, siempre las dos a la vista: **contrato a 12 meses** (preferencial) y **sin permanencia**; también pago anual de contado (paga 10, recibe 12).')
tabla([['Plan (precio de lanzamiento, contratos firmados hasta el 31/12/2026)', 'Contrato 12 meses (mes)', 'Sin permanencia (mes)', 'Anual de contado']]
      + [[n, pesos(a), pesos(s), pesos(an)] for n, a, s, an in PLANES]
      ,
      [7.6, 3.3, 3.3, 3.6])
b('Desde el 1 de enero de 2027 rigen los precios nuevos de la página de venta (Explorer $329.000 · Dreamer $479.000 · Heiiuer $699.000 a 12 meses). Vendes **solo con las piezas oficiales** (página de venta y anexo de condiciones), sin cambiarles nada: **no hay descuentos** ni promociones que no estén escritas por la academia.')

h('2. QUÉ GANAS: UN PORCENTAJE DE LA PRIMERA CUOTA DE LA MATRÍCULA, UNA SOLA VEZ')
b('Por cada **matrícula en firme** cobras un porcentaje de la **primera cuota** de la matrícula. **Contrato a 12 meses** ($299.000 / $439.000 / $649.000): el porcentaje depende de cuántas matrículas en firme cierres en el mes, **por tramos**; el contador vuelve a cero el día 1 de cada mes. **Sin permanencia** ($433.550 / $636.550 / $941.050): **12 % de su primera cuota, siempre**, no sube con los tramos (Explorer $52.026 · Dreamer $76.386 · Heiiuer $112.926); sí cuenta para el contador del mes. **Pago anual de contado: 10 %** del valor anual, sin tramos.')
tabla([['Matrículas en firme en el mes (contrato a 12 meses)', 'Porcentaje de la primera cuota', 'Explorer (sobre $299.000)', 'Dreamer (sobre $439.000)', 'Heiiuer (sobre $649.000)', 'Anual de contado (10 %, sin tramos)'],
       ['De la 1.ª a la 15.ª', '17 %', pesos(299000 * .17), pesos(439000 * .17), pesos(649000 * .17), pesos(2990000 * .10) + ' · ' + pesos(4390000 * .10) + ' · ' + pesos(6490000 * .10)],
       ['De la 16.ª a la 30.ª', '22 %', pesos(299000 * .22), pesos(439000 * .22), pesos(649000 * .22), '(Explorer · Dreamer · Heiiuer)'],
       ['De la 31.ª en adelante', '25 %', pesos(299000 * .25), pesos(439000 * .25), pesos(649000 * .25), '']],
      [3.8, 1.8, 2.6, 2.6, 2.6, 3.8], size=8)
ej20 = comision_mes(20, 439000); ej35 = comision_mes(35, 439000)
b(f'Ejemplo: 20 matrículas Dreamer a 12 meses en un mes = 15 × {pesos(439000*.17)} + 5 × {pesos(439000*.22)} = **{pesos(ej20)}**. Con 35: **{pesos(ej35)}**.')
b('**Pago único.** Después de la primera cuota no hay nada más: ni por las cuotas siguientes, ni por renovaciones, ni por cambios de plan. Y si el estudiante se retira, **no se te descuenta nada**: lo cobrado queda cobrado.')

h('2B. SI VENDES UN PROGRAMA COMPLETO POR NIVELES (A1 a B2): 10 %')
b('Los programas completos por niveles (el programa de la noche o del día, de A1 a B2, con la lista de precios vigente de la academia) comisionan el **10 % del valor del programa**, sin tramos y sin contar para el contador de la suscripción.')
b('**De contado** (o con crédito educativo de las entidades aliadas, que le pagan completo a la academia): el 10 % entra en el pago semanal siguiente a quedar en firme. **A cuotas financiadas por la academia:** el 10 % de cada cuota, a medida que el estudiante la paga. **Si el estudiante se retira o deja de pagar, no hay más comisión**: las cuotas que faltaban no se pagan.')

h('3. QUÉ ES UNA MATRÍCULA EN FIRME (lo único que comisiona)')
b('**Contrato firmado en la sede** + **primer pago** en las cuentas oficiales de la academia + **5 días hábiles de retracto vencidos** sin que el estudiante se retracte. Si se retracta dentro de esos 5 días, no hubo matrícula y no hay comisión.')
b('El estudiante está **registrado a tu nombre en la planilla antes** de que escriba o llame a la academia: quien registra primero es el dueño. Los clientes que llegan por la pauta, el bot o las líneas de la academia son de la academia, no comisionan para ti. La plata **nunca pasa por tus manos ni por tus cuentas**: el estudiante paga directo a la academia, que le entrega el recibo.')

h('4. CÓMO Y CUÁNDO SE PAGA')
b('**Pago semanal, después de la firma:** cada viernes se liquida contra la planilla lo que quedó en firme esa semana (contrato firmado + primer pago + 5 días hábiles de retracto vencidos). En la práctica: firmas una semana, cobras el viernes de la siguiente. El porcentaje es el del tramo del mes en que se firmó. Cobras con **cuenta de cobro o factura** a nombre de Global Teacher S.A.S., por transferencia; como independiente, la seguridad social es tuya.')

h('5. LO QUE NO SE NEGOCIA')
b('**Ninguna promesa** de resultado, empleo, visa, "fácil", "rápido", "divertido" ni profesores nativos. Se vende entrenamiento y disciplina; el estudiante firma advertido. Una promesa no autorizada o un descuento inventado **termina el acuerdo y esa venta no comisiona**.')
b('Tu trabajo termina en la **cita**: agendas con la academia la prueba de ubicación del estudiante y lo acompañas hasta que firme; el contrato lo llena y lo firma la academia con el estudiante, en la sede. Cualquiera de las partes termina este acuerdo con **5 días de aviso** por escrito; las comisiones ya causadas se pagan en el pago semanal siguiente. Si quieres revisar tus resultados, los viernes hay 10 minutos con la planilla abierta (opcional).')

t('Recibí y acepto estas condiciones.     Nombre: _______________________________     C.C.: _______________     Firma: _______________________     Fecha: ____ / ____ / ________', size=8.5, color=GRIS, before=5, after=0)
t('Global Teacher S.A.S. · NIT 900.422.478-2 · Heiiu English Academy · Licencia Res. 1683 de 2012 · Programas de inglés A1 a B2, Res. 2253 del 26/08/2025, Secretaría de Educación de Bucaramanga · Certificado de conocimientos académicos por nivel · Inspección y vigilancia', size=6, color=GRIS, before=2, after=0, center=True)

p = os.path.join(OUT, 'HOJA_VENDEDOR_EXTERNO_SUSCRIPCION_word.docx'); d.save(p); print('OK', p)
