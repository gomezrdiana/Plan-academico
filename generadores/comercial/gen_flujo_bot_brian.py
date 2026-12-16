# -*- coding: utf-8 -*-
"""Flujo del bot de WhatsApp (tablero de gerencia, 16/12/2026) -> HTML de 2 paginas (carta horizontal).
Fuente: recursos/marca heiiu/workflow de bot Dic 16 2026 Brian.jpeg (foto del tablero).
Salida: recursos/comercial/campañas/FLUJO_BOT_WHATSAPP_2026-12-16_BRIAN.html (PDF con Edge, sesion principal).
Correr desde la raiz: python -X utf8 generadores/comercial/gen_flujo_bot_brian.py
"""
import os, io, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'recursos', 'comercial', 'campañas', 'FLUJO_BOT_WHATSAPP_2026-12-16_BRIAN.html')

NAR, AMA, CREMA, GRIS, LINEA = '#E54C09', '#FBC900', '#FFF8E7', '#5f5f5f', '#e8e2d6'

# ---------- cajas del diagrama (x, y, w, h) ----------
BOX = {
 '1':   (16,  190, 250, 150),
 '1.1': (330, 14,  330, 96),
 '1.2': (330, 122, 330, 96),
 '1.3': (330, 230, 330, 96),
 '1.4': (330, 338, 330, 82),
 '1.5': (330, 432, 330, 118),
 'Q':   (722, 40,  238, 100),
 'C':   (722, 212, 238, 134),
 'A':   (722, 428, 238, 70),
}
TITULO = {
 '1': '1 · Mensaje de bienvenida', '1.1': '1.1 · Info de cursos', '1.2': '1.2 · Info de precios',
 '1.3': '1.3 · Info de horarios y modalidades', '1.4': '1.4 · Quiero inscribirme', '1.5': '1.5 · Tengo otras preguntas',
 'Q': 'Q · El bot perfila: dos preguntas', 'C': 'C · Modo de contacto y cita', 'A': 'Asesora comercial: cierra',
}
DICE = {
 '1': '“Cuéntanos cómo te podemos ayudar”', '1.1': '“¿Te gustaría conocer sobre…?”', '1.2': '“¿Te gustaría saber más sobre…?”',
 '1.3': '“¿Te gustaría saber más sobre…?”', '1.4': 'Mensaje motivador (“¡Increíble!”)',
 '1.5': 'Pregunta abierta. La respuesta del bot SIEMPRE lleva a hablar con un asesor.',
 'Q': 'Antes de hablar de contacto, en un solo mensaje:', 'C': '“¿Cómo quieres que te contacte el asesor?” Dos intentos.',
 'A': 'Agendó: llega a cerrar. No agendó: lo contacta ella, en caliente.',
}
# opciones: (texto, destino)
OPC = {
 '1':   [('Info cursos', '1.1'), ('Precios', '1.2'), ('Horarios y modalidades', '1.3'), ('Quiero inscribirme', '1.4'), ('Tengo otras preguntas', '1.5')],
 '1.1': [('Conoce precios', '1.2'), ('Conoce horarios', '1.3'), ('Asesoría personalizada', 'Q')],
 '1.2': [('Nuestros programas', '1.1'), ('Nuestros horarios y modalidades', '1.3'), ('Asesoría personalizada', 'Q')],
 '1.3': [('Nuestros programas', '1.1'), ('Nuestros precios', '1.2'), ('Asesoría personalizada', 'Q')],
 '1.4': [('Matricularme con un asesor', 'Q'), ('Quiero información de pago', 'Q')],
 '1.5': [('Hablar con un asesor', 'Q'), ('Volver al menú principal', '1')],
 'Q':   [('1. Perfil: ¿para quién es el inglés?', 'C'), ('2. Motivo: ¿para qué quiere aprender inglés?', 'C')],
 'C':   [('Continuar por chat', 'A'), ('Agendar una videollamada', 'A'), ('Agendar llamada telefónica', 'A'), ('Agendar cita en la sede', 'A')],
 'A':   [],
}
COLOR = {'1': NAR, '1.1': '#f0661f', '1.2': '#f0661f', '1.3': '#f0661f', '1.4': '#f0661f', '1.5': '#f0661f', 'C': '#8f2b02', 'Q': '#8f2b02', 'A': '#3a2a00'}

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def caja(k):
    x, y, w, h = BOX[k]
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{LINEA}" stroke-width="1.2"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="10" fill="{COLOR[k]}"/>',
           f'<rect x="{x}" y="{y+12}" width="{w}" height="10" fill="{COLOR[k]}"/>',
           f'<text x="{x+9}" y="{y+15.5}" class="tt">{esc(TITULO[k])}</text>',
           f'<text x="{x+9}" y="{y+36}" class="dice">{esc(DICE[k])}</text>']
    yy = y + 52
    for t, dest in OPC[k]:
        chip = '' if dest == '' else f'<text x="{x+w-9}" y="{yy}" class="dest" text-anchor="end">→ {esc(dest)}</text>'
        bullet = f'<rect x="{x+10}" y="{yy-8}" width="8" height="8" rx="1.5" fill="none" stroke="{GRIS}" stroke-width="1"/>' if k != 'Q' else f'<circle cx="{x+14}" cy="{yy-3.5}" r="3" fill="{NAR}"/>'
        out.append(bullet + f'<text x="{x+24}" y="{yy}" class="op">{esc(t)}</text>' + chip)
        yy += 16
    return '\n'.join(out)

