# -*- coding: utf-8 -*-
"""Modelo financiero v2 del programa por suscripcion (3/12/2026).

Copia Modelo_Financiero_Academia_Escenarios_2027.xlsx (original de gerencia, NO se toca) y aplica las decisiones
de DECISIONES_GERENCIA_2026-12-03.md:
- sin preventa (columna H pasa a 'Pago anual de contado: paga 10, recibe 12'; ventas 2027 sin los 30 cupos);
- Heiiuer tope 120 h/mes + 4 h tutoria; descripciones con dias maximos y diplomas de 160 h;
- inicio de clases 12/01/2027: enero con 17 dias habiles (12 al 31, lun-sab), cierre 18/12 al 11/01;
- 'Examenes Homologacion MCER' -> 'Examen de nivel';
- EBITDA anualizado por formula (10 meses regulares + enero 17/26 + diciembre 55%) en vez de numeros pegados;
- hoja nueva 'Condiciones_y_Rutas' con planes, minimos, examen de nivel y escalera de certificados.
Las formulas quedan sin cache: Excel recalcula al abrir (fullCalcOnLoad).
Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/2_FINAL/GERENCIA_Y_FINANZAS/Modelo_Financiero_Academia_Escenarios_2027_v2.xlsx
"""
from copy import copy
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

BASE = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos\PROGRAMA SUBSCRIPCION'
SRC = BASE + r'\1_ORIGINALES\Modelo_Financiero_Academia_Escenarios_2027.xlsx'
OUT = BASE + r'\2_FINAL\GERENCIA_Y_FINANZAS\Modelo_Financiero_Academia_Escenarios_2027_v2.xlsx'

wb = openpyxl.load_workbook(SRC)
wb.calculation.fullCalcOnLoad = True

# ---------------- Tarifas_Unit_Econ ----------------
ws = wb['Tarifas_Unit_Econ']
ws['A2'] = 'Suscripción Anual (12 meses) vs. Alternativa Sin Permanencia (Ley 1480/2011) y Pago Anual de Contado | v2 03/12/2026: sin preventa'
ws['A6'] = 'Explorer'; ws['A12'] = 'Explorer'
wb['Proyeccion_P_y_L']['E5'] = 'Mezcla 50% Exp / 35% Dre / 15% Hei'
ws['B6'] = '4 h/día, hasta 3 días/sem (mín. 2 días) · hasta 3 diplomas de 160 h'
ws['B7'] = '4 h/día, hasta 5 días/sem (mín. 4 días) · hasta 5 diplomas · examen de nivel A2 incl.'
ws['B8'] = '6 h/día, hasta 6 días/sem (mín. 4 días) · tope 120 h + 4 h tutoría · hasta 9 diplomas · examen de nivel B2 y 3 libros incl.'
ws['C8'] = 120
ws['H5'] = 'Pago Anual de Contado (paga 10, recibe 12)'
for r in (6, 7, 8):
    ws[f'H{r}'] = f'=D{r}*10'
    ws[f'H{r}'].number_format = '"$"#,##0'
ws['A25'] = 'Exámenes de nivel, derecho de examen (A1 $150.000 · A2 $150.000 · B1 $200.000 · B2 $300.000; el modelo usa $150.000 como promedio conservador)'
# precio de lanzamiento (columna D = lo que paga quien firma hasta el 11/01/2027) y precio desde el 12/01/2027
ws['D5'] = 'Precio de lanzamiento (firmado hasta 11/01/2027)'
for col, w in zip('IJK', [26, 26, 26]):
    ws.column_dimensions[col].width = w
ws['I5'] = 'Precio desde 12/01/2027 (12 meses)'; ws['J5'] = 'Sin permanencia desde 12/01 (+45%)'; ws['K5'] = 'Pago anual de contado desde 12/01'
for col in 'IJK':
    ws[f'{col}5']._style = copy(ws['H5']._style)
for r, v in zip((6, 7, 8), (329000, 479000, 699000)):
    ws[f'I{r}'] = v; ws[f'J{r}'] = f'=I{r}*1.45'; ws[f'K{r}'] = f'=I{r}*10'
    for col in 'IJK':
        ws[f'{col}{r}'].number_format = '"$"#,##0'; ws[f'{col}{r}'].border = copy(ws[f'H{r}'].border)
ws['A29'] = 'Material de trabajo ($50.000 por estudiante nuevo: kit + hojas digitales; Explorer y Dreamer; incluido en Heiiuer)'; ws['B29'] = 50000; ws['C29'] = '85% de los suscriptores / 12'
for col, est in zip('DEF', ('C15', 'D15', 'E15')):
    ws[f'{col}29'] = f'={est}*0.85*B29/12'
