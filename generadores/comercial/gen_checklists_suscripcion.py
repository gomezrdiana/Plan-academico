# -*- coding: utf-8 -*-
"""Dos hojas de chequeo de la suscripcion (9/12/2026), por ROL, sin nombres:
1. CHECKLIST_ASESORA_SUSCRIPCION      que envia, que recibe, que entrega.
2. CHECKLIST_ADMINISTRATIVA_SUSCRIPCION  que debe recibir firmado y revisar antes de archivar.
Salida: 2_FINAL/COMERCIAL/*.docx (PDF con Word). Palabras clave, una pagina cada una.
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x77, 0x77, 0x77)
OUT = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos\PROGRAMA SUBSCRIPCION\2_FINAL\COMERCIAL'
os.makedirs(OUT, exist_ok=True)


def doc(titulo, sub, bloques, nunca=None):
    d = Document()
    for s in d.sections:
        s.top_margin = Cm(1.2); s.bottom_margin = Cm(0.9); s.left_margin = Cm(1.7); s.right_margin = Cm(1.7)
    d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(10)

    def t(txt, bold=False, size=10, color=None, after=2, before=0, center=False):
        p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
        if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(txt); r.bold = bold; r.font.size = Pt(size)
        if color: r.font.color.rgb = color
        return p

    t('heiiu  ·  english academy', bold=True, size=11, color=NAR, center=True, after=0)
    t(titulo, bold=True, size=14, color=NAR, center=True, after=0)
    t(sub, size=8.5, color=GRIS, center=True, after=6)
    # dos columnas con tabla sin bordes
    tb = d.add_table(rows=1, cols=2)
    izq, der = tb.rows[0].cells
    mitad = (len(bloques) + 1) // 2
    for col, parte in ((izq, bloques[:mitad]), (der, bloques[mitad:])):
        col.width = Cm(8.8)
        first = True
        for enc, items in parte:
            p = col.paragraphs[0] if first else col.add_paragraph(); first = False
            p.paragraph_format.space_before = Pt(5); p.paragraph_format.space_after = Pt(1)
            r = p.add_run(enc); r.bold = True; r.font.size = Pt(10.5); r.font.color.rgb = NAR
            for it in items:
                p = col.add_paragraph(); p.paragraph_format.space_after = Pt(0.5); p.paragraph_format.left_indent = Cm(0.1)
                r = p.add_run('☐  ' + it); r.font.size = Pt(9.5)
    if nunca:
        t('NUNCA', bold=True, size=10.5, color=NAR, before=6, after=1)
        t('   ·   '.join(nunca), size=9.5, after=4)
    t('Fecha: ____ / ____ / ________      Contrato No. ________      Estudiante: ______________________________      Revisó: ____________', size=9, color=GRIS, before=6)
    return d


# ===================== 1. ASESORA =====================
d = doc('HOJA DE CHEQUEO · ASESORA COMERCIAL', 'Programa por suscripción · una por cada matrícula · se entrega a la administrativa con la carpeta', [
    ('ANTES DEL PAGO · ENVÍA POR CORREO al estudiante o representante legal, CON COPIA a suscripciones@heiiu.com', [
        'Página de venta (PDF)',
        'Condiciones del programa (PDF) + "léelas antes del pago"',
        'Las dos tarifas explicadas de palabra: 12 meses o sin permanencia (ya van en el PDF)',
        'La copia a suscripciones@ es la prueba; WhatsApp solo como refuerzo. Quejas van a experiencialcliente@, no aquí',
    ]),
    ('RECIBE DEL CLIENTE', [
        'Foto del documento de identidad',
        'Nombre, C.C., dirección, correo, teléfono, EPS, ocupación',
        'Menor de edad: datos y C.C. del representante legal',
        'Nivel: prueba de ubicación o certificado de niveles',
        'Plan y modalidad elegidos',
        'Comprobante de pago a cuenta oficial (nunca a personas)',
    ]),
    ('EN LA FIRMA (impreso en OFICIO)', [
        'Contrato cara 1 completa: fechas en cajitas, plan, modalidad, nivel, material, libros, forma de pago',
        'Casilla "Anexos entregados" marcada',
        'Recuadro uso de imagen: SÍ o NO + firma + C.C.',
        'Firmas con C.C.: suscriptor, estudiante, representante legal (menor), asesor',
        'Iniciales en las 26 cláusulas: estudiante (y representante legal si es menor)',
        'Pagaré + carta firmados, con huella: ÚNICAMENTE contrato con permanencia (12 meses). No aplica sin permanencia ni pago de contado',
        'Viene de niveles: acta de migración firmada',
    ]),
    ('ENTREGA AL CLIENTE', [
        'Copia del contrato',
        'Condiciones impresas (oficio, frente y vuelta)',
        'Copia del pagaré y la carta (solo con permanencia)',
        'Le dijo que el kit de bienvenida se entrega en la PRIMERA CLASE, no hoy (el material se paga hoy)',
    ]),
    ('ENTREGA A LA ADMINISTRATIVA (carpeta)', [
        'Contrato original',
        'Pagaré + carta originales (solo con permanencia)',
        'Acta de migración (si aplica)',
        'Copia del documento',
        'Comprobante de pago',
        'Correo de condiciones enviado con copia (no hace falta captura)',
        'Esta hoja firmada',
    ]),
], nunca=['Prometer resultados, nativos, empleo o visa', 'Decir "descuento", "cupos limitados", "sin intereses"', 'Dinero en cuenta personal', 'Reservar sin pago'])
p = os.path.join(OUT, 'CHECKLIST_ASESORA_SUSCRIPCION.docx'); d.save(p); print('OK', p)

# ===================== 2. ADMINISTRATIVA =====================
d = doc('HOJA DE CHEQUEO · ADMINISTRATIVA', 'Programa por suscripción · qué debe llegar firmado · si falta algo, se devuelve a la asesora; no se archiva incompleto', [
    ('CONTRATO (oficio, 2 caras)', [
        'Cara 1 sin espacios vacíos',
        'Fechas: suscripción, inicio, vencimiento',
        'Plan + modalidad marcados; nivel de ingreso',
        'Uso de imagen: SÍ o NO marcado y firmado',
        'Firmas con C.C.: asesor, suscriptor, estudiante, representante legal (menor)',
        '26 iniciales en la cara 2',
        'Casilla "Anexos entregados" marcada',
    ]),
    ('PAGARÉ · únicamente contrato con permanencia; no aplica sin permanencia ni pago de contado', [
        'Pagaré firmado + huella',
        'Carta de instrucciones firmada + huella',
        '"Recibí copia" con iniciales',
        'Número de contrato en los dos',
    ]),
    ('SI APLICA', [
        'Acta de migración firmada + liquidación + certificados anotados',
        'Menor: representante legal firmó y puso C.C.',
    ]),
    ('SOPORTES', [
        'Copia del documento de identidad',
        'Comprobante de pago a cuenta oficial, valor correcto (tarifa + material + libro)',
        'Correo de condiciones en suscripciones@heiiu.com, con fecha anterior al pago',
        'Hoja de chequeo de la asesora firmada',
    ]),
    ('REGISTRO', [
        'Número de contrato asignado',
        'Carpeta física + escaneo',
        'Alta en reservas; fecha de pago mensual anotada',
        'Material pagado: kit en la lista de entrega de la primera clase (se compra con esa caja)',
        'Suma al conteo de matrículas (meta 60 / mínimo 30)',
    ]),
])
p = os.path.join(OUT, 'CHECKLIST_ADMINISTRATIVA_SUSCRIPCION.docx'); d.save(p); print('OK', p)
