# -*- coding: utf-8 -*-
"""Los cuatro documentos de una hoja que completan el paquete del contrato de suscripcion (4/12/2026).

1. CALENDARIO_ANUAL_2027_SUSCRIPCION      (anexo del contrato; se publica antes de la matricula)
2. ACTA_MIGRACION_NIVELES_A_SUSCRIPCION    (clausula 22 del contrato)
3. ACTA_PAZ_Y_SALVO_CIERRE_SUSCRIPCION     (clausula 18)
4. CARTA_AVISO_VENCIMIENTO_12_PERIODOS     (clausula 17)
Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/2_FINAL/LEGAL/*.docx (PDF con Word). Rayas ____ para lo variable; sin corchetes.
Festivos 2027 segun la lista entregada por gerencia el 4/12/2026 (ene 11; mar 22, 25, 26; may 1, 10, 31; jun 7; jul 5, 12, 20; ago 7, 16; oct 18; nov 1, 15; dic 8). El lunes 12 de julio es el nuevo festivo de la Virgen de Chiquinquira (9 de julio, Ley 2578 del 1/06/2026, trasladado al lunes): verificado el 4/12/2026. Colombia tiene 19 festivos desde 2026.
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77); CREMA = 'FFF8E7'
OUT = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos\PROGRAMA SUBSCRIPCION\2_FINAL\LEGAL'
os.makedirs(OUT, exist_ok=True)
PIE = ('Global Teacher S.A.S. – Heiiu English Academy · NIT 900.422.478-2 · Carrera 27 # 48-49, segundo piso, Bucaramanga · 317 717 3641 · '
       'Licencia Res. 1683 de 2012 · Programas de inglés A1, A2, B1 y B2 registrados mediante Res. 2253 de 2025, Secretaría de Educación de Bucaramanga · '
       'Institución sujeta a inspección y vigilancia.')


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


class Doc:
    def __init__(self, size=10):
        self.d = Document(); self.size = size
        for s in self.d.sections:
            s.top_margin = Cm(1.3); s.bottom_margin = Cm(1.0); s.left_margin = Cm(1.8); s.right_margin = Cm(1.8)
        self.d.styles['Normal'].font.name = 'Calibri'; self.d.styles['Normal'].font.size = Pt(size)

    def cab(self, titulo, sub):
        self.t('heiiu', bold=True, size=16, color=NAR, center=True, after=0)
        self.t('· english academy ·', size=8.5, color=GRIS, center=True, after=3)
        self.t(titulo, bold=True, size=12.5, color=NAR, center=True, after=0)
        self.t(sub, size=8.5, color=GRIS, center=True, after=6)

    def h(self, txt, size=11, before=6):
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

    def tabla(self, filas, anchos, size=None, header=True, bold_first=False):
        tb = self.d.add_table(rows=len(filas), cols=len(filas[0])); tb.style = 'Table Grid'
        for i, fila in enumerate(filas):
            for j, txt in enumerate(fila):
                c = tb.rows[i].cells[j]; c.width = Cm(anchos[j]); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
                r = p.add_run(txt); r.font.size = Pt(size or self.size - 0.5)
                if header and i == 0: r.bold = True; shd(c, CREMA)
                elif j == 0 and bold_first: r.bold = True
        self.d.add_paragraph().paragraph_format.space_after = Pt(1)

    def pie(self):
        self.t(PIE, size=7.5, color=GRIS, center=True)

    def firmas(self, pares):
        self.d.add_paragraph()
        for a, b in pares:
            self.t(f'{a}: _______________________________   C.C. ________________        {b}', after=5)

    def save(self, name):
        p = os.path.join(OUT, name + '.docx'); self.d.save(p); print('OK', p)


# =====================================================================
# 1. CALENDARIO ANUAL 2027
# =====================================================================
D = Doc(10)
D.cab('CALENDARIO ANUAL 2027 — PROGRAMA DE INGLÉS POR SUSCRIPCIÓN',
      'Anexo del contrato de suscripción · Publicado antes de la matrícula · Horario de sesiones: lunes a viernes, 8:00 a. m. a 12:00 m. y 2:00 p. m. a 6:00 p. m.')
D.h('1. Fechas del año', before=2)
D.tabla([
    ['Qué', 'Cuándo', 'Efecto en el contrato'],
    ['Inicio de clases del programa', 'Martes 12 de enero de 2027', 'Primer periodo de los contratos firmados hasta esa fecha'],
    ['Último día de sesiones del año', 'Viernes 17 de diciembre de 2027', '—'],
    ['Cierre de fin de año', 'Del sábado 18 de diciembre de 2027 al lunes 10 de enero de 2028', 'No hay sesiones. Las cuotas se siguen pagando en su fecha; los 24 días del cierre se agregan al final del contrato'],
    ['Reapertura', 'Martes 11 de enero de 2028', 'Se retoman las sesiones; las fechas de pago no cambian'],
    ['Semana Santa (22 al 26 de marzo)', 'La academia opera; solo el jueves 25 y el viernes 26 son festivos', 'Días festivos: ver punto 2'],
    ['Vacaciones escolares de mitad de año', 'La academia opera con normalidad', 'Sin efecto'],
], [5.2, 6.0, 6.2], bold_first=True)

D.h('2. Días festivos de 2027 entre semana (no hay sesiones)')
D.t('El estudiante reserva otro día de esa misma semana dentro del tope de su plan. El contrato no se extiende por festivos.', size=9, color=GRIS)
D.tabla([
    ['Mes', 'Festivos entre semana'],
    ['Enero', 'Lunes 11'],
    ['Marzo', 'Lunes 22 · Jueves 25 · Viernes 26 (Semana Santa)'],
    ['Mayo', 'Lunes 10 · Lunes 31'],
    ['Junio', 'Lunes 7'],
    ['Julio', 'Lunes 5 · Lunes 12 (Virgen de Chiquinquirá, nuevo festivo) · Martes 20'],
    ['Agosto', 'Lunes 16'],
    ['Octubre', 'Lunes 18'],
    ['Noviembre', 'Lunes 1 · Lunes 15'],
    ['Diciembre', 'Miércoles 8'],
], [3.0, 14.4], bold_first=True)
D.t('El 1 de mayo y el 7 de agosto de 2027 caen en sábado y no afectan las sesiones; el 1 de enero y el 25 de diciembre quedan dentro del cierre de fin de año. La semana con más días sin sesión es la del 22 al 26 de marzo (3 festivos).', size=9, color=GRIS)

D.h('3. Cómo se cuenta un contrato que empieza el 12 de enero de 2027')
D.tabla([
    ['Periodo', 'Va del', 'Al'],
    ['1', '12 de enero de 2027', '11 de febrero de 2027'],
    ['2 a 11', 'el día 12 de cada mes', 'el día 11 del mes siguiente'],
    ['12', '12 de diciembre de 2027', '11 de enero de 2028. Después se agregan los 24 días del cierre: el servicio termina el 4 de febrero de 2028'],
], [2.5, 6.0, 8.9], bold_first=True)
D.t('Un contrato que empiece otro día del año sigue la misma regla: 12 cuotas mensuales en la misma fecha y, al final, se agregan los 24 días del cierre de fin de año.', size=9, color=GRIS)
D.t('Las sesiones reservadas que la academia no pueda prestar (sesión cerrada por menos de 4 reservas, fuerza mayor) se reponen dentro de los 30 días siguientes, además del tope del plan.', size=9, color=GRIS, after=6)
D.t('Publicado el ____ de ________ de 2026.   Por la academia: _______________________________', after=6)
D.pie()
D.save('CALENDARIO_ANUAL_2027_SUSCRIPCION')

# =====================================================================
# 2. ACTA DE MIGRACION
# =====================================================================
D = Doc(9.3)
D.cab('ACTA DE MIGRACIÓN AL PROGRAMA POR SUSCRIPCIÓN',
      'Cláusula 22 del contrato de suscripción · Para estudiantes que vienen del programa de niveles de la academia · Original para el expediente, copia para el estudiante')
D.t('En Bucaramanga, el ____ de ________ de ______, entre GLOBAL TEACHER S.A.S. (LA ACADEMIA) y ________________________________________, identificado con C.C. ________________ (EL ESTUDIANTE / EL SUSCRIPTOR), se acuerda lo siguiente:')
D.h('1. Contrato anterior que se cierra', before=4)
D.tabla([
    ['Dato', 'Valor'],
    ['Contrato de matrícula No. y fecha', '____________________'],
    ['Programa y niveles contratados', '____________________________________'],
    ['Niveles cursados y aprobados (con certificado)', '____________________________________'],
    ['Nivel en curso al momento de la migración (si lo hay)', '____________________  Horas cursadas: ______ de ______'],
    ['Valor total del contrato anterior', '$________________'],
    ['Total pagado a la fecha', '$________________'],
    ['Valor de lo cursado (niveles aprobados a la tarifa individual pactada en ese contrato; el nivel en curso en proporción a las horas asistidas)', '$________________'],
    ['Saldo a cargo del estudiante: lo cursado menos lo pagado, si es positivo (más intereses de cuotas vencidas, si los hay). Las cuotas del contrato anterior por niveles no cursados no se cobran', '$________________'],
    ['Saldo pagado y no cursado que se abona a la suscripción', '$________________'],
], [9.6, 7.8], bold_first=True)
D.h('2. Acuerdo')
D.n(1, 'Lo que EL ESTUDIANTE debe del contrato anterior (lo cursado menos lo pagado) es $________________. Lo paga de una de estas formas (marque una):')
D.t('(   ) No debe nada: el saldo es cero o quedó a su favor.', after=1)
D.t('(   ) De contado, a más tardar el ____ de ________ de ______, antes del primer periodo de la suscripción.', after=1)
D.t('(   ) En ______ cuotas mensuales (máximo tres) de $________________ cada una, que paga junto con las mensualidades de los periodos 1 a ____ de la suscripción.', after=1)
D.t('El paz y salvo del contrato anterior (numeral 3) se firma cuando termina de pagar; hasta entonces el pagaré anterior se conserva solo por este saldo. Una cuota no pagada se maneja como un mes sin pago (cláusula 12 del contrato de suscripción).', after=3)
D.n(2, 'El saldo pagado y no cursado, por valor de $________________, se ABONA a los periodos del contrato de suscripción en el orden de su causación: cubre completos los periodos ____ a ____ del plan ____________ y $________________ del periodo siguiente.')
D.n(3, 'El contrato anterior queda terminado y, pagado el saldo del numeral 1, las partes se declaran a PAZ Y SALVO respecto de él. El pagaré suscrito con ese contrato, si lo hubo, se anula y se devuelve o destruye en ese momento en presencia del SUSCRIPTOR. Cesa hacia el futuro la autorización de reporte respecto de ese contrato.')
D.n(4, 'Los certificados de los niveles aprobados en el contrato anterior conservan su validez y se entregan con esta acta. Certificados entregados (nivel o "ninguno"): ____________________. El nivel en curso no aprobado no genera certificado; el estudiante continúa ese nivel en la suscripción.')
D.n(5, 'EL ESTUDIANTE firma en este mismo acto el contrato de suscripción y su ANEXO DE CONDICIONES, con el plan y la modalidad marcados allí. La fecha de inicio de su primer periodo es el ____ de ________ de ______.')
D.n(6, 'Ningún beneficio, beca o condición del contrato anterior se traslada a la suscripción, salvo el abono del numeral 2. En particular, EL ESTUDIANTE declara saber que la suscripción NO tiene garantía de aprendizaje por escrito ni ruta asegurada de A1 a B2: cada nivel se pasa aprobando el examen de nivel, a su propio ritmo, según el contrato de suscripción y su anexo de condiciones.')
D.firmas([('EL SUSCRIPTOR / ESTUDIANTE', ''), ('REPRESENTANTE LEGAL (si aplica)', ''), ('POR LA ACADEMIA', '')])
D.t('Anexos de esta acta: liquidación del contrato anterior · comprobante del pago del saldo · pagaré anulado (si lo hubo) · certificados entregados.', size=8.5, color=GRIS)
D.pie()
D.save('ACTA_MIGRACION_NIVELES_A_SUSCRIPCION')

# =====================================================================
# 3. ACTA DE PAZ Y SALVO Y CIERRE
# =====================================================================
D = Doc(10)
D.cab('ACTA DE PAZ Y SALVO Y CIERRE DEL CONTRATO DE SUSCRIPCIÓN',
      'Cláusula 18 del contrato de suscripción · Original para el expediente, copia para el estudiante')
D.t('En Bucaramanga, el ____ de ________ de ______, GLOBAL TEACHER S.A.S. (LA ACADEMIA) y ________________________________________, C.C. ________________ (EL SUSCRIPTOR / EL ESTUDIANTE), cierran el contrato de suscripción firmado el ____ de ________ de ______, plan ____________, en los siguientes términos:')
D.h('1. Causa del cierre (marque una)', before=4)
D.tabla([
    ['☐  Vencimiento de los doce periodos sin prórroga', '☐  Terminación por el estudiante, contrato a 12 meses (cláusula 16.A)'],
    ['☐  Terminación por el estudiante, sin permanencia (cláusula 17)', '☐  Terminación por el estudiante, pago anual (cláusula 16.B)'],
    ['☐  Retracto dentro de los 5 días hábiles (cláusula 14)', '☐  Terminación por la academia (cláusulas 15, 18 o 23): causa ____________________'],
], [8.7, 8.7], header=False)
D.h('2. Liquidación')
D.tabla([
    ['Concepto', 'Valor'],
    ['Periodos cursados o iniciados: ______ de 12. Último día con servicio: ____ / ____ / ______', '—'],
    ['Total pagado por EL SUSCRIPTOR', '$________________'],
    ['Contrato a 12 meses: beneficio recibido por la tarifa preferencial, según la fórmula del ANEXO DE CONDICIONES (nunca los periodos faltantes)', '$________________'],
    ['Pago anual: periodos cursados o iniciados liquidados a la tarifa sin permanencia', '$________________'],
    ['Periodos causados y no pagados, con intereses moratorios a la tasa máxima legal', '$________________'],
    ['Derechos de examen, supletorios o libros pendientes de pago', '$________________'],
    ['SALDO A FAVOR DEL ESTUDIANTE (se devuelve dentro de los 30 días siguientes, el ____ / ____ / ______)', '$________________'],
    ['SALDO A CARGO DEL SUSCRIPTOR (se paga dentro de los 30 días siguientes, el ____ / ____ / ______)', '$________________'],
], [12.4, 5.0], bold_first=False)
D.h('3. Cierre')
D.n(1, 'Pagado o devuelto el saldo del numeral 2, las partes se declaran mutuamente a PAZ Y SALVO por todo concepto derivado del contrato de suscripción.')
D.n(2, 'El pagaré suscrito, si lo hubo, se anula y se devuelve o destruye en este acto en presencia del SUSCRIPTOR. Cesa hacia el futuro la autorización de reporte a operadores de información respecto de este contrato.')
D.n(3, 'Certificados de nivel obtenidos y entregados: ____________________. Diplomas de asistencia entregados: ______. Conservan su validez.')
D.n(4, 'Horas asistidas acumuladas en el nivel en curso: ______ de ______. No generan certificado ni saldo; si el estudiante contrata de nuevo, la academia decide por escrito si las reconoce.')
D.n(5, 'El estudiante declara que no tiene reclamación pendiente distinta de las consignadas aquí: ________________________________________.')
D.firmas([('EL SUSCRIPTOR / ESTUDIANTE', ''), ('REPRESENTANTE LEGAL (si aplica)', ''), ('POR LA ACADEMIA', '')])
D.pie()
D.save('ACTA_PAZ_Y_SALVO_CIERRE_SUSCRIPCION')

# =====================================================================
# 4. CARTA DE AVISO DE VENCIMIENTO
# =====================================================================
D = Doc(10.5)
D.cab('AVISO DE VENCIMIENTO DE LOS DOCE PERIODOS', 'Cláusula 17 del contrato de suscripción · Se envía por correo electrónico al menos 30 días antes del vencimiento · Plantilla')
D.t('Bucaramanga, ____ de ________ de ______')
D.t('Señor(a) ________________________________________')
D.t('Asunto: vencimiento de los doce periodos de su suscripción el ____ de ________ de ______', bold=True)
D.t('Reciba un cordial saludo.')
D.t('Le informamos que el ____ de ________ de ______ se completan los doce periodos con servicio de su contrato de suscripción, plan ____________, modalidad ____________, firmado el ____ de ________ de ______. A la fecha usted ha cursado ______ periodos, acumula ______ horas asistidas, ha obtenido los certificados de nivel ____________ y ______ diplomas de asistencia.')
D.t('A partir de esa fecha usted tiene tres opciones. No necesita firmar nada para la primera.', after=2)
D.n(1, 'Continuar mes a mes, al mismo valor de su último periodo ($________________) y sin costo adicional. Es lo que ocurre si no nos indica otra cosa: su contrato sigue periodo a periodo y usted puede terminarlo en cualquier momento escribiendo a este mismo correo, sin penalidad.')
D.n(2, 'Firmar un nuevo contrato a doce meses con la tarifa preferencial vigente en ese momento, que le informamos por este medio si lo solicita.')
D.n(3, 'Terminar la suscripción al vencimiento. Para ello basta responder este correo indicándolo. Su último día con servicio será el ____ de ________ de ______ y firmaremos el acta de paz y salvo y cierre, con la devolución o el pago del saldo que resulte, si lo hay.')
D.t('Si continúa, las horas asistidas de su nivel en curso se conservan y siguen contando para su certificado. Si termina, las horas del nivel no completado no generan certificado ni saldo.', after=3)
D.t('Cualquier duda la atendemos por este correo en un plazo máximo de 15 días hábiles.')
D.t('Cordialmente,', after=8)
D.t('Departamento de Experiencia al Cliente', bold=True, after=0)
D.t('Heiiu English Academy', after=8)
D.t('Nota interna (no se envía): esta carta se programa el día en que se registra el contrato, con fecha de envío 30 días antes del vencimiento calculado según el calendario anual (el cierre de fin de año corre la fecha). Se envía desde el correo de Experiencia al Cliente y se archiva en el expediente.', size=8.5, color=GRIS)
D.pie()
D.save('CARTA_AVISO_VENCIMIENTO_12_PERIODOS')
