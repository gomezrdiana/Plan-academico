# -*- coding: utf-8 -*-
"""Terminación del contrato del Gerente de Alianzas Empresariales dentro del período de prueba (art. 80 CST; cláusula
TERCERA del contrato del 20/10/2026). Tres documentos, salida fuera de git (Candidatos/John Hinestroza/TERMINACION_2026-11-24/). OJO: los .docx finales fueron editados a mano (Diana + Anexo A de reuniones + hechos de correos): NO volver a correr este generador sobre ellos; es solo el esqueleto inicial.
  contrato/ACTA_CORTE_DIA30_JOHN_2026-11.docx       acta de evaluación del corte día 30 (exigida por la cláusula tercera)
  contrato/CARTA_TERMINACION_PRUEBA_JOHN_2026-11.docx carta de terminación con referencia al acta
  solo diana/PASOS_TERMINACION_PRUEBA_JOHN.docx       hoja de pasos para gerencia (no se entrega)
Rayas ____ = lo que gerencia llena a mano (fechas, cédula, resultados del tablero). Borrador para revisión del abogado."""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

GRIS = RGBColor(0x66, 0x66, 0x66)
BASE = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\INDUCCION_COMERCIAL\contratacion comercial\LINKEDIN DIANA GOMEZ\Candidatos\John Hinestroza'
TRABAJADOR = 'JOHN HINESTROZA'
CARGO = 'Gerente de Alianzas Empresariales'


def nuevo():
    d = Document()
    for s in d.sections:
        s.top_margin = Cm(1.6); s.bottom_margin = Cm(1.4); s.left_margin = Cm(2.2); s.right_margin = Cm(2.2)
    d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(10.5)
    return d


def P(d, txt, bold=False, size=10.5, align=None, after=6, color=None, justify=False):
    x = d.add_paragraph(); x.paragraph_format.space_after = Pt(after)
    if align is not None: x.alignment = align
    elif justify: x.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = x.add_run(txt); r.bold = bold; r.font.size = Pt(size)
    if color is not None: r.font.color.rgb = color
    return x


def NUM(d, n, cuerpo, after=5):
    x = d.add_paragraph(); x.paragraph_format.space_after = Pt(after); x.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    x.paragraph_format.left_indent = Cm(0.6); x.paragraph_format.first_line_indent = Cm(-0.6)
    r = x.add_run(f'{n}. '); r.bold = True; r.font.size = Pt(10.5)
    r = x.add_run(cuerpo); r.font.size = Pt(10.5)


def TABLA(d, filas, anchos, header=True, size=9.5):
    tb = d.add_table(rows=0, cols=len(filas[0])); tb.style = 'Table Grid'
    for i, fila in enumerate(filas):
        c = tb.add_row().cells
        for j, txt in enumerate(fila):
            r = c[j].paragraphs[0].add_run(txt); r.font.size = Pt(size); r.bold = (header and i == 0) or (j == 0 and not header)
    for row in tb.rows:
        for j, w in enumerate(anchos): row.cells[j].width = Cm(w)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return tb


def FIRMAS(d, izq, der, after=26):
    P(d, '', after=after)
    tb = d.add_table(rows=1, cols=2)
    for j, col in enumerate((izq, der)):
        c = tb.rows[0].cells[j]; c.width = Cm(8.3)
        c.paragraphs[0].add_run('_______________________________').font.size = Pt(10)
        x = c.add_paragraph(); x.paragraph_format.space_after = Pt(0)
        r = x.add_run(col[0]); r.bold = True; r.font.size = Pt(9.5)
        for linea in col[1:]:
            x = c.add_paragraph(); x.paragraph_format.space_after = Pt(0)
            x.add_run(linea).font.size = Pt(9.5)


def guardar(d, out):
    try: d.save(out); print('OK', out)
    except PermissionError: d.save(out.replace('.docx', '_v2.docx')); print('ABIERTO -> _v2', out)


# =====================================================================================================================
# 1. ACTA DEL CORTE DÍA 30
# =====================================================================================================================
d = nuevo()
P(d, 'ACTA DE EVALUACIÓN DEL PERÍODO DE PRUEBA · CORTE DÍA 30', True, 13, WD_ALIGN_PARAGRAPH.CENTER, 2)
P(d, 'Contrato individual de trabajo a término indefinido del 20 de octubre de 2026 · cláusula TERCERA · ANEXO No. 1, cláusula 9', False, 9, WD_ALIGN_PARAGRAPH.CENTER, 8, GRIS)

