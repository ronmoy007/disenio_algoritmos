"""Clase 25 · Jueves 3 de diciembre de 2026 · Aula. Parte 2:
Noticia tech: la semana del «¿se rompió el cifrado de internet?» (papers de Anthropic sobre retículas, el grupo
independiente de criptógrafos CIRG, el aviso del gobierno de EUA, el compromiso de 8 empresas, el post del CEO de
Cloudflare y la caída de Bitcoin), con la terminología necesaria.
Algoritmos famosos fáciles de programar: Dijkstra (voraz) y la mochila (voraz vs programación dinámica).
Sin «Vistazo al mundo laboral» por decisión del profesor.

    python3 herramientas/clase_25_parte_2.py sesiones/12_03 [carpeta_notas]
"""
import json
import sys
from pathlib import Path

from lxml import etree
from pptx.oxml.ns import qn

sys.path.insert(0, str(Path(__file__).parent))
from presentaciones import *  # noqa: E402,F403

carpeta = Path(sys.argv[1])
carpeta.mkdir(parents=True, exist_ok=True)
carpeta_notas = Path(sys.argv[2]) if len(sys.argv) > 2 else carpeta


# ---------------------------------------------------------------- utilidades
def alto_linea(tam):
    return tam * 1.13 / 72


def tam_para(fuente, w, maximo=16):
    lineas = fuente.rstrip("\n").split("\n")
    caracteres = max(len(x) for x in lineas) + len(str(len(lineas))) + 2
    return min(maximo, round((w - 0.4) * 72 / (0.602 * caracteres) * 2) / 2)


def bloque(formas, x, y, w, fuente, tam, etiqueta="Python"):
    n = len(fuente.rstrip("\n").split("\n"))
    h = n * alto_linea(tam) + (0.42 if etiqueta else 0.18) + 0.22
    _, y0 = codigo(formas, x, y, w, h, fuente, tam, etiqueta)
    return y0, h


def alfa(forma, valor):
    clr = forma.fill._xPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
    a = etree.SubElement(clr, qn("a:alpha"))
    a.set("val", str(int(valor * 1000)))


def celda(formas, x, y, w, h, contenido, tam=13, color=TEXTO, relleno=BLANCO, negritas=False, mono=False):
    caja_texto(formas, x, y, w, h, contenido, tam, color, relleno, BORDE, negritas, redondeo=0,
               fuente=MONO if mono else SANS)


def encabezados(formas, x, y, columnas, alto=0.4, tam=12):
    for t, w in columnas:
        caja_texto(formas, x, y, w, alto, t, tam, BLANCO, MARINO, None, True, redondeo=0)
        x += w


def clic_tarjeta(l, x, y, w, h, titulo, cuerpo, relleno=FONDO, borde=BORDE, color_titulo=AZUL, tam=13.5,
                 etiqueta=None):
    g = m.grupo(l)
    tarjeta(g.shapes, x, y, w, h, titulo, cuerpo, relleno, borde, color_titulo, tam_titulo=15, tam=tam,
            etiqueta=etiqueta)
    m.clic(l, g)
    return g


def fuente_(l, contenido):
    """Pie de lámina con las fuentes."""
    texto(l.shapes, 0.55, 7.05, 11.5, 0.2, contenido, 9, GRIS)


m = Mazo()
m.gifs = []

# =====================================================================================
# Portada
l = m.oscura(notas=(
    "Dos partes: la noticia de la semana (¿se rompió el cifrado de internet?) y dos algoritmos famosos que se "
    "programan en unas cuantas líneas: Dijkstra y la mochila. Hoy no hay vistazo al mundo laboral."))
texto(l.shapes, 0.8, 2.0, 7.0, 1.4, "¿Se rompió el\ncifrado de internet?", 40, BLANCO, True)
texto(l.shapes, 0.8, 3.55, 7.0, 0.5, "Y dos algoritmos famosos: Dijkstra y la mochila", 16, "CBD5E1")
texto(l.shapes, 0.8, 4.45, 7.0, 0.3, "Clase 25 · Jueves 3 de diciembre de 2026 · Aula", 16, GRIS)
agenda = [("1", "Noticia tech", "una semana de pánico"), ("2", "Cifrar y romper", "RSA, cuántica, retículas"),
          ("3", "¿Truco publicitario?", "Cloudflare y la IA"), ("4", "Dijkstra", "la ruta más corta"),
          ("5", "La mochila", "voraz vs dinámica"), ("6", "Para llevar", "")]
for i, (a, quien, idea) in enumerate(agenda):
    y = 1.35 + i * 0.78
    caja(l.shapes, 8.05, y, 4.75, 0.64, PIZARRA, None, 0.08)
    caja(l.shapes, 8.05, y, 0.09, 0.64, ACENTOS[i], None, 0)
    texto(l.shapes, 8.3, y + 0.2, 0.45, 0.25, a, 12, ACENTOS[i], True)
    texto(l.shapes, 8.75, y + 0.2, 2.3, 0.25, quien, 12.5, BLANCO, True)
    texto(l.shapes, 10.95, y + 0.23, 1.75, 0.2, idea, 10, GRIS, alinear="r")

# =====================================================================================
# NOTICIA 1 · Los titulares
l = m.lamina("Noticia tech: ¿se rompió el cifrado de internet?",
             "Tres titulares de los últimos 4 días. ¿Qué pasó de verdad?", notas=(
    "Leer los tres titulares y preguntar al grupo: ¿alguien vio algo de esto? ¿Qué creen que pasó? Ojo: los "
    "titulares son ciertos, pero cada uno cuenta una parte. Fuentes: Washington Post (30 nov), Cryptobriefing / "
    "Gizmodo (2 dic), CNBC (3 dic)."))
titulares = [("30 NOV · THE WASHINGTON POST", "Anthropic dice que encontró una forma teórica de romper el cifrado "
              "que protege internet", BLANCO),
             ("2 DIC · REDES SOCIALES", "El CEO de Cloudflare: «asuman que todo lo que usa RSA o curvas elípticas "
              "está afectado»", AMBAR_CL),
             ("3 DIC · CNBC", "Bitcoin cae 13 % por miedo a la seguridad cuántica", ROJO_CL)]
for i, (e, t, f) in enumerate(titulares):
    g = m.grupo(l)
    caja(g.shapes, 0.55, 1.6 + i * 1.5, 12.2, 1.3, f, BORDE)
    texto(g.shapes, 0.85, 1.75 + i * 1.5, 11.6, 0.25, e, 11, TENUE, True)
    texto(g.shapes, 0.85, 2.05 + i * 1.5, 11.6, 0.7, t, 22, MARINO, True)
    m.clic(l, g)
fuente_(l, "Fuentes: washingtonpost.com (30 nov 2026) · cryptobriefing.com, gizmodo.com (2 dic 2026) · cnbc.com "
        "(3 dic 2026)")

# NOTICIA 2 · ¿Qué es cifrar? (el candado)
l = m.lamina("Primero: ¿qué es cifrar?", "Convertir un mensaje en algo que sólo puede leer quien tiene la llave",
             notas=(
    "Analogía del candado: la llave pública es un candado abierto que repartes a todo el mundo; cualquiera puede "
    "cerrar una caja con él, pero sólo tú tienes la llave que lo abre (la llave privada). Así funciona el candadito "
    "del navegador (HTTPS): el navegador y el banco acuerdan una clave secreta sin que nadie en medio la vea. La "
    "firma digital es al revés: sólo tú puedes firmar, pero cualquiera puede comprobar que fuiste tú. Bitcoin usa "
    "firmas para que sólo el dueño pueda gastar sus monedas."))
tarjeta(l.shapes, 0.55, 1.55, 3.9, 2.6, "🔓 Llave pública", "Un **candado abierto** que repartes a todos. "
        "Cualquiera puede cerrar una caja con él.", AZUL_CL, "93C5FD", AZUL_OSC, 16, 14)
tarjeta(l.shapes, 4.7, 1.55, 3.9, 2.6, "🔑 Llave privada", "La **única llave** que abre ese candado. Sólo la "
        "tienes tú.", VERDE_CL, "86EFAC", VERDE, 16, 14)
tarjeta(l.shapes, 8.85, 1.55, 3.9, 2.6, "✍️ Firma digital", "Al revés: sólo tú puedes **firmar**, pero cualquiera "
        "puede **comprobar** que fuiste tú.", MORADO_CL, "C4B5FD", MORADO, 16, 14)
g = m.grupo(l)
texto(g.shapes, 0.55, 4.45, 12.2, 0.3, "¿Dónde lo usas todos los días?", 15, AZUL, True)
usos = [("🔒", "El candado del navegador", "HTTPS: tu banco, tu correo, tus redes"),
        ("💬", "WhatsApp", "nadie en medio puede leer tus mensajes"),
        ("₿", "Bitcoin", "una firma prueba que las monedas son tuyas")]
for i, (ic, t, c) in enumerate(usos):
    x = 0.55 + i * 4.15
    caja(g.shapes, x, 4.85, 3.95, 1.5, FONDO, BORDE)
    texto(g.shapes, x + 0.2, 4.98, 0.6, 0.5, ic, 24, MARINO)
    texto(g.shapes, x + 0.85, 5.02, 3.0, 0.3, t, 14, MARINO, True)
    texto(g.shapes, x + 0.85, 5.4, 3.0, 0.8, c, 12.5, TEXTO)
m.clic(l, g)

# NOTICIA 3 · Problemas de una sola vía: RSA y curvas elípticas
l = m.lamina("¿Por qué no se puede abrir el candado sin la llave?",
             "Porque se apoya en problemas «de una sola vía»: fáciles de ida, muy difíciles de regreso", notas=(
    "Recordar la Clase 23: verificar es fácil, resolver es difícil. RSA (1977, por sus inventores Rivest, Shamir y "
    "Adleman) se basa en que multiplicar dos primos es fácil, pero encontrarlos a partir del resultado es "
    "dificilísimo cuando el número tiene cientos de dígitos (RSA-2048 usa números de 617 dígitos). Las curvas "
    "elípticas se basan en otro problema de una sola vía: dar n «saltos» sobre una curva es fácil; saber cuántos "
    "saltos se dieron viendo sólo dónde terminaste es dificilísimo. Tienen la ventaja de usar llaves más cortas; "
    "Bitcoin y la mayoría de los sitios web las usan."))
tarjeta(l.shapes, 0.55, 1.6, 6.0, 1.0, "RSA (1977)", "Las siglas de sus tres inventores: Rivest, Shamir y Adleman.",
        FONDO, BORDE, AZUL, 16, 13)
texto(l.shapes, 0.75, 2.85, 5.6, 0.4, "Ida (fácil): multiplicar dos primos", 14, VERDE, True)
texto(l.shapes, 0.75, 3.25, 5.6, 0.5, "61 × 53 = 3233", 26, MARINO, True, fuente=MONO)
g = m.grupo(l)
texto(g.shapes, 0.75, 4.0, 5.6, 0.4, "Regreso (difícil): ¿qué primos dan 3233?", 14, ROJO, True)
texto(g.shapes, 0.75, 4.4, 5.6, 0.5, "3233 = ¿? × ¿?", 26, MARINO, True, fuente=MONO)
texto(g.shapes, 0.75, 5.1, 5.6, 1.2, "Con 4 dígitos se puede probar a mano. RSA usa números de **617 dígitos**: "
      "todas las computadoras del mundo juntas no terminarían.", 13.5, TEXTO)
m.clic(l, g)
g = m.grupo(l)
tarjeta(g.shapes, 6.85, 1.6, 5.9, 4.75, "Curvas elípticas (1985)",
        "Otro problema de una sola vía, sobre una curva:\n\n• **Ida (fácil):** dar 1,000 «saltos» sobre la curva "
        "desde un punto inicial.\n• **Regreso (difícil):** viendo sólo dónde terminaste, adivinar cuántos saltos "
        "diste.\n\nUsan llaves más cortas que RSA. Las usan **Bitcoin** y la mayoría de los sitios web.",
        MORADO_CL, "C4B5FD", MORADO, 16, 13.5)
m.clic(l, g)

# NOTICIA 3b · Curvas elípticas: la idea gráfica (4 saltos sobre la curva de Bitcoin)
l = m.lamina("Curvas elípticas: la idea gráfica", "Bitcoin usa la curva y² = x³ + 7. Cada «salto» se calcula "
             "trazando una recta", notas=(
    "La curva y² = x³ + 7 (la de Bitcoin). Un salto: desde el punto donde estás se traza una recta (en el primer "
    "salto, la que sólo toca la curva en P, la tangente; después, la que pasa por el punto actual y por P), se ve "
    "dónde vuelve a cortar la curva y se refleja hacia el otro lado (se le cambia el signo a y). Así se va de P a "
    "2P, 3P y 4P. Fíjense cómo los saltos brincan de un lado a otro sin un orden aparente: dar n saltos es fácil, "
    "pero viendo sólo el punto final no se puede saber cuántos se dieron. En la computadora se usan números "
    "enteros con un primo de 78 dígitos, y ahí es imposible."))
import math as _m  # noqa: E402