ws['A30'] = 'Libros opcionales (supuesto: 25% compra 1 libro al año, precio promedio $198.000)'; ws['B30'] = 198000; ws['C30'] = '25% de los suscriptores / 12'
for col, est in zip('DEF', ('C15', 'D15', 'E15')):
    ws[f'{col}30'] = f'={est}*0.25*B30/12'
for col in 'DEF':
    ws[f'{col}28'] = f'=SUM({col}25:{col}27)+{col}29+{col}30'
for rr in (29, 30):
    for col in 'BDEF':
        ws[f'{col}{rr}'].number_format = '"$"#,##0'
        ws[f'{col}{rr}'].border = copy(ws['B27'].border)
    ws[f'A{rr}'].border = copy(ws['A27'].border); ws[f'C{rr}'].border = copy(ws['C27'].border)
ws['A28'] = 'TOTAL INGRESOS COMPLEMENTARIOS MENSUALES (incluye material y libros, filas 29-30)'
ws['A9'] = 'Decisión 3/12/2026: los precios de lanzamiento aplican a contratos firmados hasta el 11/01/2027 y se conservan los 12 meses; desde el 12/01 rigen los de las columnas I-K. Sesiones por bandas (Básica A1-A2, Avanzada B1-B2): los tres planes se venden desde el 12/01. Próxima revisión de precios: octubre de 2027.'
ws['A9'].font = Font(italic=True, color='777777')

# ---------------- Proyeccion_P_y_L ----------------
ws = wb['Proyeccion_P_y_L']
ws['A9'] = '   • Examen de nivel'
ws['E9'] = 'A1/A2 $150.000, B1 $200.000, B2 $300.000; incluido A2 en Dreamer y B2 en Heiiuer. Examen propio de Heiiu, sin costo externo'
ws['E23'] = 'Fórmula v2: 10 meses regulares + enero (ingreso 17/26, costo completo) + diciembre (ingreso 55%, costo completo)'
for col in 'BCD':
    ws[f'{col}23'] = f'={col}21*10 + ({col}13*17/26 + {col}14 + {col}19) + ({col}13*0.55 + {col}14 + {col}19)'
    ws[f'{col}23'].number_format = ws['B21'].number_format
ws['A25'] = 'IMPACTO FINANCIERO DEL ARRANQUE (SIN PREVENTA · APERTURA 12 DE ENERO DE 2027, 17 DÍAS HÁBILES)'
ws['A26'] = 'Recaudo de preventa'
ws['B26'] = 0
ws['C26'] = 'Preventa eliminada por gerencia (03/12/2026): no hay caja anticipada'
ws['A28'] = 'Costo Hora Cátedra Apertura Parcial Ene. 2027 (170 h / 17 días)'
ws['B28'] = '=170*Costos_Directos!B8'
ws['C28'] = 'Operación 12 al 31 de enero (65,4% del mes)'
ws['C29'] = 'Mitiga en parte los gastos fijos del cierre 18/12 al 11/01'

# ---------------- Operacion_y_Laboral ----------------
ws = wb['Operacion_y_Laboral']
ws['A20'] = 'Días hábiles apertura parcial Enero 2027 (12-31 ene., lun-sáb)'
ws['B20'] = 17

# ---------------- Proyeccion_Ventas_2027 ----------------
ws = wb['Proyeccion_Ventas_2027']
ws['A5'] = ('Nota metodológica v2: sin preventa. La rampa parte de la apertura del 12 de enero de 2027 y escala hacia la meta Base (180 est.), '
            'el umbral de blindaje anual (194+ est.) y la capacidad Óptima (210 est.) en el segundo semestre. Enero factura el mes 1 completo '
            'de cada contrato (los 12 meses son 12 periodos con servicio). Diciembre: receso desde el 18 (55% de operación, sin complementarios).')
cols = 'BCDEFGHIJKLM'
for i, c in enumerate(cols):
    dic = (c == 'M')
    f12 = f'={c}8*Tarifas_Unit_Econ!$B$17' + ('*0.55' if dic else '')
    ws[f'{c}12'] = f12
    ws[f'{c}15'] = (f'=({c}9*Tarifas_Unit_Econ!$B$17)*0.55' if dic
                    else f'={c}9*Tarifas_Unit_Econ!$B$17 + Proyeccion_P_y_L!$B$8*({c}9/130)')
    ws[f'{c}16'] = (f'=({c}10*Tarifas_Unit_Econ!$B$17)*0.55' if dic
                    else f'={c}10*Tarifas_Unit_Econ!$B$17 + Proyeccion_P_y_L!$D$8*({c}10/210)')
ws['A17'] = '*Nota: Diciembre 2027 refleja receso vacacional institucional a partir del 18 de diciembre (operación parcial al 55% y cero servicios complementarios). El cierre no se cobra al estudiante.'