TABLA(d, [
    ('EMPLEADOR', 'GLOBAL TEACHER S.A.S. (Heiiu English Academy), NIT 900.422.478-2, representada legalmente por DIANA MARCELA GÓMEZ RANGEL.'),
    ('TRABAJADOR', f'{TRABAJADOR}, C.C. No. ____________________, cargo {CARGO}.'),
    ('PERÍODO EVALUADO', 'Del 20 de octubre al 18 de noviembre de 2026 (día 1 al día 30 del contrato).'),
    ('FECHA DEL ACTA', '____ de noviembre de 2026, sede de la academia, Bucaramanga.'),
    ('ASISTEN', 'Gerencia y el trabajador.'),
], [3.8, 12.8], header=False)

P(d, 'La cláusula TERCERA del contrato pactó que EL EMPLEADOR evaluaría por escrito las aptitudes de EL TRABAJADOR en dos cortes, el día 30 y el día 45, con criterios objetivos: los indicadores y resultados de la cláusula 9 del ANEXO No. 1, la calidad y oportunidad del registro en el tablero de alianzas, el cumplimiento de las reglas comerciales y la preparación del seguimiento. Esta acta recoge el primer corte.', justify=True)

P(d, '1. Resultados frente a los criterios pactados', True, 11, after=3)
TABLA(d, [
    ('Criterio (ANEXO No. 1, cl. 9)', 'Pactado al día 30', 'Resultado registrado en el tablero', 'Cumple'),
    ('Venta firmada con pago inicial recibido o alianza activada', 'Al menos una', 'Ventas firmadas con pago inicial recibido: 0.\nAlianzas activadas: ______', 'SÍ / NO'),
    ('Empresas contactadas con persona que decide', '40 en el mes', '______', 'SÍ / NO'),
    ('Reuniones de presentación de 20 minutos o más con quien decide', '12 en el mes', '______', 'SÍ / NO'),
    ('Firmas de alianza (convenio firmado por el representante legal)', '2 en el mes 1', '______', 'SÍ / NO'),
    ('Registro en el tablero el mismo día y con soporte (cl. sexta a)', 'Diario', '____________________________', 'SÍ / NO'),
    ('Seguimiento diario preparado y presentado (cl. quinta)', 'Lunes a viernes', '____________________________', 'SÍ / NO'),
    ('Reglas comerciales (cl. sexta b y e)', 'Sin incidentes', '____________________________', 'SÍ / NO'),
], [5.6, 2.8, 6.0, 2.2])

P(d, '2. Observaciones de gerencia', True, 11, after=3)
P(d, '_' * 74, after=2)
P(d, '_' * 74, after=2)
P(d, '_' * 74, after=8)

P(d, '3. Conclusión del corte', True, 11, after=3)
P(d, 'Al día 30 del contrato no se acreditó el resultado mínimo pactado en la cláusula 9 del ANEXO No. 1 (una venta firmada con pago inicial recibido o una alianza activada). Los demás criterios quedan registrados en la tabla anterior. Conforme a la cláusula TERCERA, este resultado es criterio de evaluación del período de prueba y no una terminación automática; la decisión sobre la continuidad del contrato se comunicará por escrito antes del vencimiento del período de prueba (19 de diciembre de 2026).', justify=True)

d.add_page_break()
P(d, '4. Comentarios del trabajador (cláusula TERCERA: puede comentar por escrito)', True, 11, after=3)
P(d, '_' * 74, after=2)
P(d, '_' * 74, after=2)
P(d, '_' * 74, after=2)
P(d, '_' * 74, after=2)
P(d, '_' * 74, after=4)

FIRMAS(d, ['EL EMPLEADOR', 'Diana Marcela Gómez Rangel · Representante legal', 'Global Teacher S.A.S. · NIT 900.422.478-2'],
          ['EL TRABAJADOR', TRABAJADOR, 'C.C. ____________________'], after=18)
guardar(d, BASE + r'\TERMINACION_2026-11-24\ACTA_CORTE_DIA30_JOHN_2026-11.docx')


# =====================================================================================================================
# 2. CARTA DE TERMINACIÓN EN PERÍODO DE PRUEBA
# =====================================================================================================================
d = nuevo()
d.styles['Normal'].font.size = Pt(9.5)
for s_ in d.sections:
    s_.top_margin = Cm(1.2); s_.bottom_margin = Cm(1.0); s_.left_margin = Cm(2.0); s_.right_margin = Cm(2.0)
_P, _NUM = P, NUM
def P(d, txt, bold=False, size=10, align=None, after=5, color=None, justify=False):
    return _P(d, txt, bold, 9.5 if size in (10, 10.5) else size, align, after, color, justify)