RANGO = ((-2.4, 3.8), (-7.8, 7.8))
CAJA = (0.75, 1.65, 7.2, 4.7)


def a_lamina(x, y):
    (x0, y0, w, h), ((ax, bx), (ay, by)) = CAJA, RANGO
    return x0 + (x - ax) / (bx - ax) * w, y0 + (by - y) / (by - ay) * h


caja(l.shapes, 0.55, 1.5, 7.6, 5.0, FONDO, BORDE)
ox, oy = a_lamina(0, 0)
flecha(l.shapes, 0.75, oy, 7.95, oy, GRIS, 1, punta=False)
flecha(l.shapes, ox, 1.65, ox, 6.35, GRIS, 1, punta=False)
raiz = -(7 ** (1 / 3))
x_max = (7.6 ** 2 - 7) ** (1 / 3)
xs = [raiz + (x_max - raiz) * (k / 150) ** 2 for k in range(151)]
camino = ([a_lamina(x, _m.sqrt(max(0.0, x ** 3 + 7))) for x in reversed(xs)]
          + [a_lamina(x, -_m.sqrt(max(0.0, x ** 3 + 7))) for x in xs[1:]])
emu = [(int(Inches(x)), int(Inches(y))) for x, y in camino]
fb = l.shapes.build_freeform(emu[0][0], emu[0][1], scale=1.0)
fb.add_line_segments(emu[1:], close=False)
s = fb.convert_to_shape()
s.fill.background(); s.line.color.rgb = rgb(AZUL); s.line.width = Pt(3)
texto(l.shapes, 0.75, 1.6, 2.5, 0.3, "y² = x³ + 7", 15, AZUL, True, fuente=MONO)


def sumar(p1, p2):
    (x1, y1), (x2, y2) = p1, p2
    pend = 3 * x1 * x1 / (2 * y1) if p1 == p2 else (y2 - y1) / (x2 - x1)
    x3 = pend * pend - x1 - x2
    return (x3, pend * (x1 - x3) - y1), pend


P = (-1.15, _m.sqrt((-1.15) ** 3 + 7))
SALTOS = [P]
for _ in range(3):
    SALTOS.append(sumar(SALTOS[-1], P)[0])
ETIQUETAS = ["P", "2P", "3P", "4P"]
DESPL = [(-0.55, -0.4), (0.15, -0.1), (0.15, -0.4), (0.15, 0.05)]


def marca(formas, k):
    px, py = a_lamina(*SALTOS[k])
    c = formas.add_shape(MSO_SHAPE.OVAL, Inches(px - 0.1), Inches(py - 0.1), Inches(0.2), Inches(0.2))
    c.fill.solid(); c.fill.fore_color.rgb = rgb(MORADO); c.line.fill.background()
    dx, dy = DESPL[k]
    caja_texto(formas, px + dx, py + dy, 0.45, 0.32, ETIQUETAS[k], 13, BLANCO, MORADO, None, True, redondeo=0.12)


marca(l.shapes, 0)
for k in range(1, 4):
    g = m.grupo(l)
    origen = SALTOS[k - 1]
    nuevo, pend = sumar(origen, P)
    reflejo = (nuevo[0], -nuevo[1])
    # La recta: de un extremo a otro, pasando por el punto actual (y por P) hasta el tercer corte
    xs_r = [origen[0], P[0], reflejo[0]]
    xa, xb = min(xs_r) - 0.35, max(xs_r) + 0.35
    ra, rb = a_lamina(xa, origen[1] + pend * (xa - origen[0])), a_lamina(xb, origen[1] + pend * (xb - origen[0]))
    flecha(g.shapes, ra[0], ra[1], rb[0], rb[1], AMBAR, 1.75, punta=False)
    c1, c2 = a_lamina(*reflejo), a_lamina(*nuevo)
    flecha(g.shapes, c1[0], c1[1], c2[0], c2[1], VERDE, 2, punteada=True)
    marca(g.shapes, k)
    m.clic(l, g)

tarjeta(l.shapes, 8.35, 1.5, 4.4, 2.85, "¿Cómo se da un salto?",
        "1. Se traza una **recta** (ámbar): en el primer salto, la que sólo toca la curva en **P**; después, la que "
        "pasa por el punto actual y por **P**.\n2. Donde la recta **vuelve a cortar** la curva…\n3. …se **refleja** al "
        "otro lado (verde). Ése es el siguiente punto.", MORADO_CL, "C4B5FD", MORADO, 16, 13)
clic_tarjeta(l, 8.35, 4.55, 4.4, 1.95, "Fíjate", "Los saltos brincan de un lado a otro **sin orden aparente**.",
             AMBAR_CL, "FCD34D", AMBAR, 13.5)
g = m.grupo(l)
caja_texto(g.shapes, 0.55, 6.6, 12.2, 0.42, "Dar 4 saltos es fácil. Viendo sólo el punto final, ¿cuántos "
           "saltos diste? Con un primo de 78 dígitos (Bitcoin), nadie lo sabe.", 13, BLANCO, MARINO, None)
m.clic(l, g)

# NOTICIA 4 · La amenaza: computadoras cuánticas
l = m.lamina("La amenaza que todos conocían: la computadora cuántica",
             "No es una computadora más rápida: calcula de otra forma", notas=(
    "Un bit vale 0 o 1. Un qubit (bit cuántico) puede estar en una mezcla de 0 y 1 a la vez, y varios qubits "
    "pueden explorar muchas posibilidades juntas. En 1994 Peter Shor (matemático estadounidense) publicó un "
    "algoritmo que, en una computadora cuántica grande, factoriza en tiempo polinomial: rompería RSA y también las "
    "curvas elípticas. Hoy no existe una computadora cuántica tan grande; algunos expertos dicen que "
    "podría haberla desde 2029. El riesgo actual es «guarda ahora, descifra después»: alguien puede "
    "guardar hoy mensajes cifrados y abrirlos cuando exista la máquina."))
tarjeta(l.shapes, 0.55, 1.6, 3.9, 2.2, "Bit", "Vale **0** o **1**. Una computadora normal revisa una posibilidad a "
        "la vez.", FONDO, BORDE, AZUL, 16, 14)
tarjeta(l.shapes, 4.7, 1.6, 3.9, 2.2, "Qubit (bit cuántico)", "Puede estar en una **mezcla de 0 y 1**. Muchos "
        "qubits juntos exploran muchas posibilidades a la vez.", MORADO_CL, "C4B5FD", MORADO, 16, 14)
g = m.grupo(l)
tarjeta(g.shapes, 8.85, 1.6, 3.9, 2.2, "Algoritmo de Shor (1994)", "Peter Shor (matemático estadounidense): con una "
        "computadora cuántica grande, **factorizar se vuelve fácil**.", ROJO_CL, "FCA5A5", ROJO, 16, 14)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 4.1, 12.2, 2.4, MARINO, None, 0.08)
texto(g.shapes, 0.85, 4.3, 11.6, 0.4, "Lo que se sabe desde hace 30 años", 16, "FBBF24", True)
texto(g.shapes, 0.85, 4.8, 11.6, 1.6, "• Shor rompería **RSA y curvas elípticas**… si existiera una computadora "
      "cuántica muy grande.\n• **Hoy no existe.** Algunos expertos dicen que podría haberla desde 2029.\n• El riesgo "
      "de hoy: **«guarda ahora, descifra después»**. Alguien guarda tus mensajes cifrados y los abre en 10 años.",
      14, "E2E8F0", color_codigo="93C5FD", interlineado=1.15)
m.clic(l, g)

# NOTICIA 5 · Cuántica vs post-cuántica
l = m.lamina("Ojo con las palabras: cuántica ≠ post-cuántica",
             "Muchas noticias las confunden. Esta semana se habló de la post-cuántica", notas=(
    "Criptografía post-cuántica (PQC): matemáticas nuevas que corren en computadoras normales y que, hasta donde se "
    "sabe, ni una computadora cuántica puede romper. El NIST (Instituto Nacional de Estándares y Tecnología de EUA, "
    "el que decide qué algoritmos son oficiales) publicó en agosto de 2024 los estándares ML-KEM (para acordar "
    "claves) y ML-DSA (para firmar); los dos se basan en retículas. Criptografía cuántica: usa la física (por "
    "ejemplo, fotones por fibra óptica) y necesita equipo especial; no es de la que se habla esta semana. "
    "El nombre: «post» = «para después» de que existan las computadoras cuánticas (desde que Peter Shor mostró en "
    "1994 que romperían RSA). Se le atribuye a Daniel J. Bernstein (criptógrafo estadounidense) a mediados de los "
    "2000; lo fijaron el congreso PQCrypto (2006) y el libro Post-Quantum Cryptography (2009). Por eso algunos "
    "prefieren «resistente a cuánticas» (quantum-resistant o quantum-safe)."))
tarjeta(l.shapes, 0.55, 1.6, 6.0, 3.0, "Criptografía POST-cuántica",
        "• **Matemáticas nuevas** que corren en tu computadora y tu celular de siempre.\n• Diseñada para que **ni una "
        "computadora cuántica** la rompa.\n• Estándares oficiales de 2024: **ML-KEM** (acordar claves) y **ML-DSA** "
        "(firmar).\n• Las dos se basan en **retículas** (siguiente lámina).", VERDE_CL, "86EFAC", VERDE, 18, 14)
tarjeta(l.shapes, 6.75, 1.6, 6.0, 3.0, "Criptografía cuántica",
        "• Usa la **física**: por ejemplo, partículas de luz (fotones) por fibra óptica.\n• Necesita **equipo "
        "especial**.\n• **No** es de la que se habla esta semana.", FONDO, BORDE, TENUE, 18, 14)
texto(l.shapes, 0.55, 4.75, 12.2, 0.6, "**¿Por qué «post»?** Quiere decir «para **después** de que existan las "
      "computadoras cuánticas»: se **defiende** de ellas, no las usa. Como un edificio **antisísmico**: no usa "
      "sismos, los resiste. (Nombre popularizado por Daniel J. Bernstein, criptógrafo, hacia 2006.)", 14, MARINO,
      interlineado=1.1)
g = m.grupo(l)
caja_texto(g.shapes, 0.55, 5.5, 12.2, 1.0, "La migración que se pide: cambiar RSA y curvas elípticas por "
           "criptografía **post-cuántica** (ML-KEM y ML-DSA).", 16, AZUL_OSC, AZUL_CL, None)
m.clic(l, g)
fuente_(l, "NIST: estándares FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), agosto de 2024. NIST = Instituto Nacional de "
        "Estándares y Tecnología de EUA.")

# NOTICIA 6 · ¿Qué es una retícula?
l = m.lamina("¿Qué es una retícula?", "Puntos acomodados en una cuadrícula (que puede estar inclinada)", notas=(
    "Una retícula es un conjunto de puntos que se repite como una cuadrícula. El problema difícil: te dan un punto "
    "que NO está en la retícula (el punto con «ruido») y tienes que encontrar el punto de la retícula más cercano. "
    "En 2 dimensiones se ve a simple vista. ML-KEM trabaja con cientos de dimensiones, y ahí nadie sabe resolverlo "
    "rápido, ni con computadora cuántica. Ése es el problema que atacó Anthropic."))
import math  # noqa: E402
base1, base2 = (0.95, 0.2), (0.35, 0.8)
cx0, cy0 = 3.3, 4.3
puntos = []
for a in range(-3, 4):
    for b in range(-3, 4):
        x = cx0 + a * base1[0] + b * base2[0]
        y = cy0 - (a * base1[1] + b * base2[1])
        if 0.7 < x < 6.2 and 1.7 < y < 6.8:
            puntos.append((x, y))
for x, y in puntos:
    s = l.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x - 0.06), Inches(y - 0.06), Inches(0.12), Inches(0.12))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(AZUL); s.line.fill.background()
g = m.grupo(l)
rx, ry = 3.95, 3.45
s = g.shapes.add_shape(MSO_SHAPE.OVAL, Inches(rx - 0.1), Inches(ry - 0.1), Inches(0.2), Inches(0.2))
s.fill.solid(); s.fill.fore_color.rgb = rgb(ROJO); s.line.fill.background()
texto(g.shapes, rx + 0.15, ry - 0.42, 2.0, 0.3, "punto con «ruido»", 12, ROJO, True)
m.clic(l, g)
g = m.grupo(l)
cerca = min(puntos, key=lambda p: math.hypot(p[0] - rx, p[1] - ry))
flecha(g.shapes, rx, ry, cerca[0], cerca[1], VERDE, 2.5)
s = g.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cerca[0] - 0.13), Inches(cerca[1] - 0.13), Inches(0.26), Inches(0.26))
s.fill.background(); s.line.color.rgb = rgb(VERDE); s.line.width = Pt(2.5)
m.clic(l, g)
tarjeta(l.shapes, 6.75, 1.6, 6.0, 2.0, "El problema difícil", "Te dan un punto que **no** está en la retícula (con "
        "«ruido»). ¿Cuál es el punto de la retícula **más cercano**?", FONDO, BORDE, AZUL, 16, 14)
