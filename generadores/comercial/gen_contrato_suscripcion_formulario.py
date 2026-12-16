# -*- coding: utf-8 -*-
"""
Convierte CONTRATO_SUSCRIPCION_HEIIU_2027_PARA_FIRMA.pdf (render de Edge del HTML) en un PDF
con campos de formulario (AcroForm) que se llenan en Adobe Acrobat Reader y se guardan.

- Cada raya dibujada (border-bottom de <i>) y cada raya escrita con guiones bajos se vuelve un campo de texto.
- Cada cuadrito de 7,5 pt (.ck) se vuelve una casilla.
- Cada cuadrito de 9 x 10,5 pt (.dt, fechas) se vuelve un campo de 1 caracter (dd/mm/aaaa).
- Las rayas de firma y las de iniciales de las clausulas (pag. 2) se dejan a mano.

Uso (desde la raiz): python -X utf8 generadores/comercial/gen_contrato_suscripcion_formulario.py
"""
import os, re, shutil, unicodedata
import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = os.path.join(ROOT, 'recursos', 'comercial', 'productos', 'PROGRAMA SUBSCRIPCION')
SRC = os.path.join(BASE, '2_FINAL', 'LEGAL', 'CONTRATO_SUSCRIPCION_HEIIU_2027_PARA_FIRMA.pdf')
OUT = os.path.join(BASE, '2_FINAL', 'LEGAL', 'CONTRATO_SUSCRIPCION_HEIIU_2027_PARA_FIRMA_FORMULARIO.pdf')
OUT_CLIENTE = os.path.join(BASE, '3_CLIENTE', os.path.basename(OUT))

SECCIONES = [
    ('Fecha de suscripci', 'fechas'),
    ('SUSCRIPTOR (quien contrata', 'suscriptor'),
    ('INFORMACI', 'estudiante'),
    ('REPRESENTANTE LEGAL (obligatorio', 'representante'),
    ('PLAN CONTRATADO', 'plan'),
    ('USO DE IMAGEN', 'imagen'),
    ('Firma del SUSCRIPTOR', 'firmas'),
]


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_').lower()[:40]


def cy(w):
    return (w[1] + w[3]) / 2


def row_words(words, ytop, ybot):
    return [w for w in words if ytop <= cy(w) <= ybot]


RENOMBRA_TEXTO = {  # (seccion, etiqueta detectada) -> etiqueta buena
    ('plan', 'contado'): 'Valor anual de contado',
    ('plan', 'No.'): 'Pagaré No.',
    ('plan', ''): 'Nivel del examen incluido',
}
RENOMBRA_CTX = {  # (seccion, etiqueta de la casilla) -> contexto bueno
    ('plan', 'En sede'): 'Forma de pago',
    ('plan', 'B2'): 'Nivel de ingreso (prueba de ubicación)',
    ('plan', 'Sin permanencia'): 'Modalidad',
    ('plan', ''): 'Modalidad',  # tercera casilla: Pago anual de contado (el texto queda en la linea siguiente)
    ('imagen', 'SÍ'): 'Uso de imagen y testimonio',
    ('imagen', 'NO'): 'Uso de imagen y testimonio',
}
RENOMBRA_CASILLA = {('plan', ''): 'Pago anual de contado'}


def label_left(words, x_right, ytop, ybot, max_gap=200, max_words=10):
    """etiqueta a la izquierda de x_right en la fila [ytop, ybot]: desde la palabra mas cercana
    hacia la izquierda, hasta encontrar el inicio (palabra con mayuscula) sin saltar huecos grandes."""
    cand = [w for w in row_words(words, ytop, ybot) if w[2] <= x_right + 2 and w[2] >= x_right - max_gap and not re.fullmatch(r'_+|\$', w[4])]
    cand.sort(key=lambda w: -w[2])
    out = []
    last_x0 = None
    for w in cand[:max_words]:
        if last_x0 is not None and last_x0 - w[2] > 7:
            break  # hueco grande: otra columna
        out.insert(0, w[4])
        last_x0 = w[0]
        if w[4][:1].isupper() and (len(out) == 1 or not w[4].endswith(':') or True):
            # seguimos hasta hallar la palabra con mayuscula que abre la etiqueta
            if w[4][:1].isupper():
                break
    return ' '.join(out).strip()