# ---------------- Resumen_Dashboard ----------------
ws = wb['Resumen_Dashboard']
ws['A2'] = 'Soporte Ejecutivo, Tarifario (con Compliance +45%) y Proyección Mensual 2027 | v2 03/12/2026 (sin preventa, inicio 12/01/2027, Heiiuer 120 h) | Elaborado con apoyo de IA'
ws['A17'] = ("Nota de Compliance (Ley 1480/2011): alternativa sin permanencia (+45%) y pago anual de contado (paga 10, recibe 12) en 'Tarifas_Unit_Econ'. "
             "Condiciones, mínimos y escalera de certificados en 'Condiciones_y_Rutas'.")

# ---------------- Hoja nueva: Condiciones_y_Rutas ----------------
src = wb['Tarifas_Unit_Econ']
ns = wb.create_sheet('Condiciones_y_Rutas')
AZUL = copy(src['A1'].fill); FT = copy(src['A1'].font)
HFILL = copy(src['A5'].fill); HFONT = copy(src['A5'].font)
thin = Side(style='thin', color='BBBBBB'); BORDE = Border(left=thin, right=thin, top=thin, bottom=thin)
for col, w in zip('ABCDEFG', [40, 26, 26, 26, 26, 26, 26]):
    ns.column_dimensions[col].width = w


def titulo(r, txt):
    ns.merge_cells(f'A{r}:G{r}'); c = ns[f'A{r}']; c.value = txt; c.fill = copy(AZUL); c.font = copy(FT)
    c.alignment = Alignment(horizontal='left', vertical='center')


def seccion(r, txt):
    c = ns[f'A{r}']; c.value = txt; c.font = Font(bold=True, size=11)


def tabla(r0, filas):
    for i, fila in enumerate(filas):
        for j, v in enumerate(fila):
            c = ns.cell(row=r0 + i, column=j + 1, value=v); c.border = BORDE
            c.alignment = Alignment(wrap_text=True, vertical='top')
            if i == 0:
                c.fill = copy(HFILL); c.font = copy(HFONT)
            elif j == 0:
                c.font = Font(bold=True)
    return r0 + len(filas)


titulo(1, 'CONDICIONES DE LOS PLANES Y RUTAS DE CERTIFICACIÓN — DECISIONES DE GERENCIA 03/12/2026 (v2)')
ns['A2'] = 'Documento interno. Fuente: DECISIONES_GERENCIA_2026-12-03.md y REPORTE_EJECUTIVO_SUSCRIPCION_v2. Los escenarios son la metodología; el contenido es el de los 4 programas registrados (Res. 2253 de 2025).'
ns['A2'].font = Font(italic=True, color='777777')

seccion(4, '1. PLANES: PRECIO, INTENSIDAD, MÍNIMO Y RECONOCIMIENTOS')
r = tabla(5, [
    ['Concepto', 'Explorer', 'Dreamer', 'Heiiuer'],
    ['Precio de lanzamiento, contrato 12 meses (firmado hasta el 11/01/2027)', '=Tarifas_Unit_Econ!D6', '=Tarifas_Unit_Econ!D7', '=Tarifas_Unit_Econ!D8'],
    ['Sin permanencia (+45%)', '=Tarifas_Unit_Econ!G6', '=Tarifas_Unit_Econ!G7', '=Tarifas_Unit_Econ!G8'],
    ['Pago anual de contado (paga 10, recibe 12)', '=Tarifas_Unit_Econ!H6', '=Tarifas_Unit_Econ!H7', '=Tarifas_Unit_Econ!H8'],
    ['Precio desde el 12/01/2027 (contrato 12 meses)', '=Tarifas_Unit_Econ!I6', '=Tarifas_Unit_Econ!I7', '=Tarifas_Unit_Econ!I8'],
    ['Sin permanencia desde el 12/01 (+45%)', '=Tarifas_Unit_Econ!J6', '=Tarifas_Unit_Econ!J7', '=Tarifas_Unit_Econ!J8'],
    ['Pago anual de contado desde el 12/01', '=Tarifas_Unit_Econ!K6', '=Tarifas_Unit_Econ!K7', '=Tarifas_Unit_Econ!K8'],
    ['Horas por día (máx.)', 4, 4, 6],
    ['Días por semana (máx.)', 3, 5, 6],
    ['Tope de horas al mes', 48, 80, '120 + 4 h tutoría personal'],
    ['Mínimo de asistencia (días por semana)', '2 de 3', '4 de 5', '4 de 6'],
    ['Horas al mes con la asistencia mínima', 32, 64, 80],
    ['Si no cumple el mínimo', 'Aviso', 'El mes no suma horas para el examen de nivel', 'El mes no suma horas para el examen de nivel'],
    ['Contenido', 'Niveles A1 a B2', 'Niveles A1 a B2', 'Niveles A1 a B2'],
    ['Certificados Heiiu por nivel (incluidos)', 'Hasta 4, los que apruebe', 'Hasta 4, los que apruebe', 'Hasta 4, los que apruebe'],
    ['Diplomas de asistencia de 160 h en 12 meses (incluidos)', 3, 5, 9],
    ['Examen de nivel incluido', 'Ninguno (paga A1/A2 $150.000, B1 $200.000, B2 $300.000)', 'El examen de A2', 'El examen de B2'],
    ['Condición del examen incluido', '—', '200 h asistidas + A2 aprobado en máx. 6 meses', '575 h asistidas + B2 aprobado en máx. 12 meses'],
    ['Garantía de aprendizaje', 'No aplica', 'No aplica', 'No aplica'],
])
for rr in range(6, 12):
    for col in 'BCD':
        ns[f'{col}{rr}'].number_format = '"$"#,##0'