clic_tarjeta(l, 6.75, 3.8, 6.0, 1.3, "En 2 dimensiones", "Se ve a simple vista (la flecha verde).", VERDE_CL,
             "86EFAC", VERDE, 14)
clic_tarjeta(l, 6.75, 5.3, 6.0, 1.3, "En cientos de dimensiones", "Nadie sabe resolverlo rápido, **ni con "
             "computadora cuántica**. En eso se basa ML-KEM.", ROJO_CL, "FCA5A5", ROJO, 14)

# NOTICIA 7 · Los involucrados
l = m.lamina("Los involucrados", "Quién es quién en esta historia", notas=(
    "Anthropic: empresa de inteligencia artificial que hace a Claude (con el que se hizo la plataforma del curso). "
    "CIRG (Cryptography Incident Review Group): 21 criptógrafos independientes, entre ellos Vinod Vaikuntanathan "
    "(profesor del MIT) y Chris Peikert; se anunció el 29 de noviembre para revisar descubrimientos como éste. "
    "Gobierno de EUA: NSA (Agencia de Seguridad Nacional), CISA (Agencia de Ciberseguridad) y ONCD (Oficina del "
    "Director Nacional de Ciberseguridad). Cloudflare: empresa por la que pasa el tráfico de alrededor de 1 de cada "
    "5 sitios web (según la propia Cloudflare); su CEO (director general) es Matthew Prince."))
involucrados = [("Anthropic", "Empresa de IA que hace a **Claude**. Publicó 4 artículos sobre retículas.", AZUL_CL,
                 AZUL_OSC),
                ("CIRG", "21 **criptógrafos independientes** de universidades y empresas. Revisaron los "
                 "artículos.", VERDE_CL, VERDE),
                ("NSA · CISA · ONCD", "Agencias de **seguridad del gobierno de EUA**.", AMBAR_CL, AMBAR),
                ("NIST", "El instituto de EUA que decide qué algoritmos son **estándares oficiales**.", FONDO, AZUL),
                ("Cloudflare", "Por su red pasa ~**1 de cada 5 sitios web**. Su CEO (director): **Matthew Prince**.",
                 ROJO_CL, ROJO),
                ("Bitcoin", "Moneda digital. Sus firmas usan **curvas elípticas**.", MORADO_CL, MORADO)]
for i, (t, c, f, col) in enumerate(involucrados):
    x = 0.55 + (i % 3) * 4.15
    y = 1.6 + (i // 3) * 2.55
    g = m.grupo(l)
    tarjeta(g.shapes, x, y, 3.95, 2.3, t, c, f, None, col, 18, 14)
    m.clic(l, g)

# NOTICIA 7b · ¿Qué es Cloudflare?
l = m.lamina("¿Qué hace Cloudflare y por qué importa tanto?", "Una empresa que casi nadie ve, pero por la que pasa "
             "buena parte de internet", notas=(
    "Cloudflare se pone «en medio» entre tu navegador y el servidor de muchos sitios: guarda copias de las páginas "
    "en centros de datos de todo el mundo (para que carguen rápido), filtra ataques que mandan millones de visitas "
    "falsas para tumbar un sitio (ataques de negación de servicio, DDoS) y pone el candado (HTTPS): muchas veces el "
    "cifrado entre tu navegador y el sitio lo maneja Cloudflare. También tiene un servicio de DNS público, 1.1.1.1 "
    "(la «agenda» que traduce nombres como google.com a direcciones). Según la propia Cloudflare, alrededor de 1 de "
    "cada 5 sitios web usa su red. Por eso importa: el 18 de noviembre de 2025 una falla suya tumbó por horas X, "
    "ChatGPT, Canva y miles de sitios. Y por eso su opinión sobre cifrado pesa: puede cambiar el cifrado de "
    "millones de sitios a la vez (así activó la post-cuántica en 2022)."))
# El diagrama: tu navegador → Cloudflare → el sitio
caja_texto(l.shapes, 0.55, 1.75, 2.3, 1.0, "💻 Tu navegador", 15, MARINO, FONDO, BORDE, True)
caja_texto(l.shapes, 5.05, 1.6, 3.2, 1.3, "☁️ Cloudflare\n(en medio)", 17, BLANCO, "F38020", None, True)
caja_texto(l.shapes, 10.45, 1.75, 2.3, 1.0, "🖥️ El sitio\n(su servidor)", 15, MARINO, FONDO, BORDE, True)
flecha(l.shapes, 2.9, 2.25, 5.0, 2.25, TEXTO, 2.5)
flecha(l.shapes, 8.3, 2.25, 10.4, 2.25, TEXTO, 2.5)
funciones = [("⚡ Más rápido", "Guarda **copias** de las páginas en centros de datos de todo el mundo, cerca de ti.",
              AZUL_CL, AZUL_OSC),
             ("🛡️ Escudo", "Filtra **ataques** que mandan millones de visitas falsas para tumbar un sitio (DDoS).",
              VERDE_CL, VERDE),
             ("🔒 El candado", "Muchas veces el **cifrado** entre tu navegador y el sitio lo maneja Cloudflare.",
              MORADO_CL, MORADO)]
for i, (t, c, f, col) in enumerate(funciones):
    g = m.grupo(l)
    tarjeta(g.shapes, 0.55 + i * 4.15, 3.15, 3.95, 1.65, t, c, f, None, col, 16, 13.5)
    m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.05, 12.2, 1.45, MARINO, None, 0.08)
texto(g.shapes, 0.85, 5.18, 11.6, 0.35, "Por qué importa", 16, "FBBF24", True)
texto(g.shapes, 0.85, 5.58, 11.6, 0.9, "• ~**1 de cada 5 sitios web** usa su red (según Cloudflare).\n• **18 nov 2025:** "
      "una falla suya tumbó por horas X, ChatGPT y miles de sitios.\n• Puede cambiar el cifrado de **millones de "
      "sitios a la vez**: por eso su opinión sobre cifrado pesa.", 13.5, "E2E8F0", interlineado=1.1)
m.clic(l, g)
fuente_(l, "Fuentes: cloudflare.com · pcworld.com, techrepublic.com (18 nov 2025)")

# NOTICIA 8 · Línea de tiempo
l = m.lamina("Lo que pasó, día por día", "16 de noviembre al 3 de diciembre de 2026", notas=(
    "16 nov: Anthropic comparte sus resultados con varios criptógrafos. Semana del 22: Scott Aaronson (profesor de "
    "computación cuántica de la Universidad de Texas) escribe en su blog que los laboratorios de IA probablemente "
    "tienen «bombas» guardadas; empiezan los rumores, incluido que RSA estaba roto (Elon Musk dijo haberlo oído "
    "«de varias personas»). 29 nov: se anuncia el CIRG. 30 nov: Anthropic publica 4 artículos y el CIRG su "
    "evaluación: no compromete los estándares. 2 dic: NSA, CISA y ONCD dicen que empresas de IA reportaron "
    "descubrimientos que afectan «alguna criptografía en uso», sin decir cuál, y que NO es una amenaza inmediata; "
    "8 empresas firman un comunicado que respalda migrar. Esa noche, el post de Prince. 3 dic: Bitcoin cae."))
eventos = [("16 NOV", "Anthropic comparte sus resultados con varios criptógrafos.", FONDO),
           ("22–29 NOV", "Rumores en redes: «la IA rompió RSA». Nadie había visto los artículos.", AMBAR_CL),
           ("29–30 NOV", "Se anuncia el CIRG. Anthropic publica 4 artículos; el CIRG: **no compromete los "
            "estándares**.", VERDE_CL),
           ("2 DIC", "El gobierno de EUA: empresas de IA reportaron descubrimientos que afectan «alguna "
            "criptografía» (no dice cuál). **No es amenaza inmediata.** 8 empresas firman: «migren ya».", AZUL_CL),
           ("2 DIC · NOCHE", "Matthew Prince (CEO de Cloudflare): «asuman que RSA y curvas elípticas están "
            "afectados».", ROJO_CL),
           ("3 DIC · HOY", "Bitcoin cae 13 %, a su nivel más bajo desde agosto de 2024.", ROJO_CL)]
for i, (f, t, rel) in enumerate(eventos):
    y = 1.5 + i * 0.9
    g = m.grupo(l)
    caja_texto(g.shapes, 0.55, y, 2.0, 0.75, f, 13, BLANCO, MARINO, None, True)
    caja(g.shapes, 2.65, y, 10.1, 0.75, rel, BORDE)
    texto(g.shapes, 2.85, y + 0.08, 9.7, 0.65, t, 13.5, MARINO, ancla="m")
    m.clic(l, g)
fuente_(l, "Fuentes: cirg.org (30 nov) · cointelegraph.com (29 nov) · cybersecuritydive.com, thequantuminsider.com "
        "(2–3 dic) · cnbc.com (3 dic)")

# NOTICIA 9 · Lo que encontró Anthropic
l = m.lamina("Lo que encontró Anthropic, de verdad", "Según el CIRG, el grupo independiente que revisó los artículos",
             notas=(
    "Anthropic, con modelos de Claude que aún no publica, encontró un algoritmo CUÁNTICO para atacar ciertos "
    "problemas de retículas (las de ML-KEM y ML-DSA son de ese tipo). Su tiempo es cuasi-polinomial: crece un poco "
    "más rápido que un polinomio, pero muchísimo más lento que lo exponencial (recordar la Clase 23). Es un avance "
    "teórico real. Pero: necesita una computadora cuántica enorme; para los tamaños que se usan, cuesta muchísimo "
    "más que los ataques que ya se conocían (el CIRG lo llamó «galáctico»), no mejora ningún ataque con "
    "computadoras normales y no dice nada de RSA. Lo irónico: atacó la criptografía que va a reemplazar a RSA, y "
    "aun así el CIRG recomienda seguir la migración."))
tarjeta(l.shapes, 0.55, 1.6, 6.0, 2.4, "✓ Lo que sí es",
        "• Un algoritmo **cuántico** para atacar ciertos problemas de **retículas**.\n• Tiempo **cuasi-polinomial**: "
        "un poco más que un polinomio, mucho menos que exponencial.\n• Un avance **teórico** real.", VERDE_CL,
        "86EFAC", VERDE, 17, 13.5)
g = m.grupo(l)
tarjeta(g.shapes, 6.75, 1.6, 6.0, 2.4, "✗ Lo que no es",
        "• **No** rompe RSA ni nada que se use hoy.\n• **No** mejora los ataques con computadoras normales.\n• "
        "Necesita una computadora cuántica **enorme** que no existe.", ROJO_CL, "FCA5A5", ROJO, 17, 13.5)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 4.3, 12.2, 2.2, MARINO, None, 0.08)
texto(g.shapes, 0.85, 4.5, 11.6, 0.4, "El veredicto del CIRG (30 de noviembre)", 16, "FBBF24", True)
texto(g.shapes, 0.85, 5.0, 11.6, 1.4, "• Para los tamaños que se usan, el ataque cuesta muchísimo más que los ya "
      "conocidos: lo llamaron **«galáctico»**.\n• «Queda muy lejos de comprometer los estándares actuales de "
      "NIST».\n• Recomendación: **seguir** migrando a criptografía post-cuántica, sin retrasarse.", 14, "E2E8F0",
      interlineado=1.15)
m.clic(l, g)
fuente_(l, "Fuente: CIRG, «Initial Assessment of Anthropic's Findings on Lattice Cryptography», cirg.org/statements/1 "
        "(30 nov 2026)")

# NOTICIA 10 · El aviso del gobierno y el compromiso de las 8 empresas
l = m.lamina("El aviso del gobierno y el compromiso de 8 empresas", "2 de diciembre", notas=(
    "La NSA, CISA y ONCD dijeron que empresas estadounidenses de IA les reportaron descubrimientos que afectan la "
    "seguridad de «alguna criptografía en uso»; no dijeron cuál ni de qué empresas. También dijeron que NO es una "
    "amenaza inmediata ni generalizada. La NSA pidió a los sistemas de seguridad nacional pasarse ya a "
    "post-cuántica. El mismo día, 8 empresas firmaron un comunicado que respalda ese llamado. El comunicado no fija "
    "fechas nuevas; las que ya tenían metas (Cloudflare, Google, Microsoft) apuntan a 2029, y una orden ejecutiva "
    "de junio de 2026 pide al gobierno de EUA terminar entre 2030 y 2031. Filippo Valsorda (criptógrafo, "
    "mantenedor de la criptografía de Go) especuló que el aviso podría tratar de curvas elípticas; no está "
    "confirmado."))
tarjeta(l.shapes, 0.55, 1.6, 6.0, 3.0, "El gobierno de EUA (NSA, CISA, ONCD)",
        "• Empresas de IA reportaron descubrimientos que afectan «**alguna** criptografía en uso».\n• **No dicen "
        "cuál** ni de qué empresa.\n• «**No** es una amenaza inmediata ni generalizada».\n• La NSA: pásense a "
        "post-cuántica **ya**.", AMBAR_CL, "FCD34D", AMBAR, 16, 13.5)
