# -*- coding: utf-8 -*-
"""Cartas Business/Student Partner v4 (27/11/2026).

Cambios frente a la v3 (gen_cartas_partners.py, 14/09/2026):
- Destinatario: Gerente de Talento Humano (antes Recursos Humanos).
- Se quita el tope "1.5 SMMLV": el art. 3.5 del Reglamento del Fondo ya no lo tiene
  (todo colaborador con carta de postulacion entra a la beca de convenio; la empresa
  elige hasta 3 Becas [Empresa] por trimestre; cubre conyuge e hijos desde 12 anos).
- Paso concreto para aliarse (convenio + contacto de talento humano + cartas de postulacion),
  sin corchetes.
- Reunion de 20 minutos.
- Comparativa unica permitida: "unica academia presencial de Bucaramanga con garantia de
  aprendizaje por escrito".
- Pie con la linea oficial 317 717 3641.
Las firma GERENCIA. El unico corchete que queda es [Nombre de la empresa], que se
reemplaza antes de imprimir.
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

NARANJA = RGBColor(0xE5, 0x4C, 0x09)
GRIS = RGBColor(0x77, 0x77, 0x77)
BASE = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\B2B'


def nuevo():
    doc = Document()
    for s in doc.sections:
        s.top_margin = Cm(2.0); s.bottom_margin = Cm(1.8); s.left_margin = Cm(2.3); s.right_margin = Cm(2.3)
    doc.styles['Normal'].font.name = 'Calibri'
    doc.styles['Normal'].font.size = Pt(11.5)
    return doc


def cabecera(doc):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('heiiu'); r.bold = True; r.font.size = Pt(26); r.font.color.rgb = NARANJA
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('· english academy ·'); r.font.size = Pt(10); r.font.color.rgb = GRIS
    doc.add_paragraph()


def pie(doc):
    doc.add_paragraph()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Heiiu English Academy · heiiu.com · 317 717 3641 · Carrera 27 # 48-49, segundo piso, Bucaramanga')
    r.font.size = Pt(9.5); r.font.color.rgb = GRIS


def parrafo(doc, txt, bold=False):
    p = doc.add_paragraph(); r = p.add_run(txt); r.font.size = Pt(11.5); r.bold = bold
    p.paragraph_format.space_after = Pt(10)
    return p


# ============ CARTA 1: BUSINESS PARTNER v4 ============
doc = nuevo(); cabecera(doc)
parrafo(doc, 'Bucaramanga, ____ de diciembre de 2026')
parrafo(doc, 'Señor(a):\nGerente de Talento Humano — [Nombre de la empresa]')
parrafo(doc, 'Asunto: Alianza Heiiu Business Partner — becas de inglés para su equipo, sin costo para la empresa', bold=True)
parrafo(doc, 'En Heiiu English Academy formamos estudiantes que buscan convertirse en la mejor versión de sí mismos aprendiendo inglés. Queremos invitar a [Nombre de la empresa] a convertirse en Heiiu Business Partner dentro de nuestra iniciativa Go Above and Beyond, que reconoce el esfuerzo de los colaboradores destacados de nuestras empresas aliadas con becas de formación en inglés del Fondo de Becas institucional Heiiu.')
parrafo(doc, 'Así funciona: todo colaborador que presente la carta de postulación de su empresa accede a la beca de convenio del Fondo en nuestro programa completo, de A1 a B2, con 575 horas presenciales certificadas. Además, cada trimestre la empresa elige hasta tres colaboradores destacados para la Beca con el nombre de su empresa, que suma los libros del programa y prioridad de cupo. El beneficio cubre también al cónyuge y a los hijos desde los 12 años. La alianza no tiene ningún costo para la empresa: es un beneficio de bienestar que usted entrega y nosotros respaldamos.')
parrafo(doc, 'Para aliarse, la empresa solo firma el convenio Heiiu Business Partner, designa un contacto de talento humano y emite las cartas de postulación. Nos respalda una licencia de funcionamiento desde 2012, programas registrados, certificación de calidad ICONTEC y una garantía de aprendizaje por escrito: somos la única academia presencial de Bucaramanga que la ofrece.')
parrafo(doc, 'Con gusto agendamos una reunión de 20 minutos para presentarle las condiciones del programa y la fecha del próximo grupo. Quedamos atentos a su respuesta en los próximos días.')
parrafo(doc, 'Cordialmente,')
parrafo(doc, 'Gerencia — Heiiu English Academy', bold=True)
pie(doc)
doc.save(BASE + r'\CARTA_BUSINESS_PARTNER_v4.docx'); print('OK business v4')

# ============ CARTA 2: STUDENT PARTNER v4 ============
doc = nuevo(); cabecera(doc)
parrafo(doc, 'Bucaramanga, ____ de diciembre de 2026')
parrafo(doc, 'Señor(a):\nGerente de Talento Humano — [Nombre de la empresa]')
parrafo(doc, 'Asunto: Alianza Heiiu Student Partner — talento con inglés verificado para sus vacantes, sin costo', bold=True)
parrafo(doc, 'En Heiiu English Academy formamos estudiantes que buscan convertirse en la mejor versión de sí mismos aprendiendo inglés. Queremos invitar a [Nombre de la empresa] a convertirse en Heiiu Student Partner dentro de nuestra iniciativa Go Above and Beyond, que conecta a nuestros egresados destacados con empresas del sector real de la economía.')
parrafo(doc, 'Nuestros egresados destacados terminan su programa con nivel certificado por evaluador externo, un portafolio real de su progreso y un proyecto de graduación tangible. Como Heiiu Student Partner, su empresa tendrá acceso preferente a esa vitrina de talento: cuando abra vacantes que requieran inglés, le presentamos los perfiles destacados, con su video de presentación en inglés incluido, sin costo, sin exclusividad y sin ninguna obligación de contratación. La decisión siempre es suya; nosotros solo le acercamos talento verificado y le ahorramos la parte más lenta del reclutamiento bilingüe.')
parrafo(doc, 'Para aliarse, la empresa solo nos indica los perfiles con inglés que suele necesitar y nos designa un contacto de talento humano. Nos respalda una licencia de funcionamiento desde 2012, programas registrados, certificación de calidad ICONTEC y una garantía de aprendizaje por escrito: somos la única academia presencial de Bucaramanga que la ofrece.')
parrafo(doc, 'Con gusto agendamos una reunión de 20 minutos para presentarle el funcionamiento de la vitrina de egresados y los criterios con los que seleccionamos a los destacados. Quedamos atentos a su respuesta en los próximos días.')
parrafo(doc, 'Cordialmente,')
parrafo(doc, 'Gerencia — Heiiu English Academy', bold=True)
pie(doc)
doc.save(BASE + r'\CARTA_STUDENT_PARTNER_v4.docx'); print('OK student v4')