seccion(r + 1, '2. ESCALERA DE CERTIFICADOS HEIIU POR NIVEL: MES EN QUE SE PUEDE OBTENER')
r = tabla(r + 2, [
    ['Certificado (horas acumuladas del programa)', 'Explorer 48 h/mes', 'Dreamer 80 h/mes', 'Heiiuer 120 h/mes', 'Explorer con mínimo (32 h)', 'Dreamer con mínimo (64 h)', 'Heiiuer con mínimo (80 h)'],
    ['A1 (90 h)', 2, 2, 1, 3, 2, 2],
    ['A2 (200 h)', 5, 3, 2, 7, 4, 3],
    ['B1 (375 h)', 8, 5, 4, 12, 6, 5],
    ['B2 (575 h)', 12, 8, 5, 'No alcanza en 12 meses', 9, 8],
])
ns[f'A{r}'] = 'Regla: asistir al menos las horas del nivel (90/110/175/200), cubrir sus módulos, portafolio al 70% y aprobar el examen Heiiu. Sin tiempo máximo por nivel. Es la ruta, no una promesa.'
ns[f'A{r}'].font = Font(italic=True, color='777777')

seccion(r + 2, '3. TRES RECONOCIMIENTOS DISTINTOS')
r = tabla(r + 3, [
    ['', 'Certificado Heiiu por nivel', 'Diploma de 160 horas', 'Examen de nivel'],
    ['Qué es', 'Certificado de conocimientos académicos del programa registrado (Res. 2253 de 2025)', 'Reconocimiento interno de asistencia por cada 160 h de práctica en escenarios', 'Examen estandarizado de un evaluador distinto al docente del grupo; acredita el nivel MCER'],
    ['Costo', 'El certificado no se cobra; se cobra el derecho de examen cuando no está incluido', 'Incluido', 'A2 incluido en Dreamer, B2 en Heiiuer; para los demás A1 $150.000, A2 $150.000, B1 $200.000, B2 $300.000'],
    ['No se puede decir', '"Cada 160 horas"; nivel MCER certificado por Heiiu', '"Certificado"; nivel A2/B2', '"Homologación", "suficiencia", "A2 en 6 meses"'],
])

seccion(r + 1, '4. CALENDARIO Y REGLAS DEL CONTRATO')
r = tabla(r + 2, [
    ['Regla', 'Decisión'],
    ['Inicio de clases', 'Martes 12 de enero de 2027. Enero opera 17 días hábiles (12 al 31, lunes a sábado).'],
    ['Cierre vacacional', '18 de diciembre al inicio de clases de enero. No se cobra: los 12 meses son 12 periodos con servicio.'],
    ['Permanencia', 'Retiro anticipado: se cobra solo el descuento recibido (fórmula la valida el abogado), nunca las cuotas que faltan.'],
    ['Pagaré', 'Solo por lo exigible, con carta de instrucciones y copia. Nunca en blanco por 12 meses.'],
    ['Retracto', '5 días hábiles (compra a distancia o financiada); devolución en 15 días.'],
    ['Pago anual', 'Paga 10 meses, recibe 12. Retiro: meses usados a tarifa sin permanencia y se devuelve el resto.'],
    ['Horas no usadas', 'No se acumulan, salvo las que la academia no pudo ofrecer, que se reponen.'],
    ['Prórroga', 'Al vencer los 12 meses, mes a mes sin costo adicional; cancelación por el mismo canal de la compra.'],
    ['Preventa', 'Eliminada.'],
    ['Cobro', 'Por adelantado al inicio de cada periodo; sin pago no hay reserva. No-show cuenta como sesión usada e inasistencia.'],
    ['Mínimo para abrir', '30 pagadas al 11/01/2027; si no, se abre el 18/01 con lo que haya. El 18/12 no es fecha de cierre.'],
    ['Becas', 'El Fondo de Becas no aplica a la suscripción en 2027.'],
])

# ---------------- Hoja nueva: Arranque_Escalonado (3/12 tarde) ----------------
# Caja minima real: fijos de arranque (los llena gerencia) + docentes por tramos de estudiantes + rampa editable.
ae = wb.create_sheet('Arranque_Escalonado')
for col, w in zip('ABCDEFGHIJKLMN', [46, 16, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 16]):
    ae.column_dimensions[col].width = w