def NUM(d, n, cuerpo, after=4):
    x = d.add_paragraph(); x.paragraph_format.space_after = Pt(after); x.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    x.paragraph_format.left_indent = Cm(0.6); x.paragraph_format.first_line_indent = Cm(-0.6)
    r = x.add_run(f'{n}. '); r.bold = True; r.font.size = Pt(9.5)
    r = x.add_run(cuerpo); r.font.size = Pt(9.5)
P(d, 'Bucaramanga, ____ de noviembre de 2026', after=10)
P(d, 'Señor', after=0)
P(d, TRABAJADOR, True, after=0)
P(d, 'C.C. No. ____________________', after=0)
P(d, CARGO, after=8)

P(d, 'Asunto: terminación del contrato de trabajo dentro del período de prueba (artículo 80 del Código Sustantivo del Trabajo y cláusula TERCERA del contrato del 20 de octubre de 2026).', True, after=10, justify=True)

P(d, 'Respetado señor Hinestroza:', after=8)

P(d, 'Entre usted y GLOBAL TEACHER S.A.S. (Heiiu English Academy), NIT 900.422.478-2, se celebró el 20 de octubre de 2026 un contrato individual de trabajo a término indefinido para el cargo de Gerente de Alianzas Empresariales, con un período de prueba de dos (2) meses pactado por escrito en la cláusula TERCERA, del 20 de octubre al 19 de diciembre de 2026, conforme a los artículos 76 a 80 del Código Sustantivo del Trabajo.', justify=True)

P(d, 'En ejercicio de la facultad prevista en el artículo 80 del Código Sustantivo del Trabajo y en la cláusula TERCERA del contrato, la empresa ha decidido dar por terminado el contrato de trabajo dentro del período de prueba. La terminación tiene efecto a partir del ____ de noviembre de 2026, siendo este su último día de trabajo.', justify=True, bold=False)

P(d, 'Esta decisión se funda en la evaluación objetiva de aptitudes que el contrato previó para el período de prueba, recogida en el acta del corte del día 30 (período del 20 de octubre al 18 de noviembre de 2026), de la cual usted recibió copia y pudo comentar por escrito. En ese corte no se acreditó el resultado mínimo pactado en la cláusula 9 del ANEXO No. 1 (una venta firmada con pago inicial recibido o una alianza activada), y los demás criterios de la evaluación constan en la misma acta.', justify=True)

P(d, 'En consecuencia, la empresa procederá así:', after=4)
NUM(d, 1, 'Liquidación final. Se liquidarán y pagarán el salario y el auxilio de transporte hasta la fecha de terminación, las prestaciones sociales proporcionales (cesantías, intereses a las cesantías, prima de servicios y vacaciones compensadas en dinero) y las comisiones causadas sobre los valores efectivamente recaudados hasta la fecha de terminación, en los términos de las cláusulas 3, 4 y 10 del ANEXO No. 1. El pago se hará en la cuenta de nómina registrada, dentro de los plazos legales. Por tratarse de terminación en período de prueba, no se causa indemnización (artículo 80 del CST).')
NUM(d, 2, 'Examen médico de egreso. La empresa le entrega la orden para el examen médico de retiro, a su cargo, que usted deberá practicarse dentro de los cinco (5) días hábiles siguientes a la terminación.')
NUM(d, 3, 'Seguridad social. Se reportará la novedad de retiro a la EPS, el fondo de pensiones, la administradora de riesgos laborales y la caja de compensación familiar con la fecha de terminación.')
NUM(d, 4, 'Entrega del cargo. El día de la terminación usted entrega a gerencia el tablero de alianzas actualizado, los documentos de convenio y de plan empresa, las bases de prospectos y contactos, el material comercial y los accesos a cuentas y canales de la academia. Conforme a la cláusula OCTAVA, la información comercial, los precios, las bases de datos y los contactos y empresas registrados son propiedad exclusiva de la empresa y la obligación de confidencialidad se mantiene durante dos (2) años.')
NUM(d, 5, 'Certificación laboral. A su solicitud, la empresa expedirá la certificación de que trata el artículo 57, numeral 7, del Código Sustantivo del Trabajo.', after=8)

P(d, 'Atentamente,', after=14)
P(d, '_________________________________', after=0)
P(d, 'Diana Marcela Gómez Rangel', True, after=0)
P(d, 'Representante legal · Global Teacher S.A.S. · NIT 900.422.478-2', size=9.5, after=0)
P(d, 'Heiiu English Academy · Bucaramanga', size=9, color=GRIS, after=6)