g = m.grupo(l)
tarjeta(g.shapes, 6.75, 1.6, 6.0, 3.0, "Las 8 empresas que firmaron",
        "Amazon · Anthropic · Apple · Cloudflare · Google · Microsoft · OpenAI · Oracle\n\nRespaldan el llamado: "
        "«migren a criptografía post-cuántica lo antes posible».", AZUL_CL, "93C5FD", AZUL_OSC, 16, 13.5)
m.clic(l, g)
g = m.grupo(l)
caja_texto(g.shapes, 0.55, 4.9, 12.2, 1.5, "**Ojo:** el comunicado **no fija fechas nuevas**. Las que ya tenían "
           "meta (Cloudflare, Google, Microsoft) apuntaban a **2029**; el gobierno de EUA, a 2030–2031.", 15, MARINO,
           FONDO, BORDE)
m.clic(l, g)
fuente_(l, "Fuentes: cybersecuritydive.com, technology.org, thequantuminsider.com (2–3 dic 2026)")

# NOTICIA 11 · El post de Prince
l = m.lamina("El post que asustó a todos", "Matthew Prince, CEO de Cloudflare · noche del 2 de diciembre", notas=(
    "Prince escribió en X que había que asumir que cualquier sistema que use RSA o curvas elípticas está afectado "
    "por los nuevos descubrimientos, y que era urgente pasarse a estándares post-cuánticos «(quizá sería mejor "
    "llamarlos post-IA)». No dijo quién le informó ni qué se descubrió. No hay ningún artículo, código ni "
    "demostración pública que rompa RSA-2048 o curvas elípticas de 256 bits. Las agencias no mencionan RSA ni "
    "curvas elípticas. Ojo con los titulares: algunos medios cambiaron «afectados» por «comprometidos»."))
caja(l.shapes, 0.55, 1.6, 12.2, 1.9, FONDO, BORDE)
texto(l.shapes, 0.85, 1.75, 11.6, 0.3, "Lo que dijo (en resumen)", 12, TENUE, True)
texto(l.shapes, 0.85, 2.1, 11.6, 1.3, "«Asuman que cualquier sistema que use **RSA** o **curvas elípticas** está "
      "**afectado**. Es urgente pasarse a estándares post-cuánticos (quizá mejor llamarlos **post-IA**)».", 19,
      MARINO, interlineado=1.1)
clic_tarjeta(l, 0.55, 3.8, 6.0, 2.6, "Lo que NO hay",
             "• Ningún artículo, código ni demostración **pública** que rompa RSA o curvas elípticas.\n• Prince no "
             "dijo **quién** le informó ni **qué** se descubrió.\n• El gobierno **no** nombra RSA ni curvas "
             "elípticas.", ROJO_CL, "FCA5A5", ROJO, 13.5)
clic_tarjeta(l, 6.75, 3.8, 6.0, 2.6, "Teléfono descompuesto",
             "• Prince escribió «**afectado**».\n• Algunos titulares lo cambiaron por «**comprometido**» (roto).\n"
             "• Muchos leyeron «**la IA rompió el cifrado**».", AMBAR_CL, "FCD34D", AMBAR, 13.5)
fuente_(l, "Fuentes: gizmodo.com, notebookcheck.net, cryptobriefing.com (2–3 dic 2026)")

# NOTICIA 12 · ¿Truco publicitario?
l = m.lamina("¿Fue un truco publicitario?", "Las pistas a favor y en contra. Tú decide", notas=(
    "A favor: Cloudflare vende Cloudflare One, una plataforma de seguridad para empresas que anuncia como «la "
    "primera con cifrado post-cuántico»; el post fue alarmista y sin evidencia pública; salió el mismo día del "
    "comunicado que Cloudflare firmó. En contra: Cloudflare activó el cifrado post-cuántico GRATIS para todos los "
    "sitios web que protege desde 2022 (hoy más del 65 % del tráfico humano que pasa por su red); el aviso del "
    "gobierno salió por su cuenta y también pide migrar; el CIRG, independiente, recomienda lo mismo; Google y "
    "Microsoft tienen la misma meta. Conclusión razonable: aprovechar la ola para venderse, probablemente sí; "
    "inventar el problema, no hay evidencia."))
tarjeta(l.shapes, 0.55, 1.6, 6.0, 3.6, "🤔 A favor de «truco»",
        "• Cloudflare **vende** una plataforma de seguridad para empresas anunciada como «la primera con cifrado "
        "post-cuántico».\n• El post fue **alarmista** y sin evidencia pública.\n• Salió el **mismo día** del "
        "comunicado que Cloudflare firmó.", AMBAR_CL, "FCD34D", AMBAR, 17, 13.5)
g = m.grupo(l)
tarjeta(g.shapes, 6.75, 1.6, 6.0, 3.6, "🧐 En contra",
        "• Para sitios web, Cloudflare da el cifrado post-cuántico **gratis desde 2022** (hoy, más del 65 % de su "
        "tráfico humano).\n• El **gobierno** y el **CIRG** (independiente) también piden migrar.\n• **Google** y "
        "**Microsoft** tienen la misma meta (2029).", AZUL_CL, "93C5FD", AZUL_OSC, 17, 13.5)
m.clic(l, g)
g = m.grupo(l)
caja_texto(g.shapes, 0.55, 5.5, 12.2, 1.0, "Lo más razonable: **aprovechar la ola** para venderse, probablemente "
           "sí. **Inventar el problema**, no hay evidencia.", 16, BLANCO, MARINO, None)
m.clic(l, g)
fuente_(l, "Fuentes: blog.cloudflare.com (post-quantum-sase, pq-2025, post-quantum-roadmap) · radar.cloudflare.com/"
        "post-quantum")

# NOTICIA 13 · Lo nuevo de esta historia: la IA como criptoanalista
l = m.lamina("Lo verdaderamente nuevo: la IA buscando ataques", "Hasta ahora la amenaza era una máquina que no "
             "existe. Ahora también lo que descubra la IA", notas=(
    "Lo que sí es nuevo de esta semana. Anthropic dice que obtuvo los resultados con modelos de Claude que todavía "
    "no publica, y los acompañó de demostraciones revisadas por computadora en Lean (el mismo tipo de verificación "
    "de la hipótesis de Riemann que vimos en la Clase 23), además de la revisión de 21 criptógrafos. El gobierno "
    "de EUA habla de descubrimientos de empresas de IA. Por eso Prince propuso llamar «post-IA» a los estándares: "
    "la amenaza ya no es sólo la computadora cuántica. El CIRG pidió a los laboratorios de IA compartir sus "
    "hallazgos, incluso lo que intentaron y no funcionó (qué sistemas resistieron), para que la comunidad sepa "
    "qué tan sólidos son. El criptoanálisis es el estudio de cómo romper cifrados."))
ia = [("🤖 Quién lo encontró", "Anthropic dice que usó modelos de **Claude que aún no publica**.", AZUL_CL, AZUL_OSC),
      ("✅ Cómo se comprobó", "Demostraciones **revisadas por computadora** (en Lean, como la de Riemann de la Clase "
       "23) y la revisión de **21 criptógrafos**.", VERDE_CL, VERDE),
      ("⚠️ Por qué preocupa", "La IA puede encontrar ataques **nuevos**: por eso Prince propuso decir «**post-IA**» en "
       "vez de post-cuántica.", AMBAR_CL, AMBAR)]
for i, (t, c, f, col) in enumerate(ia):
    g = m.grupo(l)
    tarjeta(g.shapes, 0.55 + i * 4.15, 1.6, 3.95, 3.0, t, c, f, None, col, 17, 14)
    m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 4.9, 12.2, 1.6, MARINO, None, 0.08)
texto(g.shapes, 0.85, 5.05, 11.6, 0.35, "Lo que pidieron los criptógrafos (CIRG)", 16, "FBBF24", True)
texto(g.shapes, 0.85, 5.5, 11.6, 0.9, "Que los laboratorios de IA **compartan** lo que encuentren, incluso lo que "
      "intentaron y **no** funcionó: saber qué cifrados **resistieron** también es información valiosa.", 14,
      "E2E8F0")
m.clic(l, g)
fuente_(l, "Fuentes: cirg.org/statements/1 (30 nov 2026) · coindesk.com, datacamp.com (30 nov–1 dic 2026)")

# NOTICIA 14 · Para llevar de la noticia
l = m.lamina("Lo que nos deja la noticia", "", notas=(
    "Cerrar la noticia: hoy no cambia nada para ellos; la migración a post-cuántica ya iba y la mayoría de los "
    "navegadores ya la usan sin que lo notemos. Lo importante es el hábito: leer la fuente original y preguntarse "
    "quién gana con cada titular."))
deja = [("📄 Lee la fuente", "El artículo y la evaluación del CIRG, no el titular ni el post viral.", AZUL_CL, AZUL_OSC),
        ("🔤 Cuántica ≠ post-cuántica", "Lo que se pide es post-cuántica: matemáticas nuevas en tu computadora de "
         "siempre.", VERDE_CL, VERDE),
        ("📱 Hoy no cambia nada", "Tu navegador ya usa post-cuántica en muchos sitios sin que lo notes.", FONDO,
         TENUE),
        ("💸 ¿Quién gana?", "Con cada titular alarmista, pregúntate quién vende la solución.", AMBAR_CL,
         AMBAR)]
for i, (t, c, f, col) in enumerate(deja):
    x = 0.55 + (i % 2) * 6.2
    y = 1.4 + (i // 2) * 2.7
    g = m.grupo(l)
    tarjeta(g.shapes, x, y, 6.0, 2.45, t, c, f, None, col, 20, 16)
    m.clic(l, g)

# =====================================================================================
# ALGORITMOS
m.separador("ALGORITMOS FAMOSOS", "Voraz vs dinámica", "Dos algoritmos famosos que se programan en unas cuantas "
            "líneas: Dijkstra y la mochila", "4ADE80", notas=(
    "Dos estrategias de diseño (Clase 19): voraz = en cada paso tomar lo que parece mejor ahora y no regresar; "
    "programación dinámica = resolver problemas pequeños, guardarlos en una tabla y reutilizarlos."))

LUGARES = ["Casa", "Metro", "Tienda", "Parque", "FCA"]
POS = {0: (1.15, 4.1), 1: (3.0, 2.3), 2: (3.0, 5.7), 3: (5.25, 5.7), 4: (5.6, 2.9)}
ARISTAS = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 4, 5), (2, 3, 8), (3, 4, 3)]
MAPA = [[0, 4, 1, 0, 0], [4, 0, 2, 0, 5], [1, 2, 0, 8, 0], [0, 0, 8, 0, 3], [0, 5, 0, 3, 0]]
R = 0.45


def dibujar_mapa(formas, desplazar=(0, 0), esc=1.0):
    dx, dy = desplazar
    pos = {k: (dx + x * esc, dy + y * esc) for k, (x, y) in POS.items()}
    for a, b, w in ARISTAS:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        flecha(formas, x1, y1, x2, y2, GRIS, 2.5, punta=False)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        caja_texto(formas, mx - 0.27, my - 0.19, 0.54, 0.38, str(w), 14, AZUL_OSC, BLANCO, "93C5FD", True,
                   redondeo=0.1)
    for k, (x, y) in pos.items():
        estado(formas, x, y, R * esc, LUGARES[k], relleno=FONDO, tam=12)
    return pos


def marcar(formas, pos, k, relleno, borde, etiqueta=None):
    x, y = pos[k]
    s = formas.add_shape(MSO_SHAPE.OVAL, Inches(x - R), Inches(y - R), Inches(2 * R), Inches(2 * R))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(relleno); s.line.color.rgb = rgb(borde); s.line.width = Pt(3)
    s.shadow.inherit = False
    texto(formas, x - R, y - 0.15, 2 * R, 0.3, LUGARES[k], 12, MARINO, True, "c", "m")
    if etiqueta:
        caja_texto(formas, x - 0.4, y + R + 0.03, 0.8, 0.3, etiqueta, 12, BLANCO, VERDE, None, True, redondeo=0.1)


# D1 · El problema
l = m.lamina("La ruta más corta", "¿Cuál es el camino más rápido de Casa a la FCA? (minutos en cada calle)", notas=(
    "Dejar que propongan. La trampa: de Casa al Metro directo son 4 minutos, pero pasando por la Tienda son "
    "1 + 2 = 3. El camino más corto a la FCA es Casa → Tienda → Metro → FCA = 8 minutos. Con 5 lugares se ve a ojo; "
    "con los millones de calles de una ciudad hace falta un algoritmo."))
pos = dibujar_mapa(l.shapes)
tarjeta(l.shapes, 7.1, 1.6, 5.65, 1.6, "La pregunta", "Desde **Casa**, ¿cuánto tardas como mínimo a cada lugar? En "
        "especial a la **FCA**.", FONDO, BORDE, AZUL, 16, 14)
clic_tarjeta(l, 7.1, 3.4, 5.65, 1.4, "La trampa", "Casa → Metro directo: **4** min. Casa → Tienda → Metro: "
             "1 + 2 = **3** min.", AMBAR_CL, "FCD34D", AMBAR)