INPUT = PatternFill('solid', fgColor='FFF2CC')


def ae_tit(r, txt):
    ae.merge_cells(f'A{r}:N{r}'); c = ae[f'A{r}']; c.value = txt; c.fill = copy(AZUL); c.font = copy(FT)


def ae_sec(r, txt):
    c = ae[f'A{r}']; c.value = txt; c.font = Font(bold=True, size=11)


def ae_row(r, label, vals, fmt=None, bold=False, inp=False, note=None):
    c = ae.cell(row=r, column=1, value=label); c.font = Font(bold=bold); c.border = BORDE
    for j, v in enumerate(vals):
        cc = ae.cell(row=r, column=2 + j, value=v); cc.border = BORDE
        if fmt: cc.number_format = fmt
        if bold: cc.font = Font(bold=True)
        if inp: cc.fill = INPUT
    if note:
        ae.cell(row=r, column=2 + len(vals), value=note).font = Font(italic=True, color='777777')


ae_tit(1, 'ARRANQUE ESCALONADO 2027 — CAJA MÍNIMA REAL CON FIJOS DE ARRANQUE Y DOCENTES POR TRAMOS (v2, 03/12/2026)')
ae['A2'] = ('Celdas amarillas = las llena o cambia gerencia. Los fijos de arranque NO son los $40 M del modelo: son los que la academia '
            'carga de verdad en enero. La rampa de estudiantes es un SUPUESTO DE PLANEACIÓN: cambiarla por la meta real.')
ae['A2'].font = Font(italic=True, color='777777')

ae_sec(4, '1. PARÁMETROS')
ae_row(5, 'Ingreso promedio por suscriptor al mes en el arranque (60% Explorer + 40% Dreamer)', [355000], '"$"#,##0', inp=True, note='Enero vende solo Explorer y Dreamer. Con los tres planes el modelo da $405.657 (Tarifas_Unit_Econ!B17)')
ae_row(6, 'Consumo promedio real por suscriptor (h/mes)', ['=Operacion_y_Laboral!B18'], note='52 h en el modelo')
ae_row(7, 'Estudiantes por salón', [16], inp=True, note='Capacidad física de los salones (gerencia 3/12); el modelo original usaba 12')
ae_row(8, 'Horas-aula que da un docente de planta al mes (6 h × 26 días)', ['=6*Operacion_y_Laboral!B13'])
ae_row(9, 'Estudiantes que atiende un docente de planta', ['=ROUNDDOWN(B8*B7/B6,0)'], note='≈ 36 con 12 por salón y 52 h/mes')
ae_row(10, 'Costo empresa docente de planta al mes', ['=Costos_Directos!B7'], '"$"#,##0', note='$2.800.000 × 1,7')
ae_row(11, 'Tarifa hora cátedra de arranque', [18000], '"$"#,##0', inp=True, note='Desde el 12/01/2027 (antes $17.000); $20.000 el mes en que el docente cumple puntualidad, reportes y promedio de 8 por sesión')
ae_row(12, 'Mes en que sube la hora cátedra para todos (1 = enero)', [13], inp=True, note='13 = no sube en 2027; el bono a $20.000 es por docente y por mes cumplido')
ae_row(13, 'Tarifa hora cátedra después de la subida', [20000], '"$"#,##0', inp=True)
ae_row(14, 'Aporte neto mensual de los programas de la noche (recaudo de cuotas menos docentes nocturnos)', [0], '"$"#,##0', inp=True, note='Lo llena gerencia con el recaudo real; reduce los fijos que debe cubrir la suscripción')

ae_sec(15, '2. GASTOS FIJOS DE ARRANQUE AL MES (según proyección de pagos a nov-2026 de gerencia; sin docentes, sin deudas atrasadas, sin créditos personales)')
fijos = [('Arriendo sede (valor vigente; la mora de 2025-2026 va aparte)', 7000000),
         ('Nómina administrativa: auxiliar con prestaciones (~$3,0 M) + seguridad social de gerencia (~$1,4 M, estimada de la proyección); el sueldo de gerencia no se paga', 4400000),
         ('Básico de la asesora comercial (POR DEFINIR por gerencia; 0 hasta entonces)', 0),
         ('Pauta digital (Meta + gestión de redes), promedio definido por gerencia', 3000000),
         ('Contador (estimado: 1/4 del valor "nov y dic 2025 y 2026"), plataforma de estudiantes, bancos, equipo', 2782000),
         ('Auditor interno, ICONTEC, Fenalco (anualidades prorrateadas) + celulares e internet', 1165000)]
for i, (lab, v) in enumerate(fijos):
    ae_row(16 + i, lab, [v], '"$"#,##0', inp=True)