def label_right(words, r):
    cand = [w for w in row_words(words, r.y0 - 1, r.y1 + 1) if r.x1 - 1 <= w[0] <= r.x1 + 12]
    cand.sort(key=lambda w: w[0])
    if not cand:
        return ''
    out = [cand[0][4]]
    nxt = [w for w in row_words(words, r.y0 - 1, r.y1 + 1) if cand[0][2] < w[0] <= cand[0][2] + 5]
    if nxt and (out[0].endswith(',') or len(out[0]) <= 3):
        out.append(min(nxt, key=lambda w: w[0])[4])
    return ' '.join(out)


def section_of(y, bands):
    name = 'cabecera'
    for by, bname in bands:
        if y >= by:
            name = bname
    return name


def text_widget(rect, name, label, maxlen=0, fontsize=8):
    w = fitz.Widget()
    w.field_type = fitz.PDF_WIDGET_TYPE_TEXT
    w.field_name = name
    w.field_label = label
    w.rect = rect
    w.text_fontsize = fontsize
    w.text_font = 'Helv'
    w.border_width = 0
    w.text_color = (0, 0, 0)
    if maxlen:
        w.text_maxlen = maxlen
    return w


def main():
    doc = fitz.open(SRC)
    seen = {}

    def unique(name):
        n = seen.get(name, 0) + 1
        seen[name] = n
        return name if n == 1 else f'{name}_{n}'

    total = 0
    for pn, page in enumerate(doc):
        words = page.get_text('words')
        bands = sorted((page.search_for(k)[0].y0 - 2, n) for k, n in SECCIONES if page.search_for(k))
        lines, checks, dates = [], [], []
        for g in page.get_drawings():
            r = g['rect']
            if r.height <= 1.6 and 12 <= r.width <= 565 and (r.y0 > 80 or pn == 1):
                lines.append(r)
            elif 7 <= r.width <= 8 and 7 <= r.height <= 8:
                checks.append(r)
            elif 8.5 <= r.width <= 9.5 and 10 <= r.height <= 11:
                dates.append(r)
        # rayas escritas con guiones bajos ("________") → tambien son campos
        for w in words:
            if re.fullmatch(r'_{4,}', w[4]):
                lines.append(fitz.Rect(w[0], w[3] - 1, w[2], w[3]))
        lines.sort(key=lambda r: (round(r.y0), r.x0))
        checks.sort(key=lambda r: (round(r.y0), r.x0))
        dates.sort(key=lambda r: (round(r.y0), r.x0))

        # --- campos de texto
        for r in lines:
            lab = label_left(words, r.x0, r.y0 - 10, r.y0 + 1)
            sec = section_of(r.y0, bands) if pn == 0 else 'reverso'
            if pn == 1 and not re.search(r'Nombre del estudiante|^Fecha', lab):
                if r.width <= 60 and not lab.lower().startswith('firma'):
                    # raya corta al final de una clausula: campo de iniciales
                    n_cl = sum(1 for k in seen if k.startswith('reverso_iniciales_')) + 1
                    page.add_widget(text_widget(fitz.Rect(r.x0 + 0.5, r.y0 - 8.5, r.x1 - 0.5, r.y0 + 1), unique(f'reverso_iniciales_{n_cl:02d}'),
                                                f'Iniciales, cláusula {n_cl}', maxlen=6, fontsize=6.5))
                    total += 1
                continue
            if sec == 'firmas' and not re.search(r'C\.C\.|Documento|Fecha|Lugar', lab):
                continue  # rayas de firma: a mano
            if lab.lower().startswith('firma'):
                continue
            lab = RENOMBRA_TEXTO.get((sec, lab.rstrip(':')), lab)
            name = unique(f'{sec}_{slug(lab.rstrip(":")) or "campo"}')
            page.add_widget(text_widget(fitz.Rect(r.x0 + 1, r.y0 - 10.5, r.x1 - 1, r.y0 + 1.2), name, lab.rstrip(':')))
            total += 1

        # --- casillas
        for r in checks:
            lab = label_right(words, r)
            sec = section_of(r.y0, bands)
            ctx_words = [w for w in row_words(words, r.y0 - 1, r.y1 + 1) if w[2] <= r.x0 and w[4].endswith(':')]
            ctx = ''
            if ctx_words:
                anchor = max(ctx_words, key=lambda w: w[2])
                ctx = label_left(words, anchor[2], r.y0 - 1, r.y1 + 1).rstrip(':')
            ctx = RENOMBRA_CTX.get((sec, lab), ctx)
            lab = RENOMBRA_CASILLA.get((sec, lab), lab)
            name = unique(f'{sec}_{slug(ctx)}_{slug(lab)}'.replace('__', '_').strip('_'))
            w = fitz.Widget()
            w.field_type = fitz.PDF_WIDGET_TYPE_CHECKBOX
            w.field_name = name
            w.field_label = (ctx + ': ' if ctx else '') + lab
            w.rect = fitz.Rect(r.x0 - 0.5, r.y0 - 0.5, r.x1 + 0.5, r.y1 + 0.5)
            w.border_width = 0
            w.text_color = (0, 0, 0)
            page.add_widget(w)
            total += 1

        # --- fechas: 8 cuadritos por fecha, un caracter por cuadrito
        groups = []
        for r in dates:
            if groups and abs(groups[-1][-1].y0 - r.y0) < 2 and r.x0 - groups[-1][-1].x1 < 14:
                groups[-1].append(r)
            else:
                groups.append([r])
        for grp in groups:
            g0, g1 = grp[0], grp[-1]
            lab = label_left(words, g0.x0, g0.y0 - 1, g0.y1 + 1, max_gap=90)
            lab = re.sub(r'\s*dd/mm/aaaa', '', lab).strip()
            if not lab:
                above = [w for w in words if g0.y0 - 14 <= w[3] <= g0.y0 + 1 and g0.x0 - 4 <= w[0] <= g1.x1 and w[4] != 'dd/mm/aaaa']
                lab = ' '.join(w[4] for w in sorted(above, key=lambda w: w[0]))
            sec = section_of(g0.y0, bands)
            base = unique(f'{sec}_{slug(lab)}')
            parts = ['d1', 'd2', 'm1', 'm2', 'a1', 'a2', 'a3', 'a4']
            for i, r in enumerate(grp):
                page.add_widget(text_widget(fitz.Rect(r.x0 + 0.3, r.y0 + 0.3, r.x1 - 0.3, r.y1 - 0.3),
                                            f'{base}_{parts[i] if i < 8 else i}', f'{lab} (dd/mm/aaaa)', maxlen=1, fontsize=7.5))
                total += 1

        # --- Contrato No. (caja de la cabecera)
        if pn == 0:
            hit = page.search_for('Contrato No.')
            if hit:
                h = hit[0]
                caja = [g['rect'] for g in page.get_drawings() if g['rect'].contains(h) and g['rect'].width < 200]
                c = min(caja, key=lambda r: r.width * r.height) if caja else fitz.Rect(h.x0 - 20, h.y0 - 2, h.x1 + 20, h.y1 + 14)
                page.add_widget(text_widget(fitz.Rect(c.x0 + 3, h.y1 + 0.5, c.x1 - 3, c.y1 - 1.5), 'cabecera_contrato_no', 'Número de contrato', fontsize=9))
                total += 1

    doc.save(OUT, garbage=3, deflate=True)
    doc.close()
    shutil.copy2(OUT, OUT_CLIENTE)
    print(f'OK {OUT} ({total} campos)')


if __name__ == '__main__':
    main()