clic_tarjeta(l, 7.1, 5.0, 5.65, 1.5, "Respuesta", "Casa → Tienda → Metro → FCA = 1 + 2 + 5 = **8** min. Con 5 "
             "lugares se ve a ojo; con una ciudad entera, no.", VERDE_CL, "86EFAC", VERDE)

# D2 · Quién fue Dijkstra
l = m.lamina("El algoritmo de Dijkstra (1956)", "Edsger W. Dijkstra, científico de la computación neerlandés",
             notas=(
    "Dijkstra contó que lo pensó en unos 20 minutos, sentado en la terraza de un café en Ámsterdam con su "
    "prometida, sin lápiz ni papel; lo publicó en 1959. Lo quería para mostrar qué podía hacer una computadora "
    "nueva (ARMAC): la ruta más corta entre ciudades de Países Bajos. Hoy su idea está en la base de las apps de "
    "mapas y de los protocolos con los que los routers de internet eligen por dónde mandar los paquetes (OSPF)."))
tarjeta(l.shapes, 0.55, 1.6, 6.0, 2.3, "La historia", "Lo pensó en **20 minutos**, en un café de Ámsterdam, **sin "
        "lápiz ni papel**. Quería mostrar qué podía hacer una computadora nueva: la ruta más corta entre ciudades de "
        "Países Bajos.", FONDO, BORDE, AZUL, 17, 14)
tarjeta(l.shapes, 0.55, 4.1, 6.0, 2.3, "Dónde está hoy", "• La base de las **apps de mapas**.\n• Los **routers de "
        "internet** lo usan para elegir por dónde mandar los datos.", AZUL_CL, "93C5FD", AZUL_OSC, 17, 14)
g = m.grupo(l)
tarjeta(g.shapes, 6.75, 1.6, 6.0, 4.8, "La idea (estrategia voraz)",
        "En cada vuelta:\n\n**1. Elige** el lugar **no visitado** más cercano a Casa. Su distancia ya es "
        "**definitiva**.\n\n**2. Mejora** a sus vecinos: ¿llegar **pasando por aquí** es más corto que lo que "
        "tenía?\n\nNunca regresa a cambiar una decisión: por eso es **voraz**.", VERDE_CL, "86EFAC", VERDE, 18, 15)
m.clic(l, g)

# D3 · El mapa como lista de listas
l = m.lamina("El mapa en Python: una lista de listas", "`lista_mapa[desde][hasta]` = minutos de la calle (0 = no hay "
             "calle)", notas=(
    "Es la lista de listas de la clase pasada: el primer índice es el lugar de donde sales y el segundo, a donde "
    "llegas. Es simétrica porque las calles van en los dos sentidos. 0 quiere decir que no hay calle directa."))
pos = dibujar_mapa(l.shapes, (-0.35, 0.2), 0.95)
x0, y0, w = 6.5, 1.85, 1.0
celda(l.shapes, x0, y0, 1.1, 0.48, "", relleno=FONDO)
for j, n in enumerate(LUGARES):
    celda(l.shapes, x0 + 1.1 + j * w, y0, w, 0.48, f"{j}\n{n}", 11, BLANCO, MARINO, True)
for i, fila in enumerate(MAPA):
    g = m.grupo(l)
    celda(g.shapes, x0, y0 + 0.48 + i * 0.6, 1.1, 0.6, f"{i} {LUGARES[i]}", 11, BLANCO, MARINO, True)
    for j, v in enumerate(fila):
        celda(g.shapes, x0 + 1.1 + j * w, y0 + 0.48 + i * 0.6, w, 0.6, str(v), 16, AZUL if v else GRIS,
              AZUL_CL if v else BLANCO, bool(v), True)
    m.clic(l, g)
texto(l.shapes, 6.5, 5.6, 6.3, 0.9, "Ejemplo: `lista_mapa[0][2]` = **1** (de Casa a la Tienda). Es la lista de "
      "listas de la clase pasada.", 14, TEXTO)

# D4a · ¿Qué es una vuelta? (y cómo empieza todo)
ESC_V, DESPL_V = 0.9, (-0.3, 0.35)


def ver(v):
    return "∞" if v == 999 else str(v)


def nodo(formas, pos, k, relleno, borde, grosor=3):
    x, y = pos[k]
    r = R * ESC_V
    s = formas.add_shape(MSO_SHAPE.OVAL, Inches(x - r), Inches(y - r), Inches(2 * r), Inches(2 * r))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(relleno); s.line.color.rgb = rgb(borde); s.line.width = Pt(grosor)
    s.shadow.inherit = False
    texto(formas, x - r, y - 0.15, 2 * r, 0.3, LUGARES[k], 11, MARINO, True, "c", "m")


def etiqueta_dist(formas, pos, k, valor, relleno=BLANCO, color=MARINO, borde="CBD5E1"):
    x, y = pos[k]
    caja_texto(formas, x - 0.36, y + R * ESC_V + 0.04, 0.72, 0.32, ver(valor), 14, color, relleno, borde, True,
               redondeo=0.1)


def mapa_con_estado(formas, dist, visitados):
    pos = dibujar_mapa(formas, DESPL_V, ESC_V)
    for k in visitados:
        nodo(formas, pos, k, VERDE_CL, VERDE)
    for k in range(5):
        etiqueta_dist(formas, pos, k, dist[k], VERDE_CL if k in visitados else BLANCO,
                      VERDE if k in visitados else MARINO, VERDE if k in visitados else "CBD5E1")
    return pos


l = m.lamina("Dijkstra paso a paso: ¿qué es una «vuelta»?", "El número debajo de cada lugar: el tiempo más corto "
             "que conocemos hasta ahora para llegar desde Casa", notas=(
    "El número debajo de cada lugar es el tiempo más corto que conocemos HASTA AHORA para llegar desde Casa. Al "
    "principio sólo sabemos que Casa está a 0; de los demás no sabemos nada (∞, en el código 999). Si descubrimos un "
    "camino más corto, el número baja. Una vuelta es una repetición del for vuelta in range(0, n, 1): en cada una "
    "se hacen siempre los mismos dos pasos. Cada vuelta termina un lugar: su número ya no cambia (queda «visitado»). "
    "Como hay 5 lugares, hay 5 vueltas."))
pos = mapa_con_estado(l.shapes, [0, 999, 999, 999, 999], [])
tarjeta(l.shapes, 5.75, 1.5, 7.0, 1.75, "Los números debajo de cada lugar",
        "El tiempo más corto que **conocemos hasta ahora** para llegar desde Casa. Al inicio: Casa **0** (ya estás "
        "ahí) y los demás **∞** (todavía no sé cómo llegar). Si encontramos un camino más corto, el número **baja**.",
        FONDO, BORDE, AZUL, 15, 13)
g = m.grupo(l)
texto(g.shapes, 5.75, 3.45, 7.0, 0.3, "Una vuelta = una repetición de este for", 15, AMBAR, True)
bloque(g.shapes, 5.75, 3.8, 7.0, """for vuelta in range(0, n, 1):
    # Paso 1: elegir el lugar no visitado más cercano
    # Paso 2: mejorar a sus vecinos""", 13, None)
m.clic(l, g)
clic_tarjeta(l, 5.75, 5.05, 7.0, 1.45, "5 lugares → 5 vueltas", "Cada vuelta **termina** un lugar: su número ya no "
             "cambia (queda **visitado**).", VERDE_CL, "86EFAC", VERDE, 13)


# D4b · Una lámina por vuelta (los pasos salen de ejecutar el algoritmo)
def simular():
    dist, visitados, vueltas = [0, 999, 999, 999, 999], [], []
    for _ in range(5):
        candidatos = [(dist[k], k) for k in range(5) if k not in visitados]
        actual = min(candidatos)[1]
        antes = list(dist)
        revisiones = []
        for vecino in range(5):
            calle = MAPA[actual][vecino]
            if calle > 0:
                nueva = dist[actual] + calle
                mejora = nueva < dist[vecino]
                revisiones.append((vecino, calle, nueva, dist[vecino], mejora))
                if mejora:
                    dist[vecino] = nueva
        vueltas.append((antes, list(visitados), candidatos, actual, revisiones, list(dist)))
        visitados.append(actual)
    return vueltas


for n_vuelta, (antes, visitados, candidatos, actual, revisiones, despues) in enumerate(simular(), 1):
    nombre = LUGARES[actual]
    hubo = [r for r in revisiones if r[4]]
    l = m.lamina(f"Vuelta {n_vuelta} de 5: se elige {'la' if nombre in ('Tienda', 'FCA') else 'el' if nombre != 'Casa' else ''} "
                 f"{nombre}".replace("  ", " "),
                 "Paso 1: elegir el no visitado más cercano · después, paso 2: mejorar a sus vecinos", notas=(
        f"Paso 1: los no visitados son " + ", ".join(f"{LUGARES[k]} ({ver(d)})" for d, k in sorted(candidatos, key=lambda c: c[1]))
        + f"; el menor es {nombre} ({ver(antes[actual])}). Queda visitado. Paso 2: se revisan sus calles. "
        + " ".join(f"{LUGARES[v]}: {ver(antes[actual])} + {c} = {nu}, ¿menor que {ver(ya)}? {'Sí, se cambia' if mj else 'No, se queda'}."
                   for v, c, nu, ya, mj in revisiones)
        + (" En esta vuelta no mejoró nada." if not hubo else "")))
    pos = mapa_con_estado(l.shapes, antes, visitados)
    # Paso 1
    g = m.grupo(l)
    nodo(g.shapes, pos, actual, AMBAR_CL, AMBAR, 4)
    etiqueta_dist(g.shapes, pos, actual, antes[actual], AMBAR_CL, AMBAR, AMBAR)
    caja(g.shapes, 5.75, 1.5, 7.0, 1.3, AMBAR_CL, "FCD34D", 0.06)
    texto(g.shapes, 5.95, 1.6, 6.6, 0.3, "Paso 1 · Elegir el no visitado más cercano", 14, AMBAR, True)
    lista_c = "   ".join(f"{LUGARES[k]} **{ver(d)}**" for d, k in sorted(candidatos, key=lambda c: c[1]))
    texto(g.shapes, 5.95, 1.95, 6.6, 0.8, f"No visitados: {lista_c}\n→ El menor es **{nombre} ({ver(antes[actual])})**: "
          "queda visitado.", 13, MARINO, interlineado=1.15)
    m.clic(l, g)
    # Paso 2: una revisión por clic
    for i, (vecino, calle, nueva, ya, mejora) in enumerate(revisiones):
        g = m.grupo(l)
        if i == 0:
            texto(g.shapes, 5.75, 2.95, 7.0, 0.3, f"Paso 2 · Mejorar a los vecinos de {nombre} ({ver(antes[actual])})",
                  14, VERDE, True)
        y = 3.32 + i * 0.5
        relleno, color = (VERDE_CL, VERDE) if mejora else (FONDO, TENUE)
        caja(g.shapes, 5.75, y, 7.0, 0.44, relleno, BORDE, 0.04)
        texto(g.shapes, 5.9, y + 0.08, 1.35, 0.3, LUGARES[vecino], 13, MARINO, True)
        texto(g.shapes, 7.25, y + 0.08, 3.4, 0.3, f"`{ver(antes[actual])} + {calle} = {nueva}`  ¿menor que {ver(ya)}?", 13,
              MARINO, color_codigo=AZUL_OSC)
        texto(g.shapes, 10.65, y + 0.08, 2.05, 0.3, f"**Sí** → ahora {nueva}" if mejora else "No, se queda", 13, color,
              alinear="r")
        if mejora:
            etiqueta_dist(g.shapes, pos, vecino, nueva, AZUL_CL, AZUL, AZUL)
        m.clic(l, g)
    # Cómo quedan los números al terminar la vuelta
    g = m.grupo(l)
    y = 3.32 + len(revisiones) * 0.5 + 0.15
    nodo(g.shapes, pos, actual, VERDE_CL, VERDE, 4)
    etiqueta_dist(g.shapes, pos, actual, antes[actual], VERDE_CL, VERDE, VERDE)
    caja(g.shapes, 5.75, y, 7.0, 1.2, MARINO, None, 0.06)
    texto(g.shapes, 5.95, y + 0.1, 6.6, 0.3, f"Al terminar la vuelta {n_vuelta}" + ("" if hubo else ": nada mejoró"),
          12, "FBBF24", True)
    texto(g.shapes, 5.95, y + 0.42, 6.6, 0.3, "`lista_distancias = [" + ", ".join(ver(d) for d in despues) + "]`  "
          "(Casa, Metro, Tienda, Parque, FCA)", 12, "E2E8F0", color_codigo="93C5FD")
    texto(g.shapes, 5.95, y + 0.78, 6.6, 0.3, f"Visitados: {', '.join(LUGARES[k] for k in visitados + [actual])}",
          12, "CBD5E1")
    m.clic(l, g)

