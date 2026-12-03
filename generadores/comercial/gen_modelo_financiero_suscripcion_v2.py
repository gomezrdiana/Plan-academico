# -*- coding: utf-8 -*-
"""Modelo financiero v2 del programa por suscripcion (3/12/2026).

Copia Modelo_Financiero_Academia_Escenarios_2027.xlsx (original de gerencia, NO se toca) y aplica las decisiones
de DECISIONES_GERENCIA_2026-12-03.md:
- sin preventa (columna H pasa a 'Pago anual de contado: paga 10, recibe 12'; ventas 2027 sin los 30 cupos);
- Heiiuer tope 120 h/mes + 4 h tutoria; descripciones con dias maximos y diplomas de 160 h;
- inicio de clases 12/01/2027: enero con 17 dias habiles (12 al 31, lun-sab), cierre 18/12 al 11/01;
- 'Examenes Homologacion MCER' -> 'Examen externo de nivel';
- EBITDA anualizado por formula (10 meses regulares + enero 17/26 + diciembre 55%) en vez de numeros pegados;
- hoja nueva 'Condiciones_y_Rutas' con planes, minimos, examen externo y escalera de certificados.
Las formulas quedan sin cache: Excel recalcula al abrir (fullCalcOnLoad).
Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/Modelo_Financiero_Academia_Escenarios_2027_v2.xlsx
"""
from copy import copy
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

BASE = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos\PROGRAMA SUBSCRIPCION'
SRC = BASE + r'\Modelo_Financiero_Academia_Escenarios_2027.xlsx'
OUT = BASE + r'\Modelo_Financiero_Academia_Escenarios_2027_v2.xlsx'

wb = openpyxl.load_workbook(SRC)
wb.calculation.fullCalcOnLoad = True

# ---------------- Tarifas_Unit_Econ ----------------
ws = wb['Tarifas_Unit_Econ']
ws['A2'] = 'Suscripción Anual (12 meses) vs. Alternativa Sin Permanencia (Ley 1480/2011) y Pago Anual de Contado | v2 03/12/2026: sin preventa'
ws['B6'] = '4 h/día, hasta 3 días/sem (mín. 2 días) · hasta 3 diplomas de 160 h'
ws['B7'] = '4 h/día, hasta 5 días/sem (mín. 4 días) · hasta 5 diplomas · examen externo A2 incl.'
ws['B8'] = '6 h/día, hasta 6 días/sem (mín. 4 días) · tope 120 h + 4 h tutoría · hasta 9 diplomas · examen externo B2 incl.'
ws['C8'] = 120
ws['H5'] = 'Pago Anual de Contado (paga 10, recibe 12)'
for r in (6, 7, 8):
    ws[f'H{r}'] = f'=D{r}*10'
    ws[f'H{r}'].number_format = '"$"#,##0'
ws['A25'] = 'Examen externo de nivel (a quien no lo tiene incluido o lo repite)'

# ---------------- Proyeccion_P_y_L ----------------
ws = wb['Proyeccion_P_y_L']
ws['A9'] = '   • Examen externo de nivel'
ws['E9'] = '$150.000 COP/examen (incluido 1 vez en Dreamer A2 y Heiiuer B2)'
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
    ['Concepto', 'Beginner', 'Dreamer', 'Heiiuer'],
    ['Precio mensual (contrato 12 meses)', '=Tarifas_Unit_Econ!D6', '=Tarifas_Unit_Econ!D7', '=Tarifas_Unit_Econ!D8'],
    ['Sin permanencia (+45%)', '=Tarifas_Unit_Econ!G6', '=Tarifas_Unit_Econ!G7', '=Tarifas_Unit_Econ!G8'],
    ['Pago anual de contado (paga 10, recibe 12)', '=Tarifas_Unit_Econ!H6', '=Tarifas_Unit_Econ!H7', '=Tarifas_Unit_Econ!H8'],
    ['Horas por día (máx.)', 4, 4, 6],
    ['Días por semana (máx.)', 3, 5, 6],
    ['Tope de horas al mes', 48, 80, '120 + 4 h tutoría personal'],
    ['Mínimo de asistencia (días por semana)', '2 de 3', '4 de 5', '4 de 6'],
    ['Horas al mes con la asistencia mínima', 32, 64, 80],
    ['Si no cumple el mínimo', 'Aviso', 'El mes no suma horas para el examen externo', 'El mes no suma horas para el examen externo'],
    ['Contenido', 'Niveles A1 a B2', 'Niveles A1 a B2', 'Niveles A1 a B2'],
    ['Certificados Heiiu por nivel (incluidos)', 'Hasta 4, los que apruebe', 'Hasta 4, los que apruebe', 'Hasta 4, los que apruebe'],
    ['Diplomas de asistencia de 160 h en 12 meses (incluidos)', 3, 5, 9],
    ['Examen externo de nivel incluido', 'Ninguno ($150.000 aparte)', 'Una presentación del examen A2', 'Una presentación del examen B2'],
    ['Condición del examen incluido', '—', '200 h asistidas + A2 aprobado en máx. 6 meses', '575 h asistidas + B2 aprobado en máx. 12 meses'],
    ['Garantía de aprendizaje', 'No aplica', 'No aplica', 'No aplica'],
])
for rr in range(6, 9):
    for col in 'BCD':
        ns[f'{col}{rr}'].number_format = '"$"#,##0'

seccion(r + 1, '2. ESCALERA DE CERTIFICADOS HEIIU POR NIVEL: MES EN QUE SE PUEDE OBTENER')
r = tabla(r + 2, [
    ['Certificado (horas acumuladas del programa)', 'Beginner 48 h/mes', 'Dreamer 80 h/mes', 'Heiiuer 120 h/mes', 'Beginner con mínimo (32 h)', 'Dreamer con mínimo (64 h)', 'Heiiuer con mínimo (80 h)'],
    ['A1 (90 h)', 2, 2, 1, 3, 2, 2],
    ['A2 (200 h)', 5, 3, 2, 7, 4, 3],
    ['B1 (375 h)', 8, 5, 4, 12, 6, 5],
    ['B2 (575 h)', 12, 8, 5, 'No alcanza en 12 meses', 9, 8],
])
ns[f'A{r}'] = 'Regla: cursar las horas del nivel con asistencia mínima del 80% y aprobar el examen Heiiu del nivel. Es la ruta, no una promesa de nivel.'
ns[f'A{r}'].font = Font(italic=True, color='777777')

seccion(r + 2, '3. TRES RECONOCIMIENTOS DISTINTOS')
r = tabla(r + 3, [
    ['', 'Certificado Heiiu por nivel', 'Diploma de 160 horas', 'Examen externo de nivel'],
    ['Qué es', 'Certificado de conocimientos académicos del programa registrado (Res. 2253 de 2025)', 'Reconocimiento interno de asistencia por cada 160 h de práctica en escenarios', 'Examen estandarizado de un evaluador externo; acredita el nivel MCER'],
    ['Costo', 'Incluido, sin derecho de certificación', 'Incluido', 'Una presentación incluida en Dreamer (A2) y Heiiuer (B2); $150.000 en los demás casos'],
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
])

wb.save(OUT); print('OK', OUT)