ae_row(22, 'Incremento esperado en enero (%)', [0.10], '0%', inp=True, note='Gerencia 3/12: en enero sube mínimo 10%')
ae_row(23, 'FIJOS NETOS QUE DEBE CUBRIR LA SUSCRIPCIÓN (con incremento, menos aporte de la noche)', ['=SUM(B16:B21)*(1+B22)-B14'], '"$"#,##0', bold=True, note='Comparar con los $40.000.000 del modelo')
ae_row(24, 'Margen por estudiante después del docente (solo planta)', ['=B5-B10/B9'], '"$"#,##0')
ae_row(25, 'Estudiantes para empatar con estos fijos (docentes de planta)', ['=IF(B24>0,ROUNDUP(B23/B24,0),"—")'], bold=True)
ae_row(26, 'Estudiantes para empatar con la parrilla de enero por hora cátedra (2 docentes, 16 h/día, 22 días), descontando comisiones del 5%', ['=ROUNDUP((B23+16*22*B11)/(B5*0.95),0)'], bold=True, note='Parrilla completa abierta; si se cierran sesiones vacías el número baja')

meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
ae_row(27, 'Mes 2027', meses + ['TOTAL'], bold=True)
ae['A27'].value = '3. RAMPA MES A MES (supuesto de planeación; cambiar por la meta real) — Mes 2027'
for j in range(13):
    ae.cell(row=27, column=2 + j).fill = copy(HFILL); ae.cell(row=27, column=2 + j).font = copy(HFONT)
rampa = [30, 50, 70, 90, 110, 130, 150, 170, 180, 180, 180, 180]
ae_row(28, 'Estudiantes activos (SUPUESTO — cambiar)', rampa + ['=AVERAGE(B28:M28)'], inp=True)
C = 'BCDEFGHIJKLM'
ae_row(29, 'Factor de operación del mes', [17/26] + [1]*10 + [0.55] + [''], '0.00', note='Enero 17 de 26 días; diciembre 55% por cierre desde el 18')
ae_row(30, 'Ingresos del mes', [f'={c}28*$B$5' for c in C[:-1]] + ['=M28*$B$5*M29'] + ['=SUM(B30:M30)'], '"$"#,##0', note='Enero factura el mes 1 completo (arranca 12/01); diciembre al 55% porque el cierre no se cobra')
ae_row(31, 'Docentes de planta necesarios', [f'=ROUNDUP({c}28/$B$9,0)' for c in C] + [''])
ae_row(32, 'Costo docentes de planta', [f'={c}31*$B$10' for c in C] + ['=SUM(B32:M32)'], '"$"#,##0')
ae_row(33, 'Horas-aula necesarias si todo fuera hora cátedra', [f'=ROUNDUP({c}28*$B$6/$B$7,0)*{c}29' for c in C] + [''], '#,##0')
ae_row(34, 'Tarifa hora cátedra vigente', [f'=IF({j+1}>=$B$12,$B$13,$B$11)' for j, c in enumerate(C)] + [''], '"$"#,##0')
ae_row(35, 'Costo docentes si todo fuera hora cátedra', [f'={c}33*{c}34' for c in C] + ['=SUM(B35:M35)'], '"$"#,##0')
ae_row(36, 'Fijos de arranque', ['=$B$23'] * 12 + ['=SUM(B36:M36)'], '"$"#,##0')
ae_row(37, 'Comisiones de venta (5% del ingreso del mes: 10% de las cuotas los primeros 6 meses)', [f'={c}30*0.05' for c in C] + ['=SUM(B37:M37)'], '"$"#,##0')
ae_row(38, 'EBITDA del mes — con docentes de planta', [f'={c}30-{c}32-{c}36-{c}37' for c in C] + ['=SUM(B38:M38)'], '"$"#,##0', bold=True)
ae_row(39, 'Caja acumulada — con docentes de planta', ['=B38'] + [f'={C[j-1]}39+{c}38' for j, c in enumerate(C) if j > 0] + [''], '"$"#,##0')
ae_row(40, 'EBITDA del mes — con hora cátedra', [f'={c}30-{c}35-{c}36-{c}37' for c in C] + ['=SUM(B40:M40)'], '"$"#,##0', bold=True)
ae_row(41, 'Caja acumulada — con hora cátedra', ['=B40'] + [f'={C[j-1]}41+{c}40' for j, c in enumerate(C) if j > 0] + [''], '"$"#,##0')
ae_row(43, 'CAJA MÍNIMA NECESARIA — con docentes de planta', ['=-MIN(0,MIN(B39:M39))'], '"$"#,##0', bold=True, note='El punto más bajo de la caja acumulada')
ae_row(44, 'CAJA MÍNIMA NECESARIA — con hora cátedra', ['=-MIN(0,MIN(B41:M41))'], '"$"#,##0', bold=True)
ae_row(45, 'Mes en que la caja acumulada deja de bajar (planta)', ['=IFERROR(INDEX($B$27:$M$27,MATCH(MIN(B39:M39),B39:M39,0)),"—")'])
ae['A47'] = ('Lectura: la caja mínima es la plata que hay que tener guardada antes del 12 de enero. NO incluye: pasarela de pagos, impago, devoluciones por retracto ni la mora de arriendo (ver PREGUNTAS_OBJECIONES_RIESGOS, bloque 0). Con pocos estudiantes conviene hora cátedra; '
             'al pasar de unos 36 por docente, la planta sale más barata. Los $40 M del modelo original incluían Student Partners y nómina completa.')