# D4c · Resumen de las 5 vueltas
l = m.lamina("Resumen: las 5 vueltas en una tabla", "Un renglón por vuelta · en azul, lo que mejoró en esa vuelta",
             notas=(
    "Inicio: Casa a 0, todo lo demás a 999. Vuelta 1: el más cercano no visitado es Casa; mejora Metro a 4 y "
    "Tienda a 1. Vuelta 2: el más cercano es Tienda (1); pasando por ella, Metro = 1 + 2 = 3 (mejor que 4) y Parque "
    "= 1 + 8 = 9. Vuelta 3: Metro (3); FCA = 3 + 5 = 8. Vuelta 4: FCA (8); Parque por FCA = 8 + 3 = 11, no mejora "
    "9. Vuelta 5: Parque. Resultado: [0, 3, 1, 9, 8]."))
pos = dibujar_mapa(l.shapes, (-0.5, 0.25), 0.9)
filas_d = [("Inicio", None, [0, 999, 999, 999, 999], []),
           ("1", 0, [0, 4, 1, 999, 999], [1, 2]),
           ("2", 2, [0, 3, 1, 9, 999], [1, 3]),
           ("3", 1, [0, 3, 1, 9, 8], [4]),
           ("4", 4, [0, 3, 1, 9, 8], []),
           ("5", 3, [0, 3, 1, 9, 8], [])]
cols = [("Vuelta", 0.85), ("Elige", 0.95)] + [(n, 0.84) for n in LUGARES]
x0, y0 = 5.85, 1.6
encabezados(l.shapes, x0, y0, cols)
visitados = []
marcas_previas = []
for k, (vuelta, elegido, dist, mejoro) in enumerate(filas_d):
    g = m.grupo(l)
    y = y0 + 0.4 + k * 0.5
    celda(g.shapes, x0, y, 0.85, 0.5, vuelta, 13, MARINO, FONDO, True)
    celda(g.shapes, x0 + 0.85, y, 0.95, 0.5, LUGARES[elegido] if elegido is not None else "—", 12,
          AMBAR if elegido is not None else GRIS, AMBAR_CL if elegido is not None else BLANCO, True)
    if elegido is not None:
        visitados.append(elegido)
    for j, v in enumerate(dist):
        cambia = j in mejoro
        celda(g.shapes, x0 + 1.8 + j * 0.84, y, 0.84, 0.5, "∞" if v == 999 else str(v), 15,
              AZUL if cambia else (GRIS if j in visitados and j != elegido else MARINO),
              AZUL_CL if cambia else BLANCO, cambia, True)
    if elegido is not None:
        marcar(g.shapes, pos, elegido, AMBAR_CL, AMBAR, str(dist[elegido]))
    m.clic(l, g)
clic_tarjeta(l, 5.85, 5.25, 6.9, 1.25, "La última fila es lo que regresa: [0, 3, 1, 9, 8]", "Los minutos "
             "mínimos a Casa, Metro, Tienda, Parque y FCA. En la vuelta 2 la Tienda **mejoró** al Metro: de 4 a 3.",
             VERDE_CL, "86EFAC", VERDE, 13)

# D4d · ¿Qué significa [0, 3, 1, 9, 8]?
RESULTADO = [0, 3, 1, 9, 8]
l = m.lamina("¿Qué significa [0, 3, 1, 9, 8]?", "Lo que regresa calcular_distancias(lista_mapa, 0)", notas=(
    "Cada posición de la lista es un lugar, en el mismo orden que lista_mapa: 0 Casa, 1 Metro, 2 Tienda, 3 Parque, "
    "4 FCA. El valor es el tiempo mínimo para llegar desde Casa. lista_distancias[4] vale 8: a la FCA se llega, "
    "como mínimo, en 8 minutos. Ojo: la lista dice cuánto tardas, no por dónde vas. Para saber el camino hace "
    "falta anotar algo más (siguiente lámina)."))
texto(l.shapes, 0.55, 1.55, 12.2, 0.35, "`lista_distancias`", 16, MARINO, True, color_codigo=AZUL_OSC)
for k, v in enumerate(RESULTADO):
    x = 0.55 + k * 2.1
    texto(l.shapes, x, 2.0, 1.9, 0.3, f"posición {k}", 13, TENUE, True, "c")
    caja_texto(l.shapes, x, 2.35, 1.9, 0.9, str(v), 30, MARINO, AZUL_CL, "93C5FD", True, fuente=MONO, redondeo=0.08)
g = m.grupo(l)
for k, v in enumerate(RESULTADO):
    x = 0.55 + k * 2.1
    caja_texto(g.shapes, x, 3.35, 1.9, 0.45, LUGARES[k], 15, BLANCO, MARINO, None, True, redondeo=0.08)
    texto(g.shapes, x, 3.85, 1.9, 0.3, "ya estás ahí" if v == 0 else f"{v} minuto{'s' if v != 1 else ''}", 13, AZUL_OSC, True, "c")
m.clic(l, g)
clic_tarjeta(l, 0.55, 4.45, 6.0, 2.05, "Cómo se lee", "Cada **posición** es un lugar (el mismo orden que "
             "`lista_mapa`). El **valor**, los minutos mínimos desde Casa.\n\n`lista_distancias[4]` = **8**: a la FCA "
             "se llega, como mínimo, en 8 minutos.", AZUL_CL, "93C5FD", AZUL_OSC, 13.5)
clic_tarjeta(l, 6.75, 4.45, 6.0, 2.05, "Ojo: dice CUÁNTO, no POR DÓNDE", "La lista sólo guarda los minutos. Para "
             "saber que el camino es Casa → Tienda → Metro → FCA hay que **anotar algo más** mientras el algoritmo "
             "avanza.", ROJO_CL, "FCA5A5", ROJO, 13.5)

# D4e · ¿Y el camino? lista_anterior
ANTERIOR = [-1, 2, 0, 2, 1]
l = m.lamina("¿Y el camino? Anotar de dónde llegaste", "Cada vez que un número mejora («Sí → ahora …»), se anota "
             "desde qué lugar mejoró", notas=(
    "Se agrega una lista más, lista_anterior: para cada lugar, desde qué lugar se llegó con el mejor tiempo. "
    "Empieza en -1 (nadie) y se actualiza en el mismo if donde mejora la distancia: lista_anterior[vecino] = "
    "actual. Al final queda [-1, 2, 0, 2, 1]: a la FCA (4) se llega desde el Metro (1); al Metro desde la Tienda "
    "(2); a la Tienda desde Casa (0). Se sigue hacia atrás desde la FCA hasta Casa y se lee al revés: Casa → "
    "Tienda → Metro → FCA = 1 + 2 + 5 = 8 minutos. Recordar la vuelta 2: el Metro mejoró de 4 a 3 pasando por la "
    "Tienda; ahí se borró «desde Casa» y se anotó «desde la Tienda»."))
pos = dibujar_mapa(l.shapes, DESPL_V, ESC_V)
texto(l.shapes, 5.75, 1.5, 7.0, 0.3, "En el código, un renglón más dentro del if que mejora:", 13, TENUE, True)
FRAG = """if nueva < lista_distancias[vecino]:
    lista_distancias[vecino] = nueva
    lista_anterior[vecino] = actual"""
y0f, hf = bloque(l.shapes, 5.75, 1.85, 7.0, FRAG, 13, None)
s = caja(l.shapes, 5.83, y0f + 2 * alto_linea(13) - 0.03, 6.84, alto_linea(13) + 0.05, VERDE, VERDE, 0.03, grosor=2)
alfa(s, 25)
# La tabla de lista_anterior
xt, yt = 5.75, 3.15
caja_texto(l.shapes, xt, yt, 1.2, 0.4, "posición", 12, BLANCO, MARINO, None, True, redondeo=0)
for k in range(5):
    caja_texto(l.shapes, xt + 1.2 + k * 1.16, yt, 1.16, 0.4, f"{k} {LUGARES[k]}", 11, BLANCO, MARINO, None, True,
               redondeo=0)
celda(l.shapes, xt, yt + 0.4, 1.2, 0.5, "anterior", 12, MARINO, FONDO, True)
for k in range(5):
    a = ANTERIOR[k]
    celda(l.shapes, xt + 1.2 + k * 1.16, yt + 0.4, 1.16, 0.5, "—" if a < 0 else f"{a} {LUGARES[a]}", 12,
          GRIS if a < 0 else AZUL_OSC, BLANCO, a >= 0)
texto(l.shapes, xt, yt + 0.98, 7.0, 0.3, "`lista_anterior = [-1, 2, 0, 2, 1]`  (-1 = nadie: Casa es el origen)",
      12, TENUE, color_codigo=AZUL_OSC)


def tramo(formas, a, b):
    (x1, y1), (x2, y2) = pos[a], pos[b]
    flecha(formas, x2, y2, x1, y1, VERDE, 6, punta=False)
    peso = next(w for p1, p2, w in ARISTAS if {p1, p2} == {a, b})
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    caja_texto(formas, mx - 0.27, my - 0.19, 0.54, 0.38, str(peso), 14, BLANCO, VERDE, None, True, redondeo=0.1)
    for k in (a, b):
        nodo(formas, pos, k, VERDE_CL, VERDE, 4)


pasos_atras = [(4, 1), (1, 2), (2, 0)]
for i, (desde, hacia) in enumerate(pasos_atras):
    g = m.grupo(l)
    tramo(g.shapes, desde, hacia)
    caja_texto(g.shapes, 5.75, 4.65 + i * 0.42, 7.0, 0.38, f"{LUGARES[desde]}: anterior = **{hacia}** → se llegó desde "
               f"**{LUGARES[hacia]}**", 13, VERDE, VERDE_CL, None, alinear="l", redondeo=0.05)
    m.clic(l, g)
g = m.grupo(l)
caja_texto(g.shapes, 5.75, 6.0, 7.0, 0.55, "Al revés: **Casa → Tienda → Metro → FCA** = 1 + 2 + 5 = **8** minutos",
           15, BLANCO, MARINO, None)
m.clic(l, g)

# D5 · El código
DIJKSTRA = '''def calcular_distancias(lista_mapa, origen):
    n = len(lista_mapa)
    lista_distancias = []
    lista_visitados = []
    for lugar in range(0, n, 1):
        lista_distancias.append(999)
        lista_visitados.append(False)
    lista_distancias[origen] = 0
    for vuelta in range(0, n, 1):
        menor = 1000
        for lugar in range(0, n, 1):
            if not lista_visitados[lugar]:
                if lista_distancias[lugar] < menor:
                    menor = lista_distancias[lugar]
                    actual = lugar
        lista_visitados[actual] = True
        for vecino in range(0, n, 1):
            calle = lista_mapa[actual][vecino]
            if calle > 0:
                nueva = lista_distancias[actual] + calle
                if nueva < lista_distancias[vecino]:
                    lista_distancias[vecino] = nueva
    return lista_distancias'''
l = m.lamina("Dijkstra en Python", "Sólo listas, for e if: todo lo que ya vimos", notas=(
    "Renglones 2 a 8: preparar las listas (999 = todavía no sé cómo llegar; nadie visitado; el origen a 0). "
    "Renglones 10 a 16: paso 1, elegir el no visitado más cercano (es el molde del mínimo; menor empieza en 1000, "
    "más que cualquier distancia, para que el primero no visitado siempre entre). Renglones 17 a 22: paso 2, "
    "mejorar a los vecinos (calle > 0 quiere decir que sí hay calle). El return va después del for."))
tam = min(tam_para(DIJKSTRA, 9.0, 14), 12.5)
y0c, hc = bloque(l.shapes, 0.55, 1.5, 9.0, DIJKSTRA, tam)
partes = [(2, 8, "Preparar", "999 para todos (no sé cómo llegar), nadie visitado y el origen a 0.", AZUL_CL, AZUL),
          (10, 16, "1. Elegir", "El **no visitado más cercano**: el molde del mínimo.", AMBAR_CL, AMBAR),
          (17, 22, "2. Mejorar", "¿Llegar al vecino **pasando por** `actual` es más corto?", VERDE_CL, VERDE)]
for a, b, t, c, f, col in partes:
    g = m.grupo(l)
    ya = y0c + (a - 1) * alto_linea(tam) - 0.03
    yb = y0c + b * alto_linea(tam) + 0.01
    s = caja(g.shapes, 0.63, ya, 8.85, yb - ya, f, col, 0.03, grosor=2)
    alfa(s, 8)
    tarjeta(g.shapes, 9.75, ya, 3.0, max(1.2, yb - ya), t, c, f, None, col, 15, 12)
    m.clic(l, g)

# D6 · ¿Por qué funciona lo voraz aquí?
l = m.lamina("¿Por qué aquí sí funciona ser voraz?", "Porque ninguna calle tiene minutos negativos", notas=(
    "Cuando Dijkstra elige el lugar no visitado más cercano (por ejemplo, la Tienda a 1 minuto), cualquier otro "
    "camino a la Tienda tendría que pasar por un lugar más lejano (a 4 o más) y luego sumar minutos, que nunca son "
    "negativos: no puede salir más corto. Por eso la decisión voraz es definitiva. Si hubiera calles con minutos "
    "negativos (por ejemplo, ganancias en vez de costos), Dijkstra puede equivocarse y se usan otros algoritmos."))