P(d, 'Recibí original de esta comunicación y copia del acta del corte día 30:', size=9, after=8)
P(d, '_________________________________          Fecha: ____ / ____ / 2026     Hora: ________', size=9.5, after=0)
P(d, TRABAJADOR + ' · C.C. ____________________', size=9, after=4)
P(d, 'Testigos (solo si el trabajador no firma el recibido):', size=8.5, color=GRIS, after=8)
P(d, 'Testigo 1: ____________________ C.C. ______________        Testigo 2: ____________________ C.C. ______________', size=9, after=0)
guardar(d, BASE + r'\TERMINACION_2026-11-24\CARTA_TERMINACION_PRUEBA_JOHN_2026-11.docx')


# =====================================================================================================================
# 3. HOJA DE PASOS · SOLO GERENCIA
# =====================================================================================================================
P, NUM = _P, _NUM
d = nuevo()
P(d, 'TERMINACIÓN EN PERÍODO DE PRUEBA · PASOS PARA GERENCIA', True, 13, WD_ALIGN_PARAGRAPH.CENTER, 2)
P(d, 'Gerente de Alianzas Empresariales · contrato del 20/10/2026 · prueba hasta el 19/12/2026 · documento interno, no se entrega', False, 9, WD_ALIGN_PARAGRAPH.CENTER, 10, GRIS)

P(d, 'Antes de entregar la carta', True, 11, after=3)
NUM(d, 1, 'Confirmar que no hay protección especial: incapacidad médica vigente o reciente, tratamiento o condición de salud informada a la empresa, queja de acoso laboral presentada, afiliación sindical. Si existe alguna, NO entregar la carta y consultar al abogado primero.')
NUM(d, 2, 'Firmar el acta del corte día 30 ANTES de la carta. El contrato (cláusula tercera) exige acta de cada corte, con derecho del trabajador a comentarla por escrito, y que la terminación se comunique "con referencia a dichas evaluaciones". Si el acta del 18/11 no se hizo ese día, se hace ahora con la fecha real (no se antedata) y se le da al menos un día para comentarla. La carta se entrega después.')
NUM(d, 3, 'Llenar el acta con lo que diga el tablero: empresas contactadas, reuniones, firmas, activaciones. Solo hechos registrados; nada de apreciaciones personales.')
NUM(d, 4, 'Fecha de terminación: el mismo día de la entrega o el viernes de esa semana. No requiere preaviso. Límite absoluto: la carta debe estar recibida antes del 19/12/2026; después de esa fecha ya no es período de prueba y la salida cuesta indemnización.')
NUM(d, 5, 'Liquidación con el contador el mismo día: salario y auxilio hasta la fecha, cesantías e intereses (se pagan directo al trabajador por terminar antes de febrero), prima y vacaciones proporcionales, comisiones solo sobre lo efectivamente recaudado hasta la fecha. El ingreso mínimo garantizado de $3.500.000 (anexo cl. 4) aplica solo en el mes en que cumplió los indicadores de gestión y firmas; si no los cumplió, se paga básico más comisiones causadas. Pagar sin demora: el retraso genera indemnización moratoria (art. 65 CST).', after=8)

P(d, 'El día de la entrega', True, 11, after=3)
NUM(d, 6, 'Reunión corta, presencial, en la sede, con la carta impresa en dos copias y el acta firmada. Se lee la carta, se entrega, se firma el recibido con fecha y hora. Si no firma, dos testigos firman la constancia y se envía la carta al correo que él registró en el contrato.')
NUM(d, 7, 'Entregar la orden del examen médico de egreso (misma IPS del ingreso).')
NUM(d, 8, 'Recibir: tablero de alianzas actualizado, PROSPECTOS (archivos y celular), documentos de convenio y plan empresa, material impreso. Cambiar claves de correo, Drive y cuentas que haya usado. Retirarlo de los grupos de WhatsApp de la academia.')
NUM(d, 9, 'Reportar la novedad de retiro en la planilla de seguridad social (EPS, pensión, ARL, caja) con la fecha de terminación.', after=8)

P(d, 'Después', True, 11, after=3)
NUM(d, 10, 'Pagar la liquidación y entregar la colilla; expedir la certificación laboral si la pide. Archivar contrato, anexo, acta, carta con recibido, examen de egreso y liquidación en la carpeta del trabajador.')
NUM(d, 11, 'Empresas que él tenía en conversación: gerencia decide si alguien las retoma o se cierran. Son de la academia (anexo cl. 10); él no puede seguir contactándolas en nombre de Heiiu ni usar la base.')
guardar(d, BASE + r'\TERMINACION_2026-11-24\PASOS_TERMINACION_PRUEBA_JOHN_solo_gerencia.docx')