def flecha(x1, y1, x2, y2, color=NAR, dash=''):
    cx = (x1 + x2) / 2
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="M{x1},{y1} C{cx},{y1} {cx},{y2} {x2},{y2}" fill="none" stroke="{color}" stroke-width="1.4" marker-end="url(#m)"{d}/>'

def fila_y(k, i):
    return BOX[k][1] + 52 + 16 * i - 4

svg = ['<svg viewBox="0 0 1000 560" xmlns="http://www.w3.org/2000/svg">',
       f'<defs><marker id="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{NAR}"/></marker>'
       f'<marker id="mg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#8f2b02"/></marker></defs>']
# flechas 1 -> 1.x
x1 = BOX['1'][0] + BOX['1'][2]
for i, (_, dest) in enumerate(OPC['1']):
    svg.append(flecha(x1, fila_y('1', i), BOX[dest][0], BOX[dest][1] + 11))
# bus hacia C: toda opcion "C" sale por la derecha de su caja a una linea vertical y entra a C
xb = BOX['1.1'][0] + BOX['1.1'][2]; xbus = 700
for k in ('1.1', '1.2', '1.3', '1.4', '1.5'):
    for i, (_, dest) in enumerate(OPC[k]):
        if dest == 'Q':
            y = fila_y(k, i)
            svg.append(f'<path d="M{xb},{y} L{xbus},{y}" fill="none" stroke="#8f2b02" stroke-width="1.4"/>')
            svg.append(f'<circle cx="{xbus}" cy="{y}" r="2.6" fill="#8f2b02"/>')
ytop = fila_y('1.1', 2); ybot = fila_y('1.5', 0); yc = BOX['Q'][1] + BOX['Q'][3] / 2
svg.append(f'<path d="M{xbus},{ytop} L{xbus},{ybot}" fill="none" stroke="#8f2b02" stroke-width="1.4"/>')
svg.append(f'<path d="M{xbus},{yc} L{BOX["Q"][0]},{yc}" fill="none" stroke="#8f2b02" stroke-width="1.4" marker-end="url(#mg)"/>')
svg.append(f'<circle cx="{xbus}" cy="{yc}" r="2.6" fill="#8f2b02"/>')
svg.append(f'<text x="{xbus}" y="557" class="nota" text-anchor="middle">↑ toda “asesoría” o “asesor” entra por aquí a Q</text>')
# C -> A por la derecha: no agendó
xr = BOX['C'][0] + BOX['C'][2]; ya = BOX['A'][1] + BOX['A'][3] / 2; yc3 = BOX['C'][1] + BOX['C'][3] - 12
svg.append(f'<path d="M{xr},{yc3} C{xr+30},{yc3} {xr+30},{ya} {BOX["A"][0]+BOX["A"][2]},{ya}" fill="none" stroke="{NAR}" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#m)"/>')
svg.append(f'<text x="{xr+27}" y="{(yc3+ya)/2}" class="nota" transform="rotate(90 {xr+27},{(yc3+ya)/2})" text-anchor="middle">no agendó: pasa igual, con el perfil</text>')
# Q -> C -> A
cx = BOX['Q'][0] + BOX['Q'][2] / 2
svg.append(f'<path d="M{cx},{BOX["Q"][1]+BOX["Q"][3]} L{cx},{BOX["C"][1]}" fill="none" stroke="#8f2b02" stroke-width="1.6" marker-end="url(#mg)"/>')
svg.append(f'<text x="{cx+6}" y="{(BOX["Q"][1]+BOX["Q"][3]+BOX["C"][1])/2+4}" class="nota">con las dos respuestas</text>')
svg.append(f'<path d="M{cx},{BOX["C"][1]+BOX["C"][3]} L{cx},{BOX["A"][1]}" fill="none" stroke="#8f2b02" stroke-width="1.6" marker-end="url(#mg)"/>')
svg.append(f'<text x="{cx+6}" y="{(BOX["C"][1]+BOX["C"][3]+BOX["A"][1])/2+4}" class="nota">agendó: con la cita</text>')
# volver al menu (1.5 -> 1), punteada
svg.append(f'<path d="M{BOX["1.5"][0]},{fila_y("1.5",1)} C 300,{fila_y("1.5",1)} 300,{BOX["1"][1]+BOX["1"][3]+10} {BOX["1"][0]+BOX["1"][2]-40},{BOX["1"][1]+BOX["1"][3]}" fill="none" stroke="{GRIS}" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#m)"/>')
for k in BOX:
    svg.append(caja(k))