ae['A47'].font = Font(italic=True, color='777777')

# ---------------- Hoja nueva: Fijos_Mensuales_2027 (4/12) ----------------
# Proyeccion mes a mes de los fijos, rubro por rubro, enlazada a los parametros de Arranque_Escalonado.
fm = wb.create_sheet('Fijos_Mensuales_2027')
for col, w in zip('ABCDEFGHIJKLMNO', [52, 14, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 15, 40]):
    fm.column_dimensions[col].width = w
fm.merge_cells('A1:O1'); c = fm['A1']; c.value = 'PROYECCIÓN MENSUAL DE GASTOS FIJOS 2027 — RUBRO POR RUBRO (v2, 04/12/2026)'; c.fill = copy(AZUL); c.font = copy(FT)
fm['A2'] = ('Los valores de enero salen de las celdas amarillas de Arranque_Escalonado (sección 2) con el incremento de enero. Cada mes es editable: si un rubro cambia en un mes, '
            'se escribe encima. Sin docentes por hora cátedra (están en Arranque_Escalonado) y sin créditos personales.')
fm['A2'].font = Font(italic=True, color='777777')
hdr = ['Rubro fijo'] + meses + ['TOTAL 2027', 'Nota']
for j, v in enumerate(hdr):
    cc = fm.cell(row=4, column=1 + j, value=v); cc.fill = copy(HFILL); cc.font = copy(HFONT); cc.border = BORDE
rubros = [
    ('Arriendo sede (corriente)', 'Arranque_Escalonado!$B$16', 'Valor vigente; la mora va aparte'),
    ('Nómina administrativa: auxiliar con prestaciones + seguridad social de gerencia', 'Arranque_Escalonado!$B$17', 'El sueldo de gerencia no se paga'),
    ('Básico de la asesora comercial', 'Arranque_Escalonado!$B$18', 'POR DEFINIR (hoy 0)'),
    ('Pauta digital (Meta + gestión de redes)', 'Arranque_Escalonado!$B$19', 'Promedio definido por gerencia'),
    ('Contador, plataforma de estudiantes, bancos, equipo', 'Arranque_Escalonado!$B$20', 'Contador estimado'),
    ('Anualidades prorrateadas (auditor, ICONTEC, Fenalco) + celulares e internet', 'Arranque_Escalonado!$B$21', ''),
]
r = 5
for lab, ref, nota in rubros:
    fm.cell(row=r, column=1, value=lab).border = BORDE
    for j, cl in enumerate(C):
        cc = fm.cell(row=r, column=2 + j, value=f'={ref}*(1+Arranque_Escalonado!$B$22)'); cc.number_format = '"$"#,##0'; cc.border = BORDE
    cc = fm.cell(row=r, column=14, value=f'=SUM(B{r}:M{r})'); cc.number_format = '"$"#,##0'; cc.border = BORDE; cc.font = Font(bold=True)
    fm.cell(row=r, column=15, value=nota).font = Font(italic=True, color='777777')
    r += 1
# docente lider de planta (decision pendiente): interruptor
fm.cell(row=r, column=1, value='Docente líder de planta (salario base × factor prestacional) — solo si gerencia lo decide').border = BORDE
fm.cell(row=r, column=15, value='Interruptor en O{0}: 1 = sí, 0 = no. Base en O{1}'.format(r + 1, r + 2)).font = Font(italic=True, color='777777')
sw_row, base_row = r + 1, r + 2
for j, cl in enumerate(C):
    cc = fm.cell(row=r, column=2 + j, value=f'=$O${sw_row}*$O${base_row}*Costos_Directos!$B$6'); cc.number_format = '"$"#,##0'; cc.border = BORDE