tarjeta(l.shapes, 0.55, 1.6, 6.0, 4.8, "El argumento", "Cuando Dijkstra elige la **Tienda** (a 1 minuto):\n\n• "
        "Cualquier otro camino a la Tienda pasa primero por un lugar **más lejano** (a 4 o más).\n• Y después "
        "**suma** minutos, que nunca son negativos.\n\n→ Ningún otro camino puede salir más corto. La decisión es "
        "**definitiva**.", VERDE_CL, "86EFAC", VERDE, 18, 15)
clic_tarjeta(l, 6.75, 1.6, 6.0, 2.3, "¿Cuándo falla?", "Si alguna calle tuviera minutos **negativos** (por ejemplo, "
             "ganancias en lugar de costos), un camino largo podría «restar». Ahí se usan otros algoritmos.",
             ROJO_CL, "FCA5A5", ROJO, 14)
clic_tarjeta(l, 6.75, 4.1, 6.0, 2.3, "Voraz no siempre funciona", "En Dijkstra, tomar lo mejor del momento da la "
             "respuesta correcta. En el siguiente problema, **no**.", AMBAR_CL, "FCD34D", AMBAR, 14)

# =====================================================================================
# MOCHILA
OBJ = [("Agua", 1, 6), ("Comida", 2, 10), ("Chamarra", 3, 12)]
COLOR_OBJ = [(AZUL_CL, AZUL), (VERDE_CL, VERDE), (MORADO_CL, MORADO)]


def objetos(formas, x, y, w=3.85):
    for i, (n, p, v) in enumerate(OBJ):
        f, c = COLOR_OBJ[i]
        tarjeta(formas, x + i * (w + 0.2), y, w, 1.35, n, f"Pesa **{p} kg** · vale **{v}** puntos", f, c, c, 18, 14)


# M1 · El problema
l = m.lamina("El problema de la mochila", "Te vas de excursión: la mochila aguanta 5 kg. ¿Qué llevas para que valga "
             "lo más posible?", notas=(
    "Cada objeto se lleva completo o no se lleva (no puedes llevar media chamarra). Dejar que propongan. La "
    "intuición suele decir: lo que vale más por kilo, el agua. Lo veremos."))
objetos(l.shapes, 0.55, 1.65)
tarjeta(l.shapes, 0.55, 3.3, 12.2, 1.3, "Las reglas", "• La mochila aguanta **5 kg**.\n• Cada objeto va **completo** "
        "o no va (no se lleva media chamarra).", FONDO, BORDE, AZUL, 16, 14)
clic_tarjeta(l, 0.55, 4.85, 12.2, 1.55, "¿Dónde aparece?", "Elegir qué subir a un avión de carga, qué anuncios "
             "caben en un espacio, qué tareas hacer con el tiempo que tienes… y en criptografía: algunos de los "
             "primeros sistemas de llave pública se basaron en él.", AMBAR_CL, "FCD34D", AMBAR, 14)

# M2 · Fuerza bruta
l = m.lamina("Opción 1: probarlo todo (fuerza bruta)", "Con 3 objetos hay 2 × 2 × 2 = 8 combinaciones", notas=(
    "Cada objeto va o no va: 2 opciones por objeto, 2^n combinaciones. Con 3 objetos son 8; con 30 objetos, más de "
    "mil millones; con 60, más que granos de arena en la Tierra. Recordar la Clase 23: la mochila es uno de los "
    "problemas NP-completos."))
combos = []
for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            sel = [i for i, s in enumerate((a, b, c)) if s]
            peso = sum(OBJ[i][1] for i in sel)
            valor = sum(OBJ[i][2] for i in sel)
            combos.append((" + ".join(OBJ[i][0] for i in sel) or "(nada)", peso, valor))
cols = [("Llevo", 4.2), ("Peso", 1.3), ("Valor", 1.3), ("¿Cabe?", 1.3)]
x0, y0 = 0.55, 1.55
encabezados(l.shapes, x0, y0, cols)
mejor = max((c for c in combos if c[1] <= 5), key=lambda c: c[2])
for k, (n, p, v) in enumerate(combos):
    y = y0 + 0.4 + k * 0.5
    cabe = p <= 5
    es_mejor = (n, p, v) == mejor
    relleno = VERDE_CL if es_mejor else (BLANCO if cabe else ROJO_CL)
    celda(l.shapes, x0, y, 4.2, 0.5, n, 13, MARINO, relleno, es_mejor)
    celda(l.shapes, x0 + 4.2, y, 1.3, 0.5, f"{p} kg", 13, MARINO, relleno, es_mejor)
    celda(l.shapes, x0 + 5.5, y, 1.3, 0.5, str(v), 13, MARINO, relleno, es_mejor)
    celda(l.shapes, x0 + 6.8, y, 1.3, 0.5, "Sí" if cabe else "No", 13, VERDE if cabe else ROJO, relleno, True)
clic_tarjeta(l, 8.95, 1.55, 3.8, 2.3, "La mejor", "**Comida + Chamarra**: 5 kg y **22** puntos.", VERDE_CL,
             "86EFAC", VERDE, 15)
clic_tarjeta(l, 8.95, 4.05, 3.8, 2.45, "El problema", "Con 30 objetos son **más de mil millones** de "
             "combinaciones. La mochila es **NP-completo** (Clase 23).", ROJO_CL, "FCA5A5", ROJO, 14)

# M3 · Voraz
VORAZ = '''def llenar_mochila_voraz(lista_objetos, capacidad):
    total = 0
    libres = capacidad
    for objeto in lista_objetos:
        if objeto["peso"] <= libres:
            total = total + objeto["valor"]
            libres = libres - objeto["peso"]
    return total'''
l = m.lamina("Opción 2: ser voraz", "Tomar primero lo que más vale por kilo, mientras quepa", notas=(
    "Valor por kilo: Agua 6, Comida 5, Chamarra 4. La lista ya viene ordenada así. Toma Agua (quedan 4 kg), toma "
    "Comida (quedan 2 kg), la Chamarra (3 kg) ya no cabe. Total 16, y la mejor era 22. Lo que parecía la mejor "
    "decisión al principio (el agua) le quitó el lugar a la mejor combinación. Ser voraz es rápido, pero aquí no "
    "da la respuesta correcta."))
cols = [("Objeto", 1.15), ("Pesa", 0.8), ("Vale", 0.95), ("Puntos por kilo", 1.6), ("¿Lo toma?", 1.6)]
x0, y0 = 0.55, 1.6
encabezados(l.shapes, x0, y0, cols, tam=11.5)
pasos_v = [("Agua", "1 kg", "6 pts", "6 ÷ 1 = 6", "Sí · quedan 4 kg", True),
           ("Comida", "2 kg", "10 pts", "10 ÷ 2 = 5", "Sí · quedan 2 kg", True),
           ("Chamarra", "3 kg", "12 pts", "12 ÷ 3 = 4", "No cabe (3 > 2)", False)]
for k, (n, kg, pts, r, d, ok) in enumerate(pasos_v):
    g = m.grupo(l)
    y = y0 + 0.4 + k * 0.6
    celda(g.shapes, x0, y, 1.15, 0.6, n, 13.5, MARINO, BLANCO, True)
    celda(g.shapes, x0 + 1.15, y, 0.8, 0.6, kg, 13, MARINO, BLANCO)
    celda(g.shapes, x0 + 1.95, y, 0.95, 0.6, pts, 13, MARINO, BLANCO)
    celda(g.shapes, x0 + 2.9, y, 1.6, 0.6, r, 13.5, AZUL_OSC, AZUL_CL, True)
    celda(g.shapes, x0 + 4.5, y, 1.6, 0.6, d, 12, VERDE if ok else ROJO, VERDE_CL if ok else ROJO_CL, True)
    m.clic(l, g)
texto(l.shapes, 0.55, 3.88, 6.1, 0.3, "**Puntos por kilo** = lo que **vale** ÷ lo que **pesa**. Se toma primero el que "
      "rinde más por cada kilo.", 12, TEXTO)
clic_tarjeta(l, 0.55, 4.5, 6.1, 2.0, "Resultado: 16 puntos (la mejor era 22)", "Tomar el agua parecía lo mejor, "
             "pero le quitó el lugar a la mejor combinación (Comida + Chamarra).\n\nSer voraz es **rápido**, pero aquí "
             "**se equivoca**.", ROJO_CL, "FCA5A5", ROJO, 14)
tam = tam_para(VORAZ, 5.9, 14)
bloque(l.shapes, 6.85, 1.6, 5.9, VORAZ, tam)
texto(l.shapes, 6.85, 4.2, 5.9, 0.6, "`lista_objetos` ya viene ordenada por valor por kilo, de mayor a menor.",
      12.5, TENUE)

# M4 · Programación dinámica: la idea
l = m.lamina("Opción 3: programación dinámica", "Resolver problemas pequeños, guardarlos en una tabla y reutilizarlos",
             notas=(
    "La pregunta de cada casilla: con los primeros objetos (los de las filas de arriba) y una mochila de tantos "
    "kilos, ¿cuál es el mejor valor? Para responderla sólo hay dos opciones con el objeto nuevo: no llevarlo (y "
    "queda lo de la casilla de arriba) o llevarlo (su valor, más lo mejor que cabía en los kilos que sobran, que "
    "ya está calculado en la fila de arriba). Nunca se prueba todo: cada casilla se calcula una sola vez."))
tarjeta(l.shapes, 0.55, 1.6, 12.2, 1.4, "La pregunta de cada casilla", "Con los objetos **hasta esta fila** y una "
        "mochila de **tantos kilos**, ¿cuál es el **mejor valor**?", AZUL_CL, "93C5FD", AZUL_OSC, 17, 15)
clic_tarjeta(l, 0.55, 3.25, 6.0, 2.0, "Opción A: no llevarlo", "Queda lo mismo que **sin este objeto**: la "
             "casilla de **arriba**.", FONDO, BORDE, TENUE, 15)
clic_tarjeta(l, 6.75, 3.25, 6.0, 2.0, "Opción B: llevarlo (si cabe)", "Su **valor** + lo mejor que cabía en los "
             "**kilos que sobran** (fila de arriba, ya calculado).", VERDE_CL, "86EFAC", VERDE, 15)
clic_tarjeta(l, 0.55, 5.45, 12.2, 1.05, "Se queda con la mayor de las dos", "Cada casilla se calcula **una sola "
             "vez** y se reutiliza: nunca se prueban todas las combinaciones.", AMBAR_CL, "FCD34D", AMBAR, 14)

# M4b · La tabla paso a paso: una lámina por fila, una casilla por clic
CAP = 5
TABLA_PASOS = [[0] * (CAP + 1)]
for f, (_, peso, valor) in enumerate(OBJ, 1):
    fila = []
    for c in range(CAP + 1):
        sin_ = TABLA_PASOS[f - 1][c]
        con_ = valor + TABLA_PASOS[f - 1][c - peso] if peso <= c else None
        fila.append(con_ if con_ is not None and con_ > sin_ else sin_)
    TABLA_PASOS.append(fila)
NOMBRES_FILA = ["(ninguno)", "+ Agua (1 kg, 6 pts)", "+ Comida (2 kg, 10 pts)", "+ Chamarra (3 kg, 12 pts)"]
X0T, Y0T, WL, WC, HF = 0.55, 1.55, 2.55, 0.72, 0.6
CIERRES = ["Con sólo el Agua: en cuanto cabe (1 kg o más), vale **6**.",
           "Con 3 kg ya caben Agua + Comida: **16**. La casilla de 3 kg usó la de **1 kg** de arriba.",
           "Con 5 kg: Comida + Chamarra = **22**, justo lo que la estrategia voraz no encontró."]


def pos_celda(f, c):
    return X0T + WL + c * WC, Y0T + 0.42 + f * HF


def marco(formas, f, c, color):
    x, y = pos_celda(f, c)
    caja(formas, x, y, WC, HF, None, color, 0, grosor=3.5)