svg.append('</svg>')
SVG = '\n'.join(svg)

PIE = ('Global Teacher S.A.S. · NIT 900.422.478-2 · Heiiu English Academy · Licencia de funcionamiento Res. 1683 de 2012 · Programas de inglés A1, A2, B1 y B2 registrados mediante Res. 2253 del 26 de agosto de 2025, '
       'Secretaría de Educación de Bucaramanga · Certificado de conocimientos académicos por nivel · Institución sujeta a inspección y vigilancia · 317 717 3641')

def fila(n, dice, botones, va):
    return f'<tr><td class="n">{n}</td><td>{dice}</td><td>{botones}</td><td>{va}</td></tr>'

TABLA = '\n'.join([
 fila('1 · Bienvenida', 'Saluda y pregunta: “Cuéntanos cómo te podemos ayudar”.', 'Info cursos · Precios · Horarios y modalidades · Quiero inscribirme · Tengo otras preguntas', '1.1 · 1.2 · 1.3 · 1.4 · 1.5'),
 fila('1.1 · Info de cursos', 'Envía la información de los cursos y pregunta: “¿Te gustaría conocer sobre…?”', 'Conoce precios · Conoce horarios · Asesoría personalizada', '1.2 · 1.3 · Q'),
 fila('1.2 · Info de precios', 'Envía los precios y pregunta: “¿Te gustaría saber más sobre…?”', 'Nuestros programas · Nuestros horarios y modalidades · Asesoría personalizada', '1.1 · 1.3 · Q'),
 fila('1.3 · Info de horarios', 'Envía horarios y modalidades y pregunta: “¿Te gustaría saber más sobre…?”', 'Nuestros programas · Nuestros precios · Asesoría personalizada', '1.1 · 1.2 · Q'),
 fila('1.4 · Quiero inscribirme', 'Mensaje motivador (“¡Increíble!”) y ofrece dos caminos.', 'Matricularme con un asesor · Quiero información de pago', 'Q · Q'),
 fila('1.5 · Otras preguntas', 'Deja escribir libre. Responde y SIEMPRE cierra invitando a hablar con un asesor.', 'Hablar con un asesor · Volver al menú principal', 'Q · 1'),
 fila('Q · Perfilar', 'En un solo mensaje hace dos preguntas: (1) ¿para quién es el inglés? (quién va a estudiar) y (2) ¿para qué quiere aprender inglés? (intención o motivo). Espera la respuesta.', '(respuesta libre)', 'C'),
 fila('C · Contacto y cita', 'Pregunta cómo quiere que lo contacte el asesor y agenda día y hora. Si no elige o no responde, un segundo intento con dos horarios concretos. Si tampoco, el lead pasa a la asesora ese mismo día con la nota “no agendó”. Aun en “continuar por chat” deja día y hora para que el asesor escriba.', 'Continuar por chat · Agendar una videollamada · Agendar llamada telefónica · Agendar cita en la sede', 'Asesora (los cuatro)'),
 fila('Asesora', 'Siempre recibe las dos respuestas de Q. Si agendó: la cita, y llega a cerrar. Si no agendó: lo contacta ella el mismo día, ya sabiendo quién va a estudiar y para qué.', '—', 'fin del bot'),
])

