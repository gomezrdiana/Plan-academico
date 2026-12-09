# -*- coding: utf-8 -*-
"""PAGARE con espacios en blanco + CARTA DE INSTRUCCIONES para el contrato de SUSCRIPCION (9/12/2026).

Adaptado del formato PAGARE_Y_CARTA_HEIIU_v2_APROBADO.docx (VoBo abogado 06/09/2026, programa de niveles).
Cambios frente al v2, exigidos por el contrato de suscripcion (cl. 15, 16, 18 y 22):
- Sin clausula aceleratoria: nunca se diligencia por periodos futuros ni por los doce periodos.
- Valor = periodos causados y no pagados + liquidacion de la cl. 16 o saldo del acta de migracion + intereses de mora. Sin gastos de cobranza.
- Evento: mora de 30 dias en una suma exigible. Una sola cuota por el saldo exigible.
- Se anula con el ACTA DE PAZ Y SALVO (cl. 18).
- Lo firma SOLO el contrato a 12 meses (sin permanencia y pago anual de contado no llevan pagare; decision 50 corregida el 9/12).
Salida: 2_FINAL/LEGAL/PAGARE_Y_CARTA_SUSCRIPCION_v1.docx (PDF con Word). Rayas ____ para lo variable; sin corchetes.
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77)
OUT = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos\PROGRAMA SUBSCRIPCION\2_FINAL\LEGAL'
VERSION = 'Versión suscripción v1 (9/12/2026), adaptada del formato aprobado por el abogado el 06/09/2026 · Formato oficial Heiiu'

d = Document()
for s in d.sections:
    s.top_margin = Cm(1.3); s.bottom_margin = Cm(1.0); s.left_margin = Cm(1.8); s.right_margin = Cm(1.8)
d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(9.5)


def t(txt, bold=False, after=3, size=9.5, color=None, center=False, before=0):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(txt); r.bold = bold; r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    return p


def cl(titulo, txt):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(3)
    r = p.add_run(titulo + ' '); r.bold = True; r.font.size = Pt(9.5)
    r = p.add_run(txt); r.font.size = Pt(9.5)


def firmas():
    for quien in ('FIRMA DEL DEUDOR', 'FIRMA DEL CODEUDOR SOLIDARIO (si aplica)'):
        t('_____________________________________________', after=0, before=8)
        t(quien, bold=True, after=1)
        t('NOMBRE: ______________________________________  C.C.: ______________________', after=1)
        t('DIRECCIÓN: ____________________________________  TELÉFONO: __________________', after=1)
        t('HUELLA ÍNDICE DERECHO:  [        ]', after=2)


# ===================== PAGARÉ =====================
t(VERSION, size=7.5, color=GRIS, center=True, after=4)
t('PAGARÉ CON ESPACIOS EN BLANCO No. ______', bold=True, size=12.5, color=NAR, center=True, after=0)
t('Bucaramanga, Santander', size=9, color=GRIS, center=True, after=6)
t('Yo (nosotros), identificado(s) como aparece al pie de nuestras firmas, obrando en nombre propio y en calidad de deudor(es) solidario(s), '
  'por medio del presente PAGARÉ nos obligamos a pagar incondicional y solidariamente a la orden de GLOBAL TEACHER S.A.S., identificada con '
  'N.I.T. 900.422.478-2 (institución que opera bajo la marca HEIIU ENGLISH ACADEMY), o a quien represente sus derechos, en sus oficinas de la '
  'ciudad de Bucaramanga, la suma de _________________________________________________ ($________________________), pagadera el día ____ '
  'del mes de ____________ del año ______.')
t('Lo anterior conforme a las siguientes condiciones:', after=2)
cl('PRIMERA — ORIGEN DE LA OBLIGACIÓN:', 'el presente título valor garantiza exclusivamente las obligaciones de pago EFECTIVAMENTE EXIGIBLES '
   'derivadas del Contrato de Suscripción al Programa de Inglés por Sesiones No. ________ suscrito el ____/____/________ entre el(los) '
   'firmante(s) y GLOBAL TEACHER S.A.S., plan ____________, modalidad ____________, conforme a sus cláusulas 15, 16 y 22, y del Acta de '
   'Migración, si la hubo.')
cl('SEGUNDA — SIN ACELERACIÓN NI PERIODOS FUTUROS:', 'este título NO se diligencia por los periodos futuros del contrato ni por la totalidad '
   'de los doce periodos. Solo respalda los periodos ya causados y no pagados, el saldo de la liquidación de la cláusula 16 o del Acta de '
   'Migración, y sus intereses de mora. La mera tolerancia frente a retrasos no constituye renuncia a los derechos del acreedor.')
cl('TERCERA — INTERESES:', 'a partir del vencimiento de cada suma exigible y sin necesidad de requerimiento para constituir en mora, se causarán '
   'intereses de mora a la tasa máxima legal permitida certificada por la Superintendencia Financiera de Colombia, o quien haga sus veces, '
   'sobre el capital insoluto y por el tiempo que dure la mora.')
cl('CUARTA — IMPUESTOS:', 'los impuestos que se causen con ocasión de la suscripción del presente título serán de cargo del(los) deudor(es).')
cl('QUINTA — IMPUTACIÓN DE PAGOS:', 'los abonos parciales no implican novación y se imputarán primero a intereses y luego a capital. '
   'Declaramos excusada la presentación para el pago y el aviso de rechazo.')
cl('SEXTA — ANULACIÓN:', 'el presente título se anula y se devuelve o destruye en presencia del deudor con la firma del ACTA DE PAZ Y SALVO '
   'Y CIERRE del contrato (cláusula 18), o al terminar el contrato sin sumas exigibles pendientes.')
t('Se suscribe en la ciudad de Bucaramanga a los ____ días del mes de ____________ del año ________.', before=4)
firmas()

d.add_page_break()

# ===================== CARTA DE INSTRUCCIONES =====================
t(VERSION, size=7.5, color=GRIS, center=True, after=4)
t('CARTA DE INSTRUCCIONES PARA EL DILIGENCIAMIENTO DE PAGARÉ CON ESPACIOS EN BLANCO', bold=True, size=12, color=NAR, center=True, after=0)
t('(Artículo 622 del Código de Comercio — acompaña siempre al Pagaré No. ______)', size=9, color=GRIS, center=True, after=6)
t('Bucaramanga, ____/____/________', after=4)
t('Señores GLOBAL TEACHER S.A.S. — N.I.T. 900.422.478-2 (HEIIU ENGLISH ACADEMY). E.S.D.', after=4)
t('Yo (nosotros), identificado(s) como aparece al pie de nuestras firmas, en calidad de deudor(es) solidario(s) y suscriptor(es) del pagaré con '
  'espacios en blanco No. ______ que entregamos junto con la presente, autorizamos expresa e irrevocablemente a GLOBAL TEACHER S.A.S., o a quien '
  'represente sus derechos, para diligenciar los espacios en blanco de dicho pagaré, conforme al artículo 622 del Código de Comercio y a las '
  'siguientes instrucciones:', after=4)
cl('1. EVENTO QUE AUTORIZA EL DILIGENCIAMIENTO:', 'mora superior a treinta (30) días calendario en cualquiera de las sumas EXIGIBLES del Contrato de '
   'Suscripción No. ________ del ____/____/________, a saber: un periodo causado y no pagado (servicio efectivamente recibido), el saldo de la '
   'liquidación de la cláusula 16 vencido su plazo de pago, o el saldo del Acta de Migración vencido su plazo. El pagaré no podrá diligenciarse por '
   'obligaciones distintas de las de ese contrato ni por periodos futuros.')
cl('2. VALOR:', 'el pagaré se diligenciará únicamente por el saldo exigible a la fecha del diligenciamiento, integrado por: (a) los periodos causados y '
   'no pagados; (b) el saldo de la liquidación de la cláusula 16 (beneficio de la tarifa preferencial por los periodos cursados, nunca los periodos '
   'que faltan) o del Acta de Migración; y (c) los intereses de mora liquidados a la tasa máxima legal vigente certificada por la Superintendencia '
   'Financiera. Ningún otro concepto podrá incluirse: ni periodos futuros, ni sanciones, ni cláusula penal, ni gastos de cobranza.')
cl('3. FECHA DE VENCIMIENTO:', 'la del día de su diligenciamiento, sin que pueda ser anterior al evento descrito en la instrucción 1.')
cl('4. NÚMERO DEL TÍTULO:', 'el asignado por la numeración interna consecutiva del acreedor.')
cl('5. DATOS DEL(LOS) DEUDOR(ES):', 'los espacios de nombres, identificaciones y dirección se llenarán con los datos de los aquí firmantes, según '
   'la información suministrada al firmar el contrato de suscripción.')
cl('6. FORMA DE PAGO:', 'una sola cuota por el saldo exigible, con vencimiento en la fecha del diligenciamiento.')
cl('7. ANULACIÓN:', 'el pagaré y esta carta se anulan con la firma del ACTA DE PAZ Y SALVO Y CIERRE (cláusula 18) y se devuelven o destruyen en '
   'presencia del deudor. Si el contrato termina sin sumas exigibles pendientes, la anulación es inmediata.')
cl('8. ERRORES FORMALES:', 'los errores puramente formales e involuntarios de diligenciamiento podrán ser aclarados o corregidos por el acreedor '
   'sin alterar las condiciones aquí instruidas.')
t('DECLARAMOS: que recibimos COPIA de esta carta y del pagaré que suscribimos en blanco; que sus espacios se llenarán únicamente conforme a estas '
  'instrucciones; y que las obligaciones que respaldan constan en el contrato de suscripción y su Anexo de Condiciones, de los cuales también '
  'recibimos copia.', before=4)
t('En constancia se firma en Bucaramanga a los ____ días del mes de ____________ del año ________.')
firmas()
t('RECIBÍ COPIA (iniciales del deudor): ________   ·   Archivo Heiiu: Contrato de suscripción No. ________ — carpeta del estudiante.', size=8.5, color=GRIS, before=4)

os.makedirs(OUT, exist_ok=True)
p = os.path.join(OUT, 'PAGARE_Y_CARTA_SUSCRIPCION_v1.docx'); d.save(p); print('OK', p)
