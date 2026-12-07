# -*- coding: utf-8 -*-
"""Hojas de nivel (A1, A2, B1, B2) para el docente lider del programa por suscripcion (5/12/2026).

Que debe contener cada nivel como minimo, para construir el catalogo de escenarios y el mapa escenario -> modulos.
Fuentes (nada inventado): Libros/Libro A1.pdf, Libro A2.pdf, Libro B1.pdf (modulos, titulos, paginas y objetivos tal cual);
MASTER_BLUEPRINT_HEIIU.md seccion 2 (horas, B2 sin libro, 12 modulos en B2); gen_syllabus_cohortes.py (lo que entrega cada nivel);
VERSION_2/B2_2H (los 71 contextos ya escritos del B2). Los BLOQUES TEMATICOS y los 12 modulos de B2 son una propuesta de
agrupacion para el docente lider: se marcan como tales.
Documento interno, por rol, en usted. Sin nombres de metodologias.
Salida: recursos/comercial/productos/PROGRAMA SUBSCRIPCION/2_FINAL/ACADEMICO/HOJAS_DE_NIVEL/HOJA_NIVEL_{A1,A2,B1,B2}.docx (PDF con Word).
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAR = RGBColor(0xE5, 0x4C, 0x09); GRIS = RGBColor(0x66, 0x66, 0x66); CREMA = 'FFF8E7'
OUT = r'C:\Users\pedro\Downloads\diana gt\heiiu\estrategia global Heiiu\recursos\comercial\productos\PROGRAMA SUBSCRIPCION\2_FINAL\ACADEMICO\HOJAS_DE_NIVEL'
os.makedirs(OUT, exist_ok=True)


def shd(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), color); tcPr.append(el)


class Doc:
    def __init__(self):
        self.d = Document()
        for s in self.d.sections:
            s.top_margin = Cm(1.2); s.bottom_margin = Cm(1.0); s.left_margin = Cm(1.6); s.right_margin = Cm(1.6)
        self.d.styles['Normal'].font.name = 'Calibri'; self.d.styles['Normal'].font.size = Pt(9.5)

    def h(self, txt, size=11, before=7):
        p = self.d.add_paragraph(); p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
        r = p.add_run(txt); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAR

    def t(self, txt, size=9.5, color=None, bold=False, center=False, after=3):
        p = self.d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
        if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(txt); r.font.size = Pt(size); r.bold = bold
        if color: r.font.color.rgb = color

    def b(self, txt, size=9.5):
        p = self.d.add_paragraph(style='List Bullet'); p.paragraph_format.space_after = Pt(1.5)
        r = p.add_run(txt); r.font.size = Pt(size)

    def tabla(self, filas, anchos, size=8.5, bold_first=True):
        tb = self.d.add_table(rows=len(filas), cols=len(filas[0])); tb.style = 'Table Grid'
        for i, fila in enumerate(filas):
            for j, txt in enumerate(fila):
                c = tb.rows[i].cells[j]; c.width = Cm(anchos[j]); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
                r = p.add_run(txt); r.font.size = Pt(size)
                if i == 0: r.bold = True; shd(c, CREMA)
                elif j == 0 and bold_first: r.bold = True
        self.d.add_paragraph().paragraph_format.space_after = Pt(1)

    def save(self, name):
        p = os.path.join(OUT, name); self.d.save(p); print('OK', p)


def hoja(nivel, horas, banda, libro, resumen, puede, bloques, familias, examen, notas_extra=None, bloques_titulo='3. Mapa de módulos del libro, por bloques temáticos'):
    D = Doc()
    D.t(f'HOJA DE NIVEL {nivel} — LO MÍNIMO QUE DEBE CONTENER', bold=True, size=14, color=NAR, center=True, after=0)
    D.t('Para el docente líder del programa por suscripción · Base para construir el catálogo de escenarios y el mapa escenario → módulos · Documento interno · 5 de diciembre de 2026', size=9, color=GRIS, center=True, after=6)

    D.h('1. Datos del nivel', before=2)
    sesiones = horas // 2
    D.tabla([
        ['Dato', nivel],
        ['Horas del programa registrado (Res. 2253 de 2025)', f'{horas} horas = {sesiones} sesiones de 2 horas asistidas, como mínimo, para certificar'],
        ['Banda', banda],
        ['Libro oficial', libro],
        ['Qué certifica', f'Certificado de conocimientos académicos en el área de inglés, Nivel {nivel}, programa registrado. No certifica nivel del Marco Común Europeo; el programa está referenciado a él.'],
        ['Condiciones para presentar el examen de nivel', f'{horas} horas asistidas en sesiones de su banda + todos los módulos de esta hoja marcados + portafolio con video en al menos el 70% de las sesiones asistidas'],
    ], [6.0, 11.4])

    D.h('2. Lo que el estudiante debe poder hacer al cerrar el nivel')
    D.t(resumen, after=2)
    for x in puede: D.b(x)
    D.t('Se dice así en la hoja de ruta y en la venta: "al cerrar el nivel el estudiante puede…". Nunca "en tantos meses" ni "garantizado".', size=8.5, color=GRIS)

    D.h(bloques_titulo)
    D.t('Cada escenario del catálogo debe citar los módulos que cubre, por número. Ningún módulo de esta lista puede quedar sin escenario; en dos semanas de parrilla todos deben pasar al menos una vez. Los bloques temáticos son una agrupación propuesta para facilitar el diseño: el docente líder puede reagruparlos, no omitirlos.', size=8.5, color=GRIS)
    for titulo, filas in bloques:
        D.t(titulo, bold=True, size=9.5, after=1)
        D.tabla([['Módulo', 'Título del libro (página)', 'Lo que debe quedar dominado']] + filas, [1.6, 7.2, 8.6], size=8)

    D.h('4. Familias de escenarios que ya existen para este nivel (punto de partida)')
    D.t('Salen de las simulaciones y contextos de las guías vigentes de la academia. Sirven para no empezar de cero; el catálogo nuevo necesita mínimo 24 escenarios por banda, cada uno con módulos de los dos niveles de la banda.', size=8.5, color=GRIS)
    for x in familias: D.b(x, size=9)

    D.h('5. Qué debe medir el examen de nivel')
    for x in examen: D.b(x, size=9)

    D.h('6. Lo que debe traer cada hoja de ruta de un escenario de este nivel')
    for x in [
        'Nombre del escenario, situación en una frase y el rol de cada nivel de la banda.',
        'Módulos que cubre (números de esta hoja) y la mini explicación de la estructura del día con 6 a 10 ejemplos; vocabulario del escenario (10 a 15 palabras o expresiones).',
        'Lo que se prepara antes (5 a 10 minutos) y la tarea: el video corto en inglés y el escrito.',
        'El guion de los 20 minutos de entrada guiada (vocabulario, estructura, modelado) y las etapas de los 100 de práctica, con el ticket de salida ligado al objetivo del módulo.',
        'Sin nombres de metodologías, sin nombres de estudiantes, sin promesas de nivel ni de tiempo.',
    ]: D.b(x, size=9)
    if notas_extra:
        D.h('7. Notas específicas de este nivel')
        for x in notas_extra: D.b(x, size=9)
    D.t('Recibido:   Docente líder: ______________________________        Gerencia: ______________________________        Fecha: ____ / 12 / 2026', size=9.5)
    D.save(f'HOJA_NIVEL_{nivel}.docx')


# ============================================================ A1
hoja('A1', 90, 'Básica (A1 y A2 comparten sesión; el A1 toma el rol más simple del escenario)',
     'Libro A1 de la academia (35 módulos, M1 a M35, más el módulo 0 de pronunciación)',
     'Es el nivel de arranque: la persona pasa de cero a sostener intercambios cortos sobre sí misma, su rutina, su familia, su trabajo y lo que hizo ayer, con oraciones completas y preguntas bien formadas.',
     ['Presentarse y presentar a otros: nombre, profesión, emociones, lo que sabe y no sabe hacer (can / can\'t, be).',
      'Dar y pedir información de números, horas, precios, fechas y lugares, con las preposiciones del libro.',
      'Hablar de su rutina en presente simple (do / does, tercera persona, adverbios y expresiones de frecuencia) y de lo que está pasando ahora (presente continuo).',
      'Contar lo que hizo ayer con verbos regulares e irregulares y con was / were.',
      'Expresar posesión, gustos, necesidades y existencia (my / mine, object pronouns, have, want, need, there is / there are).',
      'Hablar de planes inmediatos (will, going to) y hacer recomendaciones simples (should).'],
     [
      ('Bloque 1 · Presentarse, habilidades y recomendaciones', [
        ['M1', 'Juan Can Play Soccer — The Structure of English (p.7)', 'Oración afirmativa, negativa y pregunta con "can"; vocabulario de habilidades'],
        ['M2', 'What Can You Play? — "What" & Subject Pronouns (p.19)', 'Pregunta con "what"; pronombres sujeto'],
        ['M3', 'No, I can\'t. — Short Answer (p.33)', 'Respuesta corta afirmativa y negativa'],
        ['M4', 'Where Should We Live? — Giving Recommendations (p.41)', 'Recomendar con "should"; "where"'],
        ['M20', 'You Should Be Happy! — "To Be" As a Regular Verb (p.245)', '"Be" después de "can" y "should"'],
      ]),
      ('Bloque 2 · Números, hora, fechas y lugares', [
        ['M5', 'Numbers to 100 — Count \'em! (p.61)', 'Números 0 a 100; precios'],
        ['M6', 'What Time Will You Eat Lunch? — The Simple Future (p.71)', '"Will" afirmativo, negativo y pregunta; la hora; vocabulario de rutina'],
        ['M7', 'Where and What Time? — Times and Places (p.89)', 'Combinar lugar y hora en preguntas y respuestas'],
        ['M28', 'Where Is It? — Prepositions of Location (p.319)', 'Ubicar objetos y lugares'],
        ['M29', 'When Is It? — Prepositions and Expressions of Time (p.325)', 'in / on / at con fechas y horas'],
        ['M30', 'When Is Juan\'s Birthday? — The Possessive Case (p.333)', 'El posesivo con apóstrofo; fechas'],
      ]),
      ('Bloque 3 · La rutina en presente', [
        ['M8', 'Where Do We Eat? — The Simple Present (p.99)', 'do / does en afirmativa, negativa y pregunta'],
        ['M9', 'He Eats in the Restaurant — Affirmative Exception (p.111)', 'Tercera persona sin auxiliar'],
        ['M12', 'How Often do You Play Soccer? — Adverbs of Frequency (p.153)', 'always, usually, never con varios auxiliares'],
        ['M13', 'We Play Hockey Twice a Week — Expressions of Frequency (p.165)', 'once a week, every day'],
        ['M14', 'Who Do You Study With? — The Preposition "With" (p.177)', '"With" en preguntas y respuestas; "who"'],
      ]),
      ('Bloque 4 · El pasado', [
        ['M10', 'What Time Did You Arrive? — Simple Past, Regular Verbs (p.123)', '-ed; did en negativa y pregunta; respuesta corta'],
        ['M11', 'She Ate in the Restaurant — Simple Past, Irregular Verbs (p.141)', 'Lista de irregulares del libro en uso'],
        ['M32', 'Diego Was Sick Yesterday — "Be" in the Simple Past (p.359)', 'was / were en las tres formas'],
      ]),
      ('Bloque 5 · Posesión, objetos, necesidades y existencia', [
        ['M15', 'I Love My Parents — The Possessive Adjectives (p.187)', 'my, your, his, her…'],
        ['M16', 'I Like It! — Object Pronouns (p.197)', 'me, him, them… y su diferencia con los sujetos'],
        ['M17', 'Do You Have Any Pizza? — "Have" and Indefinite Adjectives (p.209)', 'have; any / some'],
        ['M18', 'What Do You Need? — "Want", "Need", "Have" (p.223)', 'Diferenciar los tres verbos'],
        ['M19', 'What Do You Need to Do? — Double Verbs (p.233)', 'verbo + to + verbo'],
        ['M27', 'What Is It? — The Demonstrative Pronouns (p.309)', 'this, that, these, those'],
        ['M31', 'Is There Any Bread? — The Existence of Things (p.343)', 'there is / there are; any / some'],
      ]),
      ('Bloque 6 · El verbo "be": quién soy, cómo estoy, qué hago', [
        ['M21', 'I\'m Juan! — "Be" Affirmative (p.263)', 'am / is / are'],
        ['M22', 'You\'re Not Juan! — "Be" Negative (p.269)', 'Negativa y contracciones'],
        ['M23', 'Are You Juan? — "Be" Interrogative (p.275)', 'Pregunta con inversión'],
        ['M24', 'Yes, I am! — Short Answer for "Be" (p.283)', 'Respuesta corta'],
        ['M25', 'How Are You? — "Be" for Emotions (p.289)', 'Estados de ánimo; who / how'],
        ['M26', 'What Are You? — "Be" for Professions (p.297)', 'Profesiones; what / who / how'],
      ]),
      ('Bloque 7 · Lo que pasa ahora y lo que viene', [
        ['M33', 'What Are You Doing? — The Continuous (p.375)', 'Presente continuo en las tres formas'],
        ['M34', 'Usually, but not Today — Simple vs. Continuous (p.395)', 'Elegir entre los dos presentes'],
        ['M35', '"Going to" and "Gonna" — Another Future (p.403)', 'Planes con going to'],
        ['M0', 'English Pronunciation — 8 Tricks (p.3)', 'Transversal: se trabaja en todos los escenarios, no tiene escenario propio'],
      ]),
     ],
     ['Vida diaria y servicios: restaurante, supermercado, tienda, farmacia, transporte, pedir y dar direcciones, la hora y los precios.',
      'Presentación personal: primer día en un curso o un trabajo, conocer a un vecino, presentar a la familia, hablar de la profesión y de lo que uno sabe hacer.',
      'Rutina y agenda: una semana típica, una cita, un plan para el fin de semana, qué hice ayer.',
      'En la banda Básica, el A1 hace el rol del cliente, el nuevo, el que pregunta; el A2 hace el rol del que atiende, explica o resuelve.'],
     ['Parte oral (la que pesa): el estudiante sostiene un intercambio de 4 a 5 minutos sobre sí mismo, su rutina y su pasado reciente, y responde preguntas sin leer; se califican las formas de los bloques 1 a 7 en uso, no la teoría.',
      'Parte escrita, a mano y en la sede: preguntas y respuestas cortas que cubran los auxiliares del nivel (can, do / does, did, will, be en presente y pasado, there is / are).',
      'Un ítem por bloque temático como mínimo; los objetivos del libro ("sin dudar, …") son la rúbrica.',
      'El evaluador es distinto al docente de las sesiones del estudiante; el resultado lo comunica coordinación por escrito.'],
     ['El que empieza de cero necesita el rol de arranque de las dos primeras semanas (entregable 5 del encargo): roles fijos, frases hechas del escenario y mucho modelado.',
      'La pronunciación del módulo 0 se reparte entre los escenarios como calentamiento de 2 minutos, no como tema aparte.'])

# ============================================================ A2
hoja('A2', 110, 'Básica (A1 y A2 comparten sesión; el A2 toma el rol que explica, atiende o resuelve)',
     'Libro A2 de la academia (37 módulos: M1 a M44 sin M4, M9, M19, M25, M31, M35 ni M40, que no existen en el libro y se saltan)',
     'El nivel amplía el tiempo y la precisión: la persona pasa de oraciones sueltas a narrar, comparar, describir y condicionar, y sostiene una conversación cotidiana o de servicio sin perder el hilo.',
     ['Hablar del futuro de tres maneras (will, going to, presente para horarios) con fechas, días, meses y años, y expresar posibilidad (might).',
      'Conectar ideas con "that" y plantear condiciones reales e hipotéticas (primer y segundo condicional).',
      'Narrar el pasado con pasado simple y continuo, presente perfecto regular e irregular y la diferencia entre ambos; usar la voz pasiva básica.',
      'Usar gerundios e infinitivos y los verbos frasales separables y no separables del libro.',
      'Comparar y describir personas, ropa, objetos y cantidades (comparativos, superlativos, grados, so / too / enough, how many / how much, precios, orden de adjetivos, -ing / -ed, get).',
      'Describir cómo se hace algo (adverbios de manera) y pedir que otro haga algo (causativo activo: want / need someone to).'],
     [
      ('Bloque 1 · Calendario, futuro y posibilidad', [
        ['M1', 'I Will Play on Monday — The Future and Days of the Week (p.1)', 'will + días de la semana'],
        ['M2', 'Months and Years (p.13)', 'Meses y años en eventos'],
        ['M3', 'Days of the Month — The Ordinal Numbers (p.21)', 'Ordinales y fechas completas'],
        ['M5', 'The Future in Triplicate — Three Basic Future Forms (p.31)', 'will / going to / presente; cuándo cada uno'],
        ['M6', 'Right on Time! — Scheduled Events (p.41)', 'Horarios y eventos programados'],
        ['M7', 'You Might Learn Something — The Modal "Might" (p.51)', 'Posibilidad con might'],
      ]),
      ('Bloque 2 · Conectar ideas y poner condiciones', [
        ['M8', 'I Think that I\'m Learning! — The Relative Pronoun "That" (p.61)', 'Unir dos oraciones con that'],
        ['M10', 'I\'ll Buy Lunch! — The First Conditional (p.75)', 'if + presente, will'],
        ['M11', 'I\'d Eat a Cookie. — The Second Conditional (p.87)', 'if + pasado, would; tres formas'],
      ]),
      ('Bloque 3 · Contar el pasado y lo que ya pasó', [
        ['M12', 'I Was Playing when My Mom Called — Past Simple vs Continuous (p.99)', 'Elegir entre los dos pasados'],
        ['M13', 'I already knew that! — Already, Still, Until (p.107)', 'Los tres marcadores en uso'],
        ['M14', 'We Studied During the Game Again! — While, During, Again (p.121)', 'Los tres marcadores en uso'],
        ['M15', 'I Have Visited London — Present Perfect, Regular (p.133)', 'have / has + participio regular'],
        ['M16', 'I Have Gone to Paris — Present Perfect, Irregular (p.147)', 'Participios irregulares del libro'],
        ['M17', 'You Didn\'t, or You Haven\'t? — Perfect vs Simple Past (p.163)', 'Cuándo cada uno'],
        ['M18', 'You Are Loved! — Passive Voice, Regular Participles (p.173)', 'Pasiva básica; activa ↔ pasiva'],
      ]),
      ('Bloque 4 · Gerundios y verbos frasales', [
        ['M20', 'Playing is Fun! — Gerunds as Subjects (p.181)', '-ing como sujeto'],
        ['M21', 'We Shouldn\'t Swim After Eating — Gerunds after Prepositions (p.197)', 'preposición + -ing'],
        ['M22', 'I Love Swimming! — Gerunds with Double Verbs (p.207)', 'gerundio o infinitivo tras el verbo'],
        ['M23', 'I Asked for A Pencil. — Non-Separable Phrasal Verbs (p.221)', 'Lista del libro, en varios tiempos'],
        ['M24', 'I\'ll Pick You Up at 8:00. — Separable Phrasal Verbs (p.233)', 'Posición del objeto y del pronombre'],
      ]),
      ('Bloque 5 · Comparar y describir', [
        ['M26', 'I\'m as Big as My Dad — Equal Comparatives (p.241)', 'as … as'],
        ['M27', 'I\'m Smarter than Steve — Unequal Comparatives (p.247)', '-er / more … than'],
        ['M28', 'You\'re the Best! — The Superlative (p.253)', 'the -est / the most'],
        ['M29', 'How Tall Are You? — Degrees of Adjectives (p.261)', 'Intensificadores; preguntar el grado'],
        ['M30', 'Too Much or Just Enough? — Required Levels (p.267)', 'so / too / enough'],
        ['M36', 'What Are You Wearing? — Describing Clothing (p.301)', 'Ropa y accesorios'],
        ['M37', 'What Do You Look Like? — Describing People (p.307)', 'Rasgos físicos'],
        ['M38', 'Order of Adjectives (p.313)', 'Orden tradicional de los adjetivos'],
        ['M39', 'Mine, All Mine! — Possessive Pronouns (p.318)', 'mine, yours…; whose'],
        ['M41', 'This Is Interesting! — Participle Adjectives (p.326)', '-ing / -ed'],
        ['M42', 'Getting Crazy! — Changes of State (p.333)', 'get + adjetivo en varios tiempos'],
      ]),
      ('Bloque 6 · Cantidades y precios', [
        ['M32', 'How Many People Are There? — Countable Quantities (p.273)', 'how many / a few / a lot of'],
        ['M33', 'How Much Money Do You Have? — Uncountable Quantities (p.283)', 'how much / a bit of / a lot of'],
        ['M34', 'How Much Does It Cost? — Describing Prices (p.293)', 'cost / be / each'],
      ]),
      ('Bloque 7 · Cómo se hace y quién lo hace', [
        ['M43', 'How Do You Do? — Adverbs of Manner (p.340)', '-ly; fast / well / hard; posición'],
        ['M44', 'I Want You to Go — The Active Causative (p.347)', 'want / need / would like + persona + to + verbo'],
      ]),
     ],
     ['Servicio y comercio: entrevista de trabajo, agencia de viajes, hotel, tienda y devoluciones, restaurante, servicio al cliente, reunión de equipo (de las guías A2 vigentes).',
      'Narración: contar un viaje, un día que salió mal, lo que ya hice y lo que me falta, una anécdota con dos pasados.',
      'Descripción y comparación: elegir entre dos productos, describir a una persona perdida, comparar ciudades o trabajos, pedir presupuesto.',
      'En la banda Básica, el A2 atiende al A1: el recepcionista, el vendedor, el que explica el horario, el entrevistador.'],
     ['Parte oral: una narración de 2 a 3 minutos (pasado simple, continuo y perfecto) y un intercambio de servicio de 3 a 4 minutos con comparación, condición y cantidades; se califican los bloques 1 a 7 en uso.',
      'Parte escrita, a mano y en la sede: redacción corta (8 a 10 oraciones) con futuro, condicional, perfecto y pasiva; ejercicios de verbos frasales y orden de adjetivos.',
      'Un ítem por bloque como mínimo; los objetivos del libro son la rúbrica.',
      'Evaluador distinto al docente; resultado por coordinación.'],
     ['Los módulos que no existen (M4, M9, M19, M25, M31, M35, M40) no se inventan ni se rellenan: la numeración del libro salta y la hoja de ruta lo dice.',
      'El arco de repaso A2 → B1 que ya existe en las guías (tiempos verbales, comparativos, frasales, preguntas, preposiciones) sirve de base para los escenarios de cierre del nivel.'])

# ============================================================ B1
hoja('B1', 175, 'Avanzada (B1 y B2 comparten sesión; el B1 toma el rol operativo del escenario)',
     'Libro B1 de la academia (12 módulos, M1 a M12). Además, el nivel consolida los módulos más difíciles de A1 y A2 en uso: ese repaso vive dentro de los escenarios, no como módulos aparte.',
     'Es el nivel de la comunicación profesional: la persona sostiene conversaciones largas, matiza, reporta lo que otros dijeron, plantea hipótesis sobre el pasado y combina oraciones con naturalidad.',
     ['Mantener una conversación: confirmar con question tags, decidir entre dos opciones (either / neither / both), deducir (must / might / can\'t).',
      'Hablar de lo que pudo ser: tercer condicional, could have / should have (arrepentimiento y crítica).',
      'Conectar y precisar: conectores de causa y contraste, pronombres relativos, preguntas indirectas.',
      'Reportar lo que otros dijeron o preguntaron (say / tell / ask, cambio de tiempos) y manejar los tiempos perfectos (presente, pasado, futuro y continuos).',
      'Expresar que otro hizo algo por uno (causativo), describir con adjetivos avanzados y usar pronombres indefinidos y reflexivos.',
      'Hacerlo todo en contextos de trabajo: briefings, entrevistas, onboarding, coordinación de horarios, planeación, evaluaciones, negociación con proveedores, recepción y reportes.'],
     [
      ('Bloque 1 · Sostener la conversación', [
        ['M1', 'Question Tags — Confirming and Maintaining Conversation (p.1)', 'Tags con todos los auxiliares; entonación'],
        ['M2', 'Either, Neither, Both — Decisions with Two Options (p.7)', 'Acuerdo, desacuerdo y elección entre dos'],
        ['M3', 'Deduction — Expressing Suppositions (p.21)', 'must / might / can\'t para deducir'],
      ]),
      ('Bloque 2 · Lo que pudo ser', [
        ['M4', 'The Third Conditional — What Would You Have Done? (p.27)', 'if + past perfect, would have'],
        ['M5', 'Could Have / Should Have — The Perfect Modals (p.41)', 'Arrepentimiento y crítica del pasado'],
      ]),
      ('Bloque 3 · Conectar y precisar', [
        ['M6', 'Connectors of Cause and Contrast (p.51)', 'because / since / although / even though / however…'],
        ['M7', 'Relative Pronouns & Embedded Questions (p.61)', 'who / which / that; restrictivas y no restrictivas; preguntas indirectas'],
      ]),
      ('Bloque 4 · Reportar y los tiempos perfectos', [
        ['M8', 'Reported Speech — He Said, She Said (p.83)', 'say / tell / ask; cambio de tiempos'],
        ['M9', 'More About Perfect Tenses — Not So Simple, Anymore! (p.97)', 'Presente, pasado y futuro perfecto; continuos'],
      ]),
      ('Bloque 5 · Causativo, descripción y pronombres avanzados', [
        ['M10', 'The Causative — The Devil Made Me Do It (p.117)', 'have / get something done; make / let'],
        ['M11', 'Advanced Adjectives — Tell Me About It! (p.127)', 'Adjetivos compuestos y de grado'],
        ['M12', 'Advanced Pronouns — I Can Do It Myself! (p.145)', 'Indefinidos y reflexivos'],
      ]),
      ('Repaso integrado dentro de los escenarios (no son módulos del B1, pero deben aparecer)', [
        ['A1', 'M10, M11, M13, M15, M16 (pasado, frecuencia, posesivos, pronombres objeto)', 'En uso, sin volver a explicar'],
        ['A2', 'M12, M15 a M18, M20, M32 a M42 (pasados, perfecto, pasiva, gerundio, cantidades, descripción)', 'En uso, sin volver a explicar'],
      ]),
     ],
     ['Trabajo: briefing de equipo, entrevista de trabajo (candidato y entrevistador), onboarding del primer día, coordinación de horarios y turnos, planeación de un proyecto, evaluación de desempeño, negociación con un proveedor, recepción de una empresa, reporte a un jefe (de las guías B1 vigentes).',
      'Hitos que ya existen y se pueden volver escenarios: entrevista simulada, negociación, debate, taller de pitch, panel de preguntas.',
      'En la banda Avanzada, el B1 ejecuta (el empleado, el candidato, el que reporta) y el B2 dirige o presiona (el jefe, el cliente difícil, el panel).'],
     ['Parte oral: una entrevista o reunión simulada de 5 a 6 minutos en la que el estudiante reporta, deduce, condiciona y conecta; se califican los cinco bloques en uso y la fluidez.',
      'Parte escrita, a mano y en la sede: un correo o reporte de 12 a 15 oraciones con discurso indirecto, tiempos perfectos y conectores; ejercicios de tercer condicional y relativos.',
      'Un ítem por bloque como mínimo; se usa la rúbrica que el docente líder entrega en el entregable 7.',
      'Evaluador distinto al docente; resultado por coordinación.'],
     ['El B1 de la academia siempre ha tenido dos pistas (conversación y gramática) con intercambio de errores entre docentes. En la suscripción las dos pistas viven en la misma sesión: 20 minutos de estructura y 100 de uso. El error paper del escenario reemplaza el intercambio escrito.',
      'El estudiante que llega a B1 desde afuera entra con prueba de ubicación; si falla en los módulos de repaso de A2, se le marcan como pendientes de su lista y los cubre en escenarios de la banda Avanzada que los traigan.'])

# ============================================================ B2
hoja('B2', 200, 'Avanzada (B1 y B2 comparten sesión; el B2 toma el rol que dirige, presiona o decide)',
     'No tiene libro. El nivel es conversacional: avanza por contextos de uso, y las estructuras del B1 se vuelven reflejo. El plan de estudios registrado habla de 12 módulos: aquí se proponen 12 módulos de contexto, construidos a partir de los 71 contextos que ya están escritos en las guías vigentes del B2. El docente líder los confirma o reagrupa.',
     'Es el nivel en que el inglés deja de ser el tema y se vuelve la herramienta: la persona trabaja, discute, presenta, negocia y reacciona bajo presión en inglés, con la gramática del B1 ya automática.',
     ['Resolver cualquier situación de la vida diaria en un país de habla inglesa (restaurante, transporte, compras, médico, vivienda, banco, aeropuerto, teléfono, vecinos) y contar su propia historia de principio a fin.',
      'Moverse en el mundo profesional: presentarse, contar su CV, pasar entrevistas, participar en reuniones, presentar, dar y recibir estado de avance, atender y calmar clientes, negociar, decir no, asumir errores, dar y recibir retroalimentación, pedir un aumento, manejar una crisis.',
      'Sostener la fluidez bajo presión: debatir, improvisar sobre un tema recién dado, defender la posición contraria, responder a un panel hostil, mantener la palabra cuando lo interrumpen, interpretar para otro, explicar lo complejo de manera simple.',
      'Escribir a mano y en la sede textos de trabajo (perfil profesional, correo, resumen de reunión) y presentarlos en voz alta.',
      'Preparación profesional del nivel: hoja de vida y perfil en inglés dichos en voz alta, portafolio, proyecto final en vivo con preguntas del público. Nunca se promete empleo, visa ni resultado.'],
     [
      ('Fase 1 · La vida diaria en inglés (contextos 1 a 20 de las guías vigentes)', [
        ['B2-M1', 'Servicios y compras: restaurante, moverse en la ciudad, compras y devoluciones, el banco', 'Quejarse, reclamar, pedir aclaración, negociar una solución; conectores de contraste; condicionales en uso'],
        ['B2-M2', 'Salud y vivienda: el médico, arrendar y pedir arreglos, el cuerpo, problemas técnicos', 'Describir síntomas y daños, pedir que arreglen (causativo), seguir instrucciones'],
        ['B2-M3', 'Relación con otros: small talk, hacer y cambiar planes, vecinos, dar una mano, desacuerdos', 'Mantener la conversación (tags, either / neither), proponer, rechazar con cortesía, discrepar'],
        ['B2-M4', 'Contar y moverse: contar la propia historia de principio a fin, el aeropuerto, el teléfono, el primer día de trabajo, el simulacro de emergencia', 'Narrar con todos los pasados y perfectos; hablar sin ver la cara; tomar el mando'],
      ]),
      ('Fase 2 · El mundo profesional (contextos 21 a 50)', [
        ['B2-M5', 'Quién soy en el trabajo: presentación profesional, el CV en voz alta, entrevista I y II, la otra silla (ser el entrevistador), networking', 'Hablar de sí mismo con estructura; responder preguntas difíciles; hacer preguntas'],
        ['B2-M6', 'Reuniones y presentaciones: primera semana, la reunión, la presentación de tres minutos, estado de avance, reunión remota, presentar los números del mes, el taller', 'Tomar la palabra, estructurar, resumir, presentar datos'],
        ['B2-M7', 'Clientes y negociación: llamada de descubrimiento, llamada al cliente, cliente molesto, negociación I y II, el pitch de 90 segundos, el proveedor que incumplió', 'Entender la necesidad, calmar, poner precio, ceder y pedir, reclamar con firmeza'],
        ['B2-M8', 'Situaciones difíciles en el equipo: plazos y decir no, asumir un error, retroalimentación, conflicto de equipo, pedir aumento, la crisis, entregar el puesto, anunciar un cambio, renunciar bien', 'Decir lo difícil con respeto; discurso indirecto; condicionales del pasado; el perfil profesional de cinco minutos (hito del nivel)'],
      ]),
      ('Fase 3 · Fluidez bajo presión (contextos 51 a 71)', [
        ['B2-M9', 'Debate y argumentación: debate I y II, abogado del diablo, el tribunal, contrainterrogatorio', 'Argumentar, refutar, cerrar; responder solo lo que se pregunta'],
        ['B2-M10', 'Improvisación: pensar de pie, el panel hostil, el cambio de último minuto, mantener la palabra, el discurso que se rompe, la presentación sorpresa, el micrófono abierto', 'Hablar sin preparación y sin perder el hilo'],
        ['B2-M11', 'Comunicar para otros: el puente (interpretar en vivo), decirlo más simple, corregir un rumor, el periodista, la entrevista de radio, la lluvia de ideas, el brindis improvisado', 'Adaptar el registro al oyente; reformular; sintetizar'],
        ['B2-M12', 'Proyecto final y cierre: el perfil escrito en clase y dicho en cinco minutos; proyecto final en vivo con preguntas del público; grabación de salida', 'Integra todo el nivel; es la evidencia del portafolio'],
      ]),
     ],
     ['Todo el catálogo del B2 ya existe: los 71 contextos de las guías vigentes son escenarios casi listos; falta reescribirlos en formato de hoja de ruta de 2 horas y asignarles el rol del B1 que comparte la sesión.',
      'Cada noche de B2 trae además un banco de 6 a 8 expresiones nuevas y un trabalenguas de vocalización: se conservan como parte fija de los 20 minutos de entrada.',
      'En la banda Avanzada, el B2 es el jefe, el cliente difícil, el panel, el entrevistador, el que presiona; el B1 ejecuta.'],
     ['Parte oral (la que pesa): presentación profesional de 5 minutos sin leer, más 5 minutos de preguntas hostiles de un panel; se califica fluidez, precisión de las estructuras del B1 en uso, capacidad de reaccionar y registro.',
      'Parte escrita, a mano y en la sede: el perfil profesional o un correo de trabajo de 15 a 20 oraciones; se califica organización, conectores, discurso indirecto y corrección.',
      'Proyecto final en vivo con preguntas del público como evidencia del portafolio; la grabación de salida se archiva.',
      'Evaluador distinto al docente; resultado por coordinación. Nunca se afirma que el resultado equivale a un nivel del Marco Común Europeo.'],
     ['Toda escritura evaluable del B2 se hace a mano y en el aula, nunca en casa: es la regla anti-fraude del nivel.',
      'El B2 no explica gramática en tablero: la corrección es al vuelo y en la simulación. Los 20 minutos de entrada son modelado y vocabulario, no lección.',
      'Los 12 módulos de contexto son una propuesta: el docente líder puede reagrupar los 71 contextos, pero el plan de estudios debe seguir mostrando 12 módulos con sus horas.'],
     bloques_titulo='3. Mapa de módulos del nivel (propuesta de 12 módulos de contexto)')