cc = fm.cell(row=r, column=14, value=f'=SUM(B{r}:M{r})'); cc.number_format = '"$"#,##0'; cc.border = BORDE; cc.font = Font(bold=True)
fm.cell(row=sw_row, column=1, value='   ¿Docente líder de planta? (1 = sí, 0 = no)'); cc = fm.cell(row=sw_row, column=15, value=0); cc.fill = INPUT; cc.border = BORDE
fm.cell(row=base_row, column=1, value='   Salario base mensual del docente líder'); cc = fm.cell(row=base_row, column=15, value=2800000); cc.fill = INPUT; cc.number_format = '"$"#,##0'; cc.border = BORDE
tot_row = base_row + 2
fm.cell(row=tot_row, column=1, value='TOTAL FIJOS DEL MES (sin docentes por hora cátedra)').font = Font(bold=True)
fm.cell(row=tot_row, column=1).border = BORDE
for j, cl in enumerate(C):
    cc = fm.cell(row=tot_row, column=2 + j, value=f'=SUM({cl}5:{cl}{r})'); cc.number_format = '"$"#,##0'; cc.font = Font(bold=True); cc.border = BORDE; cc.fill = copy(HFILL)
cc = fm.cell(row=tot_row, column=14, value=f'=SUM(B{tot_row}:M{tot_row})'); cc.number_format = '"$"#,##0'; cc.font = Font(bold=True); cc.border = BORDE
# lo que paga la noche
nr = tot_row + 2
fm.cell(row=nr, column=1, value='PAGOS QUE CUBRE EL PROGRAMA DE LA NOCHE (no entran a los fijos de la suscripción)').font = Font(bold=True, size=11)
fm.cell(row=nr + 1, column=1, value='Abono mensual a la mora de arriendo 2025-2026 (compromiso a abril)').border = BORDE
for j, cl in enumerate(C):
    cc = fm.cell(row=nr + 1, column=2 + j, value=15000000 if j < 4 else 0); cc.number_format = '"$"#,##0'; cc.fill = INPUT; cc.border = BORDE
cc = fm.cell(row=nr + 1, column=14, value=f'=SUM(B{nr+1}:M{nr+1})'); cc.number_format = '"$"#,##0'; cc.border = BORDE; cc.font = Font(bold=True)
fm.cell(row=nr + 1, column=15, value='Gerencia 3/12: ~$15 M/mes hasta abril; lo paga el recaudo de la noche').font = Font(italic=True, color='777777')
fm.cell(row=nr + 2, column=1, value='Recaudo neto de la noche (cuotas menos docentes nocturnos) — DATO PENDIENTE').border = BORDE
for j, cl in enumerate(C):
    cc = fm.cell(row=nr + 2, column=2 + j, value=0); cc.number_format = '"$"#,##0'; cc.fill = INPUT; cc.border = BORDE
fm.cell(row=nr + 3, column=1, value='Diferencia (si es negativa, la mora cae sobre la caja de la suscripción)').font = Font(bold=True)
for j, cl in enumerate(C):
    cc = fm.cell(row=nr + 3, column=2 + j, value=f'={cl}{nr+2}-{cl}{nr+1}'); cc.number_format = '"$"#,##0'; cc.border = BORDE; cc.font = Font(bold=True)
# deudas acumuladas
dr = nr + 5
fm.cell(row=dr, column=1, value='DEUDAS ACUMULADAS A NOV-2026 (columna "por pagar" de la proyección de pagos de gerencia; sin créditos personales)').font = Font(bold=True, size=11)
deudas = [('Arriendo 2025 y 2026', 94700000), ('Contador (nov-dic 2025 y 2026)', 9370064), ('Auditor interno 2026', 4485150), ('ICONTEC 2026', 4802046),
          ('Plataforma de estudiantes 2026', 2474000), ('Seguridad social sep y oct 2026', 4019800), ('Pauta y gestión de redes', 2634105),
          ('Retenciones (retefuente, reteica)', 1097000), ('Otros (libros, copias, Fenalco, IPS, equipo, volantes, bancos, celulares)', 1737049)]
for k, (lab, v) in enumerate(deudas):
    fm.cell(row=dr + 1 + k, column=1, value=lab).border = BORDE
    cc = fm.cell(row=dr + 1 + k, column=2, value=v); cc.number_format = '"$"#,##0'; cc.fill = INPUT; cc.border = BORDE
fm.cell(row=dr + 1 + len(deudas), column=1, value='TOTAL DEUDAS ACUMULADAS').font = Font(bold=True)
cc = fm.cell(row=dr + 1 + len(deudas), column=2, value=f'=SUM(B{dr+1}:B{dr+len(deudas)})'); cc.number_format = '"$"#,##0'; cc.font = Font(bold=True); cc.border = BORDE
fm.cell(row=dr + 2 + len(deudas), column=1, value='Ningún escenario de la suscripción paga esto en 2027: es plan aparte (noche + negociación con el arrendador y el contador).').font = Font(italic=True, color='777777')
# Arranque_Escalonado toma los fijos mes a mes de esta hoja
for j, cl in enumerate(C):
    ae[f'{cl}36'] = f'=Fijos_Mensuales_2027!{cl}{tot_row}'
ae['A36'] = 'Fijos de arranque (mes a mes, hoja Fijos_Mensuales_2027)'

wb.save(OUT); print('OK', OUT)