for f, (nombre_obj, peso, valor) in enumerate(OBJ, 1):
    disponibles = ", ".join(o[0] for o in OBJ[:f])
    pasos_txt = []
    for c in range(CAP + 1):
        sin_ = TABLA_PASOS[f - 1][c]
        if peso <= c:
            pasos_txt.append(f"{c} kg: sin {sin_}; con {valor} + {TABLA_PASOS[f - 1][c - peso]} = "
                             f"{valor + TABLA_PASOS[f - 1][c - peso]}; queda {TABLA_PASOS[f][c]}.")
        else:
            pasos_txt.append(f"{c} kg: no cabe, queda {sin_}.")
    l = m.lamina(f"Fila {f} de 3: {NOMBRES_FILA[f].replace('+ ', 'ahora también ')}",
                 f"Objetos que ya se pueden usar: {disponibles} · una casilla por clic, de 0 a 5 kg", notas=(
        f"En esta fila se puede usar {disponibles}. Para cada tamaño de mochila (0 a 5 kg) hay dos opciones: A, no "
        f"llevar {nombre_obj} (se copia la casilla de arriba, marcada en gris); B, llevarlo si cabe ({valor} puntos "
        f"más lo mejor que cabía en los kilos que sobran, en la fila de arriba, marcada en verde). Se queda con la "
        f"mayor. " + " ".join(pasos_txt)))
    # La tabla: encabezado, filas ya llenas y la fila actual vacía
    caja_texto(l.shapes, X0T, Y0T, WL, 0.42, "objetos ↓ · kilos →", 12, BLANCO, MARINO, None, True, redondeo=0)
    for c in range(CAP + 1):
        caja_texto(l.shapes, X0T + WL + c * WC, Y0T, WC, 0.42, str(c), 14, BLANCO, MARINO, None, True, redondeo=0)
    for ff in range(4):
        actual_ = ff == f
        relleno = AMBAR_CL if actual_ else ([FONDO] + [x[0] for x in COLOR_OBJ])[ff]
        celda(l.shapes, X0T, Y0T + 0.42 + ff * HF, WL, HF, NOMBRES_FILA[ff], 12, AMBAR if actual_ else MARINO,
              relleno, True)
        for c in range(CAP + 1):
            x, y = pos_celda(ff, c)
            celda(l.shapes, x, y, WC, HF, str(TABLA_PASOS[ff][c]) if ff < f else "", 15,
                  TENUE if ff < f else MARINO, BLANCO, False, True)
    texto(l.shapes, X0T, Y0T + 0.5 + 4 * HF, 6.9, 0.6, "Gris: **A**, no llevarlo (la de arriba) · Verde: **B**, "
          "llevarlo (valor + la de arriba con los kilos que sobran)", 11.5, TENUE)
    # Una casilla por clic
    texto(l.shapes, 7.65, 1.55, 5.1, 0.3, f"¿Llevo {nombre_obj}? (pesa {peso} kg, vale {valor})", 14, AMBAR, True)
    anterior = None
    for c in range(CAP + 1):
        sin_ = TABLA_PASOS[f - 1][c]
        cabe = peso <= c
        con_ = valor + TABLA_PASOS[f - 1][c - peso] if cabe else None
        gana_b = cabe and con_ > sin_
        resultado = TABLA_PASOS[f][c]
        fijo = m.grupo(l)
        x, y = pos_celda(f, c)
        celda(fijo.shapes, x, y, WC, HF, str(resultado), 15, VERDE if gana_b else MARINO,
              VERDE_CL if gana_b else BLANCO, True, True)
        yy = 1.95 + c * 0.55
        caja(fijo.shapes, 7.65, yy, 5.1, 0.48, VERDE_CL if gana_b else FONDO, BORDE, 0.04)
        texto(fijo.shapes, 7.78, yy + 0.1, 0.7, 0.3, f"{c} kg", 13, MARINO, True)
        texto(fijo.shapes, 8.45, yy + 0.1, 1.2, 0.3, f"A: {sin_}", 13, TENUE)
        texto(fijo.shapes, 9.55, yy + 0.1, 2.35, 0.3,
              f"B: {valor} + {TABLA_PASOS[f - 1][c - peso]} = {con_}" if cabe else "B: no cabe", 13,
              VERDE if gana_b else TENUE)
        texto(fijo.shapes, 11.85, yy + 0.1, 0.8, 0.3, f"→ **{resultado}**", 13, VERDE if gana_b else MARINO,
              alinear="r")
        marcas = m.grupo(l)
        marco(marcas.shapes, f - 1, c, TENUE)
        if cabe:
            marco(marcas.shapes, f - 1, c - peso, VERDE)
        marco(marcas.shapes, f, c, AMBAR)
        m.clic(l, fijo, marcas, salen=(anterior,) if anterior is not None else ())
        anterior = marcas
    g = m.grupo(l)
    caja_texto(g.shapes, 7.65, 5.35, 5.1, 1.1, CIERRES[f - 1], 13, BLANCO, MARINO, None, alinear="l")
    m.clic(l, g, salen=(anterior,))

# M5 · Resumen: la tabla completa
TABLA = [[0, 0, 0, 0, 0, 0], [0, 6, 6, 6, 6, 6], [0, 6, 10, 16, 16, 16], [0, 6, 10, 16, 18, 22]]
l = m.lamina("Resumen: la tabla completa", "Columnas: kilos de la mochila (0 a 5) · filas: los objetos que ya se "
             "pueden usar", notas=(
    "Fila 0: sin objetos, todo vale 0. Fila Agua: desde 1 kg cabe el agua: 6. Fila Comida: con 2 kg, 10 (sólo la "
    "comida); con 3 kg, comida + agua = 16. Fila Chamarra: con 5 kg, no llevarla da 16; llevarla da 12 + lo mejor "
    "con 2 kg en la fila de arriba (10) = 22. Gana 22. La respuesta está en la última casilla."))
nombres_f = ["(ninguno)", "+ Agua (1 kg, 6 pts)", "+ Comida (2 kg, 10 pts)", "+ Chamarra (3 kg, 12 pts)"]
x0, y0, wc = 0.55, 1.6, 0.95
caja_texto(l.shapes, x0, y0, 2.9, 0.45, "objetos ↓ · kilos →", 12, BLANCO, MARINO, None, True, redondeo=0)
for c in range(6):
    caja_texto(l.shapes, x0 + 2.9 + c * wc, y0, wc, 0.45, str(c), 14, BLANCO, MARINO, None, True, redondeo=0)
celdas_tabla = {}
for f, fila in enumerate(TABLA):
    g = m.grupo(l) if f else l
    formas = g.shapes
    relleno_f = [FONDO] + [x[0] for x in COLOR_OBJ]
    celda(formas, x0, y0 + 0.45 + f * 0.62, 2.9, 0.62, nombres_f[f], 12.5, MARINO, relleno_f[f], True)
    for c, v in enumerate(fila):
        celda(formas, x0 + 2.9 + c * wc, y0 + 0.45 + f * 0.62, wc, 0.62, str(v), 16, MARINO, BLANCO, False, True)
        celdas_tabla[(f, c)] = (x0 + 2.9 + c * wc, y0 + 0.45 + f * 0.62)
    if f:
        m.clic(l, g)
g = m.grupo(l)
for (f, c), col in [((2, 5), TENUE), ((2, 2), VERDE), ((3, 5), AMBAR)]:
    x, y = celdas_tabla[(f, c)]
    s = caja(g.shapes, x, y, wc, 0.62, None, col, 0, grosor=3.5)
tarjeta(g.shapes, 9.35, 1.6, 3.4, 4.85, "La última casilla", "Chamarra con 5 kg:\n\n**A. No llevarla:** la de "
        "arriba = **16**\n\n**B. Llevarla:** 12 + lo mejor con 5 − 3 = **2 kg** (fila de arriba) = 12 + 10 = **22**"
        "\n\nGana **22** ✓", AMBAR_CL, "FCD34D", AMBAR, 16, 13.5)
m.clic(l, g)

# M6 · El código
MOCHILA = '''def llenar_mochila(lista_objetos, capacidad):
    n = len(lista_objetos)
    lista_tabla = []
    for fila in range(0, n + 1, 1):
        lista_fila = []
        for kilos in range(0, capacidad + 1, 1):
            lista_fila.append(0)
        lista_tabla.append(lista_fila)
    for fila in range(1, n + 1, 1):
        peso = lista_objetos[fila - 1]["peso"]
        valor = lista_objetos[fila - 1]["valor"]
        for kilos in range(0, capacidad + 1, 1):
            sin_objeto = lista_tabla[fila - 1][kilos]
            lista_tabla[fila][kilos] = sin_objeto
            if peso <= kilos:
                con_objeto = lista_tabla[fila - 1][kilos - peso] + valor
                if con_objeto > sin_objeto:
                    lista_tabla[fila][kilos] = con_objeto
    mejor_valor = lista_tabla[n][capacidad]
    return mejor_valor'''
l = m.lamina("La mochila con programación dinámica", "Dos índices: `fila` (objetos) y `kilos` (capacidad)", notas=(
    "Renglones 3 a 8: la tabla llena de ceros (lista de listas, como el cine de la clase pasada). Renglones 9 a "
    "18: llenarla fila por fila; cada casilla elige entre no llevar el objeto (la de arriba) y llevarlo (su valor "
    "más la de arriba con los kilos que sobran). Renglones 19 y 20: la respuesta es la última casilla. La fila "
    "empieza en 1 porque la fila 0 es «sin objetos»; por eso el objeto es lista_objetos[fila - 1]."))
tam = tam_para(MOCHILA, 9.0, 14)
y0c, _ = bloque(l.shapes, 0.55, 1.5, 9.0, MOCHILA, tam)
partes = [(3, 8, "La tabla en ceros", "Una lista de listas: `n + 1` filas y `capacidad + 1` columnas.", AZUL_CL,
           AZUL),
          (9, 18, "Llenarla", "**A.** no llevarlo: la de **arriba**.\n**B.** llevarlo: `valor` + la de arriba con "
           "`kilos - peso`.\nSe queda con la mayor.", VERDE_CL, VERDE),
          (19, 20, "La respuesta", "La última casilla.", AMBAR_CL, AMBAR)]
for a, b, t, c, f, col in partes:
    g = m.grupo(l)
    ya = y0c + (a - 1) * alto_linea(tam) - 0.03
    yb = y0c + b * alto_linea(tam) + 0.01
    s = caja(g.shapes, 0.63, ya, 8.85, yb - ya, f, col, 0.03, grosor=2)
    alfa(s, 8)
    tarjeta(g.shapes, 9.75, ya, 3.0, max(1.0, yb - ya), t, c, f, None, col, 15, 12)
    m.clic(l, g)

# M7 · Voraz vs dinámica
l = m.lamina("Voraz vs programación dinámica", "", notas=(
    "Cerrar la comparación: voraz es rápido y simple, pero sólo es correcto en algunos problemas (Dijkstra sí, la "
    "mochila no). La programación dinámica es correcta cuando el problema se parte en subproblemas que se repiten, "
    "a cambio de memoria para la tabla."))
cols = [("", 2.6), ("Voraz", 4.8), ("Programación dinámica", 4.8)]
encabezados(l.shapes, 0.55, 1.4, cols, 0.5, 15)
filas_c = [("La idea", "Tomar lo mejor **del momento** y no regresar", "Resolver problemas **pequeños** y guardarlos "
            "en una **tabla**"),
           ("¿Regresa?", "Nunca cambia una decisión", "Compara todas las opciones, una casilla a la vez"),
           ("Memoria", "Casi nada", "Una tabla (lista de listas)"),
           ("Funciona en", "**Dijkstra** ✓", "**La mochila** ✓"),
           ("Falla en", "**La mochila** ✗ (16 en vez de 22)", "Gasta memoria si la tabla es enorme")]
for k, (t, a, b) in enumerate(filas_c):
    g = m.grupo(l)
    y = 1.9 + k * 0.92
    celda(g.shapes, 0.55, y, 2.6, 0.92, t, 15, MARINO, FONDO, True)
    caja_texto(g.shapes, 3.15, y, 4.8, 0.92, a, 14, TEXTO, BLANCO, BORDE, alinear="l", redondeo=0)
    caja_texto(g.shapes, 7.95, y, 4.8, 0.92, b, 14, TEXTO, BLANCO, BORDE, alinear="l", redondeo=0)
    m.clic(l, g)

# =====================================================================================
# Para llevar
l = m.oscura(notas=(
    "Repasar: la noticia (leer la fuente, cuántica vs post-cuántica, quién gana) y los dos algoritmos."))
texto(l.shapes, 0.8, 0.55, 11, 0.6, "Para llevar", 30, BLANCO, True)
llevar = [("Post-cuántica", "Matemáticas nuevas (retículas) que ni una computadora cuántica rompe. No es lo mismo "
           "que cuántica."),
          ("Lee la fuente", "El artículo y la revisión independiente, no el post viral. ¿Quién gana con el "
           "titular?"),
          ("Hoy no se rompió nada", "Lo de Anthropic es teórico y necesita una computadora cuántica enorme."),
          ("Voraz", "Lo mejor del momento, sin regresar. Dijkstra: correcto. Mochila: se equivoca."),
          ("Dijkstra", "En cada vuelta, el no visitado más cercano; luego mejora a sus vecinos."),
          ("Programación dinámica", "Subproblemas en una tabla: cada casilla, una sola vez.")]
for i, (t, c) in enumerate(llevar):
    x = 0.8 + (i % 3) * 3.95
    y = 1.6 + (i // 3) * 2.05
    caja(l.shapes, x, y, 3.75, 1.8, PIZARRA, None, 0.08)
    texto(l.shapes, x + 0.22, y + 0.2, 3.3, 0.3, t, 14, ACENTOS[i], True)
    texto(l.shapes, x + 0.22, y + 0.6, 3.3, 1.1, c, 12.5, "E2E8F0", color_codigo="93C5FD")

nombre = "Clase_25_Parte_2_3_Dic_2026_Cifrado_Dijkstra_y_Mochila"
salida = carpeta / (nombre + ".pptx")
m.guardar(str(salida))
notas_json = carpeta_notas / (nombre + ".notas.json")
notas_json.write_text(json.dumps(m.notas, ensure_ascii=False, indent=1))
notas_json.with_suffix(".gifs.json").write_text(json.dumps(m.gifs, ensure_ascii=False))
print(len(m.prs.slides), "láminas ·", m.clics_totales(), "clics →", salida)