HTML = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Flujo del bot de WhatsApp · 16/12/2026</title>
<style>
  @page {{ size: Letter landscape; margin: 7mm 9mm; }}
  :root {{ --nar:{NAR}; --ama:{AMA}; --crema:{CREMA}; --gris:{GRIS}; --linea:{LINEA}; }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; font-family: "Segoe UI", Calibri, Arial, sans-serif; color:#222; font-size: 9pt; line-height: 1.25; }}
  header {{ display:flex; align-items:flex-end; justify-content:space-between; border-bottom: 3px solid var(--nar); padding-bottom: 4px; margin-bottom: 5px; }}
  .logo {{ font-weight: 800; font-size: 18pt; color: var(--nar); line-height: 1; }}
  .logo small {{ display:block; font-weight: 400; font-size: 7pt; color: var(--gris); letter-spacing: 2px; margin-top: 2px; }}
  h1 {{ margin:0; font-size: 16pt; color: var(--nar); font-weight: 800; text-align:right; line-height:1; }}
  h1 small {{ display:block; font-size: 8pt; color: var(--gris); font-weight: 400; margin-top: 3px; }}
  svg {{ width: 100%; height: auto; display:block; }}
  .tt {{ font: 700 9.5px "Segoe UI", Arial; fill:#fff; }}
  .dice {{ font: italic 8.4px "Segoe UI", Arial; fill:#444; }}
  .op {{ font: 8.8px "Segoe UI", Arial; fill:#222; }}
  .dest {{ font: 700 8.4px "Segoe UI", Arial; fill:{NAR}; }}
  .nota {{ font: italic 7.6px "Segoe UI", Arial; fill:{GRIS}; }}
  .leyenda {{ display:flex; gap: 18px; font-size: 7.8pt; color: var(--gris); margin-top: 3px; }}
  .leyenda b {{ color: var(--nar); }}
  .pb {{ page-break-before: always; }}
  h2 {{ font-size: 10.5pt; color: var(--nar); margin: 6px 0 3px; }}
  table {{ width:100%; border-collapse: collapse; }}
  th, td {{ border: 1px solid var(--linea); padding: 3px 6px; text-align:left; vertical-align: top; font-size: 8.4pt; }}
  th {{ background: var(--crema); font-size: 7.8pt; }}
  td.n {{ font-weight: 800; white-space: nowrap; }}
  .reglas {{ display:grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 6px; }}
  .box {{ background: var(--crema); border: 1px solid #f3d9c8; border-radius: 10px; padding: 6px 9px; font-size: 8.4pt; }}
  .box b {{ color: var(--nar); }}
  .box p {{ margin: 0 0 3px; }}
  .aviso {{ background: var(--crema); border: 1px solid #f3d9c8; border-radius: 8px; padding: 4px 8px; font-size: 7.8pt; margin: 2px 0 5px; }}
  .msgs {{ column-count: 3; column-gap: 10px; }}
  .msg {{ break-inside: avoid; border: 1px solid var(--linea); border-radius: 8px; padding: 4px 7px; margin-bottom: 6px; font-size: 7.7pt; line-height: 1.22; }}
  .msg b {{ display:block; color: var(--nar); font-size: 8.2pt; margin-bottom: 2px; }}
  .msg p {{ margin: 0 0 3px; }}
  .msg i {{ display:block; color: var(--gris); font-size: 7.2pt; margin-bottom: 3px; }}
  footer {{ margin-top: 4px; font-size: 6pt; color: #777; text-align:center; line-height: 1.25; }}
</style></head>
<body>
<header><div class="logo">heiiu<small>· ENGLISH ACADEMY ·</small></div>
<h1>FLUJO DEL BOT DE WHATSAPP<small>Para construir en la plataforma · versión del 16 de diciembre de 2026 · hoja 1: el mapa · hoja 2: qué hace cada paso · hoja 3: textos propuestos</small></h1></header>
{SVG}
<div class="leyenda"><span><b>→ 1.2</b> a dónde lleva cada botón</span><span><b>Línea café</b> todo lo que pide asesor o asesoría entra a Q, y de Q pasa a C</span><span><b>Punteada</b> vuelve al inicio, o lead que no agendó</span><span>Las cajas 1.1, 1.2 y 1.3 se cruzan entre sí: desde cualquiera se llega a las otras dos o a la asesoría.</span></div>
<footer>{PIE}</footer>

<div class="pb"></div>
<header><div class="logo">heiiu<small>· ENGLISH ACADEMY ·</small></div>
<h1>QUÉ HACE CADA PASO<small>hoja 2 · flujo del bot de WhatsApp · 16 de diciembre de 2026</small></h1></header>
<table>
<tr><th style="width:15%">Paso</th><th style="width:37%">Qué hace / qué dice el bot</th><th style="width:33%">Botones</th><th style="width:15%">A dónde va</th></tr>
{TABLA}
</table>
<div class="reglas">
  <div class="box">
    <p><b>Reglas del flujo</b></p>
    <p>1. Todo camino termina en la asesora: cada caja tiene un botón de asesoría o asesor, y la pregunta abierta (1.5) siempre cierra invitando a hablar con uno.</p>
    <p>2. Primero perfila, después contacta: toda “asesoría” o “asesor” pasa por Q (dos preguntas en un solo mensaje) y solo después el bot pregunta cómo quiere que lo contacte el asesor y agenda la cita (C). La asesora cierra.</p>
    <p>3. Las cajas de información (1.1, 1.2, 1.3) se enlazan entre sí: el cliente puede ir de cursos a precios, de precios a horarios y de horarios a cursos sin volver al inicio.</p>
    <p>4. “Volver al menú principal” existe solo en 1.5.</p>
    <p>5. <b>El bot agenda; lo que no agenda, lo contacta la asesora.</b> En C el bot intenta dos veces (la pregunta y una segunda con dos horarios concretos). Si la persona no elige, dice “después” o deja de responder, el lead pasa a la asesora ese mismo día con la nota “no agendó” y las respuestas de Q. Ningún lead se queda en el bot.</p>
    <p>6. <b>Ningún chat se queda suelto antes de C.</b> Si en cualquier punto (leyendo cursos, precios u horarios; en Q; o en la pregunta abierta) la persona lleva 30 minutos sin responder, el bot manda un solo mensaje invitando a la asesoría personalizada. Si sigue callada, al final del día pasa a la asesora como lead frío, con lo que haya alcanzado a contar y el último paso en que quedó.</p>
  </div>
  <div class="box">
    <p><b>Lo que la asesora recibe del bot</b></p>
    <p>Las dos respuestas de Q (quién va a estudiar y para qué quiere el inglés) + el modo de contacto elegido con la cita: chat, videollamada, llamada o cita en la sede.</p>
    <p>Y, al final de cada día, la lista de leads fríos (regla 6): nombre o número, último paso y lo que respondió.</p>
    <p><b>Textos</b></p>
    <p>Los textos de cada mensaje (información de cursos, precios, horarios, mensaje motivador, mensaje Q) los entrega gerencia aparte; este documento define la estructura y los botones.</p>
  </div>
</div>
<footer>{PIE}</footer>
<div class="pb"></div>
<header><div class="logo">heiiu<small>· ENGLISH ACADEMY ·</small></div>
<h1>TEXTOS PROPUESTOS PARA CADA MENSAJE<small>hoja 3 · propuesta de gerencia para el trafficker: él decide cómo los usa · cambios de fondo los aprueba gerencia</small></h1></header>
<div class="aviso">Reglas de todos los textos: se tutea · nunca se promete resultado, empleo, visa, ni que sea fácil o rápido · no hay clase de prueba ni descuentos · las dos tarifas se muestran siempre juntas · la dirección de la sede solo se da con la cita confirmada · si el bot no sabe algo, no inventa: lo pasa al asesor.</div>
<div class="msgs">
<div class="msg"><b>1 · Bienvenida</b><p>¡Hola! Soy el asistente de Heiiu English Academy, en Bucaramanga. Cuéntanos cómo te podemos ayudar:</p><i>Botones: Info cursos · Precios · Horarios y modalidades · Quiero inscribirme · Tengo otras preguntas</i></div>
<div class="msg"><b>1.1 · Info de cursos</b><p>Nuestro programa de inglés por suscripción funciona con sesiones presenciales de 2 horas que reservas cada semana, de lunes a sábado, en los horarios que te sirvan. Tienes tres planes según tu ritmo: Explorer (hasta 6 sesiones por semana), Dreamer (hasta 10) y Heiiuer (hasta 15, con 4 horas de tutoría personal al mes). Avanzas de A1 a B2 y presentas el examen de cada nivel cuando completes sus horas; el certificado del nivel se expide al aprobarlo. Inicio de clases: 12 de enero de 2027. Programas registrados ante la Secretaría de Educación de Bucaramanga.</p><p>¿Te gustaría conocer sobre…?</p><i>Botones: Conoce precios · Conoce horarios · Asesoría personalizada</i></div>
<div class="msg"><b>1.2 · Info de precios</b><p>Estos son los precios de lanzamiento para quien firma hasta el 31 de diciembre. Tú eliges entre dos tarifas:</p><p>Contrato a 12 meses (mensual): Explorer $299.000 · Dreamer $439.000 · Heiiuer $649.000.<br>Sin permanencia (mensual, te retiras cuando quieras): Explorer $433.550 · Dreamer $636.550 · Heiiuer $941.050.<br>Anual de contado (pagas 10 meses y recibes 12): $2.990.000 · $4.390.000 · $6.490.000.</p><p>Los precios se conservan los 12 meses del contrato. No incluyen los libros ni el material de trabajo. Formas de pago: transferencia a las cuentas de la academia o crédito educativo con las entidades aliadas. Desde el 1 de enero rigen precios nuevos.</p><p>¿Te gustaría saber más sobre…?</p><i>Botones: Nuestros programas · Nuestros horarios y modalidades · Asesoría personalizada</i></div>
<div class="msg"><b>1.3 · Info de horarios y modalidades</b><p>Las sesiones son presenciales, en nuestra sede en Bucaramanga, y duran 2 horas: de lunes a viernes de 8:00 a 12:00 y de 2:00 a 8:30 p. m., y los sábados de 8:00 a 12:00. Cada semana reservas las sesiones de tu plan en los horarios que te sirvan (máximo 2 al día; 3 en Heiiuer). Inicio de clases: 12 de enero de 2027.</p><p>¿Te gustaría saber más sobre…?</p><i>Botones: Nuestros programas · Nuestros precios · Asesoría personalizada</i></div>
<div class="msg"><b>1.4 · Quiero inscribirme</b><p>¡Increíble! Decidirte es el paso que más cuesta, y ya lo diste. Desde aquí te acompañamos. ¿Cómo seguimos?</p><i>Botones: Matricularme con un asesor · Quiero información de pago</i><p>Si toca “información de pago”, antes de Q: La matrícula se formaliza en la sede: firmas el contrato y haces el primer pago por transferencia a las cuentas de la academia o con crédito educativo de las entidades aliadas. Un asesor te acompaña en todo el proceso. Antes, dos preguntas rápidas:</p></div>
<div class="msg"><b>1.5 · Tengo otras preguntas</b><p>Claro, escríbeme tu pregunta y te respondo.</p><p>El bot responde solo con la información de las piezas oficiales (página de venta, condiciones, este documento). Si no la tiene: Esa pregunta te la responde mejor un asesor. Siempre cierra así: Si quieres, un asesor te lo explica con calma. ¿Hablamos?</p><i>Botones: Hablar con un asesor · Volver al menú principal</i></div>
<div class="msg"><b>Q · El bot perfila</b><p>Para que el asesor te atienda como mereces, cuéntame en un solo mensaje:<br>1. ¿Para quién es el inglés? (para ti, para tu hijo o hija, para tu equipo de trabajo)<br>2. ¿Para qué quieres aprenderlo? (trabajo, viaje, estudio, un reto personal)</p><i>Respuesta libre. Con la respuesta, el bot pasa a C.</i></div>
<div class="msg"><b>C · Modo de contacto y cita</b><p>¡Gracias! Ahora dime cómo prefieres que te contacte el asesor, y el día y la hora que te sirvan:</p><i>Botones: Continuar por chat · Agendar una videollamada · Agendar llamada telefónica · Agendar cita en la sede</i><p>Segundo intento (si no elige o no responde): Para no dejarlo en el aire, te propongo dos opciones: (los dos espacios libres más próximos). ¿Cuál te sirve?</p><p>Cierre agendado: Listo, quedaste agendado para el (día) a las (hora) por (medio). El asesor te contacta a esa hora. Si es cita en la sede, aquí sí va la dirección: Cra. 27 # 48-49, barrio Sotomayor, Bucaramanga.</p><p>No agendó: Perfecto, un asesor te escribe hoy mismo por aquí. (y el lead pasa a la asesora con la nota “no agendó”)</p></div>
<div class="msg"><b>Empujón a los 30 minutos (regla 6)</b><p>¿Sigues ahí? Si prefieres, un asesor te resuelve todo en una llamada corta. Escríbeme “asesor” y lo agendamos.</p><i>Un solo envío. Si no responde, al final del día pasa a la asesora como lead frío.</i></div>
</div>
<footer>{PIE}</footer>
</body></html>'''

io.open(OUT, 'w', encoding='utf-8', newline='').write(HTML)
print('OK', OUT)
