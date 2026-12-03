"""Clase 25 · Jueves 3 de diciembre de 2026 · Aula.
Parte 1: resolución del examen parcial 2 (1 de diciembre): cómo se calificó, las calificaciones con y sin el rescate
(sólo los rangos aprobatorios, para no evidenciar a nadie) y pregunta por pregunta la respuesta correcta, la clave
para identificarla o codificarla y lo que la hizo confusa (con los errores que más se repitieron).

El código de cada pregunta sale del banco de la plataforma (plataforma_lab/examenes_banco.py), así que es idéntico
al del examen. Los aciertos y los errores son conteos del grupo, sin datos de ningún alumno.

    python3 herramientas/clase_25.py sesiones/12_03 [carpeta_notas]
"""
import json
import sys
from pathlib import Path

from pptx.util import Inches
from pptx.oxml.ns import qn
from lxml import etree

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(RAIZ / "plataforma_lab"))
from presentaciones import *  # noqa: E402,F403
import examenes_banco as banco  # noqa: E402

P = banco.PARCIAL2_PREGUNTAS
RECURSOS = RAIZ / "sesiones" / "12_03" / "recursos"

carpeta = Path(sys.argv[1])
carpeta.mkdir(parents=True, exist_ok=True)
carpeta_notas = Path(sys.argv[2]) if len(sys.argv) > 2 else carpeta

# Cuántos la resolvieron completa (créditos completos) y de cuántos. En el rescate, de quienes la intentaron.
BIEN = {'nombrar-1': (20, 26), 'nombrar-2': (21, 26), 'diagrama-1': (24, 26), 'diagrama-2': (20, 26),
        'problema_opciones-1': (16, 26), 'problema_opciones-2': (15, 26), 'bug_logica-1': (26, 26),
        'bug_logica-2': (20, 26), 'bug_logica-3': (23, 26), 'bug_logica-4': (18, 26), 'escribe_guiado-1': (24, 26),
        'escribe_guiado-2': (21, 26), 'escribe_guiado-3': (20, 26), 'escribe_guiado-4': (18, 26),
        'escribe_completo-1': (22, 26), 'escribe_completo-2': (20, 26), 'escribe_completo-3': (16, 26),
        'escribe_completo-4': (15, 26), 'escribe_completo-5': (10, 26), 'bug_orden-1': (22, 23),
        'bug_orden-2': (22, 24), 'bug_orden-3': (22, 24), 'bug_logica_rescate-1': (22, 22),
        'bug_logica_rescate-2': (20, 20), 'bug_logica_rescate-3': (15, 19), 'escribe_feature-1': (20, 21),
        'escribe_feature-2': (13, 19), 'escribe_feature-3': (13, 18)}

TAM = 13  # código de las láminas


# ---------------------------------------------------------------- utilidades
def alto_linea(tam=TAM):
    """Alto real de un renglón de Menlo en Keynote (medido en la Clase 23)."""
    return tam * 1.13 / 72


def tam_para(fuente, w, maximo=16):
    """El tamaño de letra más grande (hasta `maximo`) con el que el renglón más largo cabe en el ancho w."""
    lineas = fuente.rstrip("\n").split("\n")
    caracteres = max(len(x) for x in lineas) + len(str(len(lineas))) + 2
    return min(maximo, round((w - 0.4) * 72 / (0.602 * caracteres) * 2) / 2)


def corto(fuente):
    """Los comentarios ✏️ de las plantillas, cortos para que quepan en la lámina."""
    return "\n".join(r[:r.index("#")] + "# ✏️ aquí escribes" if "# ✏️" in r else r
                     for r in fuente.replace("»", "").split("\n"))


def bloque(formas, x, y, w, fuente, tam=TAM, etiqueta="Python"):
    """Código coloreado con su recuadro a la medida. Regresa (y del renglón 1, alto del recuadro)."""
    n = len(fuente.rstrip("\n").split("\n"))
    h = n * alto_linea(tam) + (0.42 if etiqueta else 0.18) + 0.22
    _, y0 = codigo(formas, x, y, w, h, fuente, tam, etiqueta)
    return y0, h


def _alfa(forma, valor):
    """Transparencia del relleno (0 = invisible, 100 = sólido)."""
    clr = forma.fill._xPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
    a = etree.SubElement(clr, qn("a:alpha"))
    a.set("val", str(int(valor * 1000)))


def barra(formas, x, y0, k, w, color, tam=TAM, alfa=32):
    """Resalta el renglón k (desde 1) de un bloque de código."""
    y = y0 + (k - 1) * alto_linea(tam) - 0.02
    s = caja(formas, x + 0.08, y, w - 0.16, alto_linea(tam) + 0.03, color, color, 0.03, grosor=1.5)
    _alfa(s, alfa)
    return s


def pastilla(lamina, pid, rescate=False):
    bien, de = BIEN[pid]
    texto_ = f"La resolvieron completa: {bien} de {de}" + (" que la intentaron" if rescate else "")
    caja_texto(lamina.shapes, 12.78 - 4.3, 0.47, 4.3, 0.34, texto_, 11, AZUL_OSC, AZUL_CL, None, True, "c",
               redondeo=0.17)


def tarjeta_clic(lamina, x, y, w, h, titulo, cuerpo, relleno=FONDO, borde=BORDE, color_titulo=AZUL, tam=14):
    g = m.grupo(lamina)
    tarjeta(g.shapes, x, y, w, h, titulo, cuerpo, relleno, borde, color_titulo, tam_titulo=16, tam=tam)
    m.clic(lamina, g)
    return g


def sin_nombre(codigo_, nombre="misterio"):
    primera, resto = codigo_.split("\n", 1)
    return primera.replace(primera[4:primera.index("(")], nombre) + "\n" + resto


def regla(lamina, contenido, y=1.45, w=6.75, tam=15):
    texto(lamina.shapes, 0.55, y, w, 0.9, contenido, tam, TEXTO, interlineado=1.1)


m = Mazo()
m.gifs = []

# =====================================================================================
# Portada
l = m.oscura(notas=(
    "Resolución del parcial 2. Primero cómo se calificó y cómo le fue al grupo; después vamos pregunta por pregunta: "
    "la respuesta, la clave para encontrarla y lo que la hizo confusa. Los errores que mostramos son los que más se "
    "repitieron en el grupo, sin decir de quién son."))
texto(l.shapes, 0.8, 2.0, 7.0, 1.4, "Resolución del\nparcial 2", 40, BLANCO, True)
texto(l.shapes, 0.8, 3.55, 7.0, 0.5, "Pregunta por pregunta: la respuesta y la clave", 16, "CBD5E1")
texto(l.shapes, 0.8, 4.45, 7.0, 0.3, "Clase 25 · Jueves 3 de diciembre de 2026 · Aula", 16, GRIS)
agenda = [("1", "Cómo se calificó", "créditos y rescate"), ("2", "Cómo nos fue", "con y sin rescate"),
          ("3", "Secciones 1 a 3", "nombre, diagramas, opciones"), ("4", "Secciones 4 y 5", "bugs y completar"),
          ("5", "Sección 6", "desde cero"), ("6", "Rescate y para llevar", "lo que más se repitió")]
for i, (a, quien, idea) in enumerate(agenda):
    y = 1.35 + i * 0.78
    caja(l.shapes, 8.05, y, 4.75, 0.64, PIZARRA, None, 0.08)
    caja(l.shapes, 8.05, y, 0.09, 0.64, ACENTOS[i], None, 0)
    texto(l.shapes, 8.3, y + 0.2, 0.45, 0.25, a, 12, ACENTOS[i], True)
    texto(l.shapes, 8.75, y + 0.2, 2.3, 0.25, quien, 12.5, BLANCO, True)
    texto(l.shapes, 10.95, y + 0.23, 1.75, 0.2, idea, 10, GRIS, alinear="r")

# =====================================================================================
# Cómo se calificó
l = m.lamina("Cómo se calificó", "El examen valía 100 créditos: calificación = créditos ÷ 10", notas=(
    "A y B valen 25 cada uno; la sección 6 vale 50 y es la única forma de llegar a 100. El rescate (secciones 7 a 9) "
    "era opcional: 9 preguntas de 5 créditos, pero sólo recupera hasta el 60 % de lo que faltó en la sección 6. "
    "Por eso sin escribir código propio el máximo era 8, y escribir más código nunca bajaba la calificación. "
    "Mensaje: las habilidades de un informático van más allá de escribir código desde cero (leer diagramas, "
    "reconocer patrones, corregir errores); las secciones 1 a 5 y el rescate muestran que el entendimiento existe, "
    "y lo que aún puede mejorar es la práctica de codificar desde cero."))
filas_ = [("1 · Nombre", "8", "2 preguntas de 4 créditos cada una", AZUL_CL),
          ("2 · Diagramas", "8", "2 preguntas de 4 créditos cada una", AZUL_CL),
          ("3 · Opciones", "9", "2 preguntas: 4 y 5 créditos", AZUL_CL),
          ("4 · Bugs", "12", "4 preguntas de 3 créditos cada una", MORADO_CL),
          ("5 · Completa", "13", "4 preguntas: 3, 3, 3 y 4 créditos", MORADO_CL),
          ("6 · Desde cero", "50", "5 preguntas: 6, 10, 11, 11 y 12 créditos", VERDE_CL)]
texto(l.shapes, 0.55, 1.5, 6.9, 0.3, "Las secciones 1 a 6 (suman 100)", 14, AZUL, True)
for i, (s, c, d, f) in enumerate(filas_):
    y = 1.9 + i * 0.62
    caja_texto(l.shapes, 0.55, y, 2.2, 0.52, s, 13, MARINO, f, None, True, "l")
    caja_texto(l.shapes, 2.8, y, 0.9, 0.52, c, 16, MARINO, f, None, True)
    texto(l.shapes, 3.85, y + 0.15, 3.7, 0.3, d, 12, TEXTO)
g = m.grupo(l)
tarjeta(g.shapes, 7.75, 1.5, 5.0, 2.35, "Rescate (secciones 7, 8 y 9): opcional",
        "9 preguntas de 5 créditos: bugs de orden, bugs de lógica y completar.\n\nRecupera **hasta el 60 %** de lo "
        "que te faltó en la sección 6.", AMBAR_CL, "FCD34D", AMBAR, 14, 12.5)
m.clic(l, g)
g = m.grupo(l)
tarjeta(g.shapes, 7.75, 4.05, 5.0, 2.35, "¿Por qué así en este examen?",
        "Las habilidades de un informático van **más allá** de escribir código desde cero. Por eso se añadieron "
        "secciones para demostrar que el **entendimiento** existe; simplemente, la **práctica** de codificar desde "
        "cero aún puede mejorar.", VERDE_CL, "86EFAC", VERDE, 14, 12.5)
m.clic(l, g)

# =====================================================================================
# Cómo nos fue
for archivo, titulo, sub, nota in [
        ("calificaciones_sin_rescate.png", "Cómo nos fue: sin el rescate", "Sólo las secciones 1 a 6",
         "Sólo se muestran los rangos de 6 en adelante. Sin el rescate, 2 sacaron 10."),
        ("calificaciones_con_rescate.png", "Cómo nos fue: con el rescate", "La calificación final del parcial",
         "Con el rescate el grupo se recorre a la derecha: varios pasaron de 8 a 9 y a 10. El rescate sirvió a "
         "quienes todavía no escriben todo el código desde cero.")]:
    l = m.lamina(titulo, sub, notas=nota)
    l.shapes.add_picture(str(RECURSOS / archivo), Inches(0.9), Inches(1.6), width=Inches(11.5))

# Las que más costaron
l = m.lamina("Las 5 preguntas que más costaron", "Sin contar el rescate · % del grupo que no obtuvo todos los "
             "créditos de la pregunta", notas=(
    "Tres de las cinco son de la sección 6 (desde cero) y dos de la sección 3 (opción múltiple con prueba de "
    "escritorio). Las veremos con calma en su lugar."))
top = [("contar_parejas_mismo_tiempo", "Sección 6 · desde cero", 62),
       ("obtener_mejor_flecha", "Sección 3 · opción múltiple", 42),
       ("obtener_atleta_mas_rapido", "Sección 6 · desde cero", 42),
       ("calcular_promedio_sin_mas_alta", "Sección 3 · opción múltiple", 38),
       ("calcular_calificacion_clavado", "Sección 6 · desde cero", 38)]
for i, (f, s, pct) in enumerate(top):
    y = 1.75 + i * 1.0
    texto(l.shapes, 0.55, y, 5.0, 0.35, f, 17, MARINO, True, "r", fuente=MONO)
    texto(l.shapes, 0.55, y + 0.4, 5.0, 0.3, s, 12, TENUE, alinear="r")
    caja(l.shapes, 5.8, y + 0.05, 6.0 * pct / 70, 0.62, AZUL, None, 0.04)
    texto(l.shapes, 5.9 + 6.0 * pct / 70, y + 0.2, 1.2, 0.35, f"{pct} %", 17, MARINO, True)


# =====================================================================================
# Pregunta por pregunta
def separador(numero, titulo, valor, color, nota=""):
    m.separador(f"SECCIÓN {numero}", titulo, valor, color, nota)


def lamina_pregunta(pid, titulo, subtitulo, notas, rescate=False):
    l = m.lamina(titulo, subtitulo, notas=notas)
    pastilla(l, pid, rescate)
    return l


# ---------------------------------------------------------------- 1 · Nombre
separador(1, "Ponle nombre a la función", "8 créditos (2 preguntas de 4 créditos cada una) · el nombre dice qué "
          "REGRESA la función", ACENTOS[0])

nombres_ = [
    ("nombrar-1", "1.1 · ¿Cómo se llama?", "lista_tiempos = [50, 48, 53]",
     [("obtener_tiempo_mas_lento", False, "Regresaría el **mayor**. Aquí `tiempo < mejor` se queda con el menor. "
       "(La eligieron 4)"),
      ("obtener_tiempo_mas_rapido", True, "Regresa el **menor** tiempo: el más rápido."),
      ("tiempo_mas_rapido", False, "No empieza con un verbo. (La eligieron 2)")],
     "**Truco**: en una carrera, «más rápido» = **MENOS** tiempo. El `<` deja en `mejor` el tiempo más chico.",
     "Error más común: leer «más» y pensar en el mayor. Hay que leer el `<` del código."),
    ("nombrar-2", "1.2 · ¿Cómo se llama?", "lista_saltos = [3, 0, 5, 0]",
     [("contar_saltos_nulos", True, "Regresa un **número**: cuántos saltos valen 0."),
      ("es_salto_nulo", False, "`es_…` regresaría `True` o `False`. (La eligió 1)"),
      ("obtener_saltos_nulos", False, "`obtener_…` regresaría los saltos (una lista). (La eligieron 4)")],
     "Un contador que empieza en 0 y suma 1 → el nombre empieza con **contar_**. Lo que cuenta: los saltos que "
     "valen 0 (**nulos**).",
     "Fíjate en el `return`: regresa `nulos`, un número, no una lista."),
]
for pid, titulo, entrada, opciones, clave, nota in nombres_:
    p = next(x for x in P["nombrar"] if x["correcta"] == opciones[[o[1] for o in opciones].index(True)][0])
    l = lamina_pregunta(pid, titulo, "Sección 1 · Ponle nombre a la función · 4 créditos", nota)
    texto(l.shapes, 0.55, 1.45, 6.4, 0.3, "Ejemplo de lo que recibe: `" + entrada + "`", 13, TEXTO)
    bloque(l.shapes, 0.55, 1.9, 6.4, sin_nombre(p["codigo"]), tam_para(p["codigo"], 6.4))
    marcas = m.grupo(l)
    for i, (nombre, ok, razon) in enumerate(opciones):
        y = 1.5 + i * 1.12
        caja_texto(l.shapes, 7.3, y, 5.45, 0.46, nombre, 15, MARINO, FONDO, BORDE, True, fuente=MONO)
        color, relleno = (VERDE, VERDE_CL) if ok else (ROJO, ROJO_CL)
        s = caja(marcas.shapes, 7.3, y, 5.45, 0.46, relleno, color, 0.06, grosor=2)
        _alfa(s, 45)
        texto(marcas.shapes, 7.3, y + 0.52, 5.45, 0.5, ("✓ " if ok else "✗ ") + razon, 12, color)
    m.clic(l, marcas)
    tarjeta_clic(l, 7.3, 4.9, 5.45, 1.55, "La clave", clave, AZUL_CL, "93C5FD", AZUL_OSC)

# ---------------------------------------------------------------- 2 · Diagramas
separador(2, "Encuentra los diagramas del código", "8 créditos (2 preguntas de 4 créditos cada una) · qué queda "
          "DENTRO del for y qué queda FUERA", ACENTOS[1])


def estructura(formas, x, y, w, filas):
    """Qué va antes del for, dentro del for, dentro del if y después (con los colores del diagrama de flujo)."""
    colores = {"Antes del for": ("DBEAFE", "1E3A8A"), "Dentro del for": ("DCFCE7", "166534"),
               "Dentro del if": ("FEF3C7", "92400E"), "Después del for": ("EDE9FE", "5B21B6")}
    for i, (donde, que) in enumerate(filas):
        relleno, color = colores[donde]
        yy = y + i * 0.62
        caja_texto(formas, x, yy, 1.85, 0.52, donde, 12, color, relleno, None, True)
        caja_texto(formas, x + 1.95, yy, w - 1.95, 0.52, que, 11, MARINO, BLANCO, BORDE, alinear="l", fuente=MONO)


diagramas_ = [
    ("diagrama-1", "2.1 · obtener_pais_con_mas_medallas",
     [("Antes del for", "mejor = lista_paises[0]"), ("Dentro del for", 'if pais["medallas"] > mejor["medallas"]'),
      ("Dentro del if", "mejor = pais"), ("Después del for", 'nombre_pais = mejor["pais"] y return')],
     "Los diagramas equivocados decían:\n• `nombre_pais` **dentro del if** (la eligieron 2): si el primer país es el "
     "mejor, el if nunca se cumple y `nombre_pais` no existe.\n• `mejor = pais` **fuera del if**: se quedaría "
     "siempre con el último país.",
     "La eligió bien casi todo el grupo (24 de 26)."),
    ("diagrama-2", "2.2 · contar_marcas_mejoradas",
     [("Antes del for", "mejoras = 0"), ("Dentro del for", "if lista_tiempos[i] < lista_tiempos[i - 1]"),
      ("Dentro del if", "mejoras = mejoras + 1"), ("Después del for", "return mejoras")],
     "Los diagramas equivocados decían:\n• `mejoras = 0` **dentro del for** (la eligieron 5): el contador vuelve a 0 "
     "en cada vuelta.\n• `return` **dentro del for** (la eligió 1): termina en la primera vuelta.",
     "Truco: un nadador MEJORA cuando su tiempo BAJA (<), comparando con el tiempo anterior (i - 1)."),
]
for pid, titulo, filas, confusion, nota in diagramas_:
    p = P["diagrama"][int(pid[-1]) - 1]
    l = lamina_pregunta(pid, titulo, "Sección 2 · Encuentra los diagramas del código · 4 créditos", nota)
    texto(l.shapes, 0.55, 1.45, 6.4, 0.3, "Ejemplo de lo que recibe:", 12, TENUE)
    texto(l.shapes, 0.55, 1.7, 6.4, 0.5, "`" + p["entrada"] + "`", 11, TEXTO)
    bloque(l.shapes, 0.55, 2.35, 6.4, p["correcta"], tam_para(p["correcta"], 6.4))
    g = m.grupo(l)
    texto(g.shapes, 7.3, 1.45, 5.45, 0.3, "El diagrama correcto tiene esta forma", 14, AZUL, True)
    estructura(g.shapes, 7.3, 1.85, 5.45, filas)
    m.clic(l, g)
    tarjeta_clic(l, 7.3, 4.45, 5.45, 2.55, "Lo que confundió", confusion, ROJO_CL, "FCA5A5", ROJO, 12.5)

# ---------------------------------------------------------------- 3 · Opciones
separador(3, "Problema con opción múltiple", "9 créditos (2 preguntas: 4 y 5 créditos) · la prueba de escritorio "
          "con el caso raro decide", ACENTOS[2])

# Las tres opciones casi no cambian: se muestra lo que distingue a cada una; al clic, cuál es la correcta (con su
# código completo) y por qué fallan las otras; al segundo clic, la prueba de escritorio con el caso raro.
opciones_ = [
    ("problema_opciones-1", "3.1 · calcular_promedio_sin_mas_alta", "4 créditos",
     "Se quita **una sola vez** la calificación más alta y se promedian las que quedan.\n`[7, 9, 8]` → se quita el "
     "`9` → `(7 + 8) / 2 = 7.5`",
     [("Suma todo, resta la más alta y divide entre `len - 1`", True,
       "Quita la más alta **una sola vez** y divide entre las que quedan."),
      ("Busca la más alta y suma sólo las que son `!= mayor`", False,
       "Quita **todas** las que valen lo mismo que la más alta. (La eligieron 2)"),
      ("Suma todo, resta la más alta y divide entre `len`", False,
       "Divide entre **todas**, aunque una ya no cuenta. (La eligieron 8)")],
     "Con `[8, 10, 10]` (la más alta se repite):\n• Correcta: `(28 - 10) / 2 = 9.0`\n• Suma sólo `!= mayor`: "
     "`8 / 1 = 8.0`\n• Divide entre `len`: `18 / 3 = 6.0`",
     "Con [7, 9, 8] las tres opciones parecen razonables; el caso que las separa es [8, 10, 10] (la más alta se "
     "repite). La más elegida de las incorrectas fue dividir entre len."),
    ("problema_opciones-2", "3.2 · obtener_mejor_flecha", "5 créditos",
     "**La mejor flecha es la de menor distancia.** Regresa su **índice**; si hay empate, el de la primera.\n"
     "`[5, 2, 8]` → `1`",
     [("`if lista_distancias[i] < lista_distancias[mejor]:`", True,
       "Se queda con la **menor** y, en un empate, con la **primera**."),
      ("`if lista_distancias[i] > lista_distancias[mejor]:`", False,
       "Se queda con la flecha **más lejana**. (La eligieron 5)"),
      ("`if lista_distancias[i] <= lista_distancias[mejor]:`", False,
       "En un empate se queda con la **última**. (La eligieron 6)")],
     "Con `[4, 1, 1]` (empate entre las flechas 1 y 2):\n• `<` → `1` (la primera)\n• `<=` → `2` (la última)\n"
     "• `>` → `0` (la más lejana)",
     "Dos trampas: «mejor» = MENOR distancia, y el empate (< contra <=). Fue la pregunta de opciones con menos "
     "aciertos (15 de 26)."),
]
for pid, titulo, cred, enunciado, opciones, escritorio, nota in opciones_:
    p = P["problema_opciones"][int(pid[-1]) - 1]
    l = lamina_pregunta(pid, titulo, f"Sección 3 · Problema con opción múltiple · {cred}", nota)
    regla(l, enunciado, w=12.2)
    texto(l.shapes, 7.55, 2.2, 5.2, 0.3, "Lo que distingue a cada opción", 14, TENUE, True)
    veredictos = m.grupo(l)
    for i, (distingue, ok, razon) in enumerate(opciones):
        y = 2.6 + i * 1.45
        caja(l.shapes, 7.55, y, 5.2, 1.3, FONDO, BORDE)
        texto(l.shapes, 7.75, y + 0.12, 4.8, 0.5, distingue, 13, MARINO, color_codigo=AZUL_OSC)
        color, relleno = (VERDE, VERDE_CL) if ok else (ROJO, ROJO_CL)
        s = caja(veredictos.shapes, 7.55, y, 5.2, 1.3, relleno, color, 0.06, grosor=2)
        _alfa(s, 40)
        texto(veredictos.shapes, 7.75, y + 0.72, 4.8, 0.5, ("✓ " if ok else "✗ ") + razon, 12.5, color)
    correcta = p["opciones"][0]
    tam = tam_para(correcta, 6.75, 14)
    texto(veredictos.shapes, 0.55, 2.2, 6.75, 0.3, "La correcta", 14, VERDE, True)
    bloque(veredictos.shapes, 0.55, 2.55, 6.75, correcta, tam)
    m.clic(l, veredictos)
    g = m.grupo(l)
    alto = len(correcta.rstrip().split("\n")) * alto_linea(tam) + 0.65
    tarjeta(g.shapes, 0.55, 2.65 + alto, 6.75, 6.95 - (2.65 + alto), "Prueba de escritorio con el caso raro",
            escritorio, AZUL_CL, "93C5FD", AZUL_OSC, 15, 13)
    m.clic(l, g)


# ---------------------------------------------------------------- láminas de código (bugs y completar)
def lamina_codigo(pid, titulo, subtitulo, enunciado, fuente, renglon, correccion, clave, nota, rescate=False,
                  color_barra=ROJO, titulo_correccion="La corrección", y_codigo=2.45):
    l = lamina_pregunta(pid, titulo, subtitulo, nota, rescate)
    regla(l, enunciado)
    tam = tam_para(fuente, 6.75)
    y0, _ = bloque(l.shapes, 0.55, y_codigo, 6.75, fuente, tam)
    g = m.grupo(l)
    for k in ([renglon] if isinstance(renglon, int) else renglon):
        barra(g.shapes, 0.55 + 0.1, y0, k, 6.6, color_barra, tam)
    tarjeta(g.shapes, 7.55, 1.45, 5.2, 2.0, titulo_correccion, correccion, VERDE_CL, "86EFAC", VERDE, 16, 14)
    m.clic(l, g)
    tarjeta_clic(l, 7.55, 3.65, 5.2, 2.95, "La clave", clave, AZUL_CL, "93C5FD", AZUL_OSC)
    return l


separador(4, "Encuentra el bug", "12 créditos (4 preguntas de 3 créditos cada una) · el orden está bien, UN "
          "dato está mal: una comparación, una llave o un rango", ACENTOS[3])
bugs_ = [
    ("bug_logica-1", "4.1 · obtener_mejor_tiempo",
     "**En natación, el mejor tiempo es el menor.** Con `[52, 49, 50]` se esperaba `49`, pero regresa `52`.", 4,
     "Renglón 4: `if tiempo < mejor:`",
     "«Mejor» en natación = **menor** tiempo → `<`.\n\nPista: regresa `52`, el **más grande**: la comparación está "
     "al revés.", "Todo el grupo la resolvió (26 de 26)."),
    ("bug_logica-2", "4.2 · obtener_atleta_mas_fuerte",
     'Regresa el `"nombre"` del atleta que levantó **más** `"kilos"`. Con Ana (180) y Beto (175) se esperaba '
     '`"Ana"`, pero regresa `180`.', 6,
     'Renglón 6: `nombre_atleta = mejor["nombre"]`',
     'La comparación usa `"kilos"` y está bien; lo que se **regresa** es el `"nombre"`.\n\nPista: regresa `180`, '
     'un número de kilos, cuando se pedía un nombre.',
     'Errores vistos: cambiar también la llave del if (mejor["nombre"]) o el > por <. Sólo había UN dato mal.'),
    ("bug_logica-3", "4.3 · contar_hoyos_bajo_par",
     "**Bajo par = menos golpes que el par** (igualarlo no cuenta). Con `[3, 4, 5, 2]` y `par = 4` se esperaba `2`, "
     "pero regresa `3`.", 4, "Renglón 4: `if golpes < par:`",
     "«Bajo par» es **menos** golpes, sin igualar: `<`, no `<=`.\n\nPista: sobra **uno**, el hoyo de 4 golpes "
     "(igual al par).", "Errores vistos: golpes == par, o hoyos - 1. El bug era el igual de <=."),
    ("bug_logica-4", "4.4 · contar_parejas_mismo_pais",
     'Cuenta las **parejas distintas** del mismo país (cada pareja una vez, nadie consigo mismo). Con '
     '`["MEX", "USA", "MEX"]` se esperaba `1`, pero regresa `5`.', 4,
     "Renglón 4: `for j in range(i + 1, len(lista_paises), 1):`",
     "Con `j` desde 0, cada atleta se compara **consigo mismo** (+3) y cada pareja se cuenta **dos veces** (+2): "
     "1 → 5.\n\n`j` empieza en `i + 1`: sólo los que van **después** de `i`.",
     "Errores vistos: range(1, …) o range(i, …). 3 no la contestaron. Es el mismo molde de las parejas de la "
     "sección 5 y de la 6.5."),
]
for pid, titulo, enunciado, renglon, correccion, clave, nota in bugs_:
    p = P["bug_logica"][int(pid[-1]) - 1]
    lamina_codigo(pid, titulo, "Sección 4 · Encuentra el bug · 3 créditos", enunciado, p["codigo"], renglon,
                  correccion, clave, nota)

separador(5, "Completa el código", "13 créditos (4 preguntas: 3, 3, 3 y 4 créditos) · sólo los renglones con ✏️",
          ACENTOS[4])
completa_ = [
    ("escribe_guiado-1", "5.1 · sumar_calificaciones", "3 créditos",
     "Acumula en la variable `total` la suma de todas las calificaciones de `lista_calificaciones`.", 4,
     "`total = total + calificacion`",
     "Un acumulador: empieza en 0 **antes** del for y dentro del for se le suma cada elemento.",
     "24 de 26. Es la pieza de la suma que se usa en 6.3 (clavados)."),
    ("escribe_guiado-2", "5.2 · obtener_calificacion_mas_baja", "3 créditos",
     "Guarda en la variable `menor` la calificación **más baja** de `lista_calificaciones`.", 4,
     "`if calificacion < menor:`\n`    menor = calificacion`",
     "Un if **dentro** del for, con `<` porque se busca la más **baja**.\n\nOjo: el renglón ✏️ se reemplaza; "
     "una letra suelta (`return menord`) rompe todo el código.",
     "Errores vistos: > en vez de <, y letras sueltas al final del código (menord) que lo rompen. 3 no la "
     "contestaron."),
    ("escribe_guiado-3", "5.3 · obtener_bote_mas_veloz", "3 créditos",
     '**El bote más veloz es el que hace menos tiempo.** Cada bote es un diccionario como '
     '`{"bote": "México", "tiempo": 410}`.', 4,
     '`if bote["tiempo"] < mejor["tiempo"]:`\n`    mejor = bote`',
     'Se comparan los `"tiempo"` (no los diccionarios completos) con `<`, y se guarda el **bote completo** en '
     '`mejor`: el nombre se saca después del for.',
     'Error visto: if bote < mejor (comparar diccionarios completos). Truco: más veloz = MENOS tiempo.'),
    ("escribe_guiado-4", "5.4 · contar_parejas_mismo_deporte", "4 créditos",
     "Cuenta las **parejas distintas** de atletas del mismo deporte (cada pareja una vez, nadie consigo mismo).", 4,
     "`for j in range(i + 1, len(lista_deportes), 1):`",
     "El for de `j` empieza en `i + 1`: compara a cada atleta sólo con los que van **después**.\n\nEs la "
     "corrección del bug de 4.4.",
     "Errores vistos: range(0, …) o range(1, …) para j, y comas o paréntesis faltantes. 3 no la contestaron."),
]
for pid, titulo, cred, enunciado, renglon, linea, clave, nota in completa_:
    p = P["escribe_guiado"][int(pid[-1]) - 1]
    lamina_codigo(pid, titulo, f"Sección 5 · Completa el código · {cred}", enunciado,
                  corto(p["plantilla"]), renglon, linea, clave, nota, color_barra=VERDE,
                  titulo_correccion="Se escribe en el renglón ✏️")

# ---------------------------------------------------------------- 6 · Desde cero
separador(6, "Escribe tu solución desde cero", "50 créditos (5 preguntas: 6, 10, 11, 11 y 12 créditos) · las piezas "
          "estaban en las secciones 1 a 5", ACENTOS[5])
cero_ = [
    ("escribe_completo-1", "6.1 · contar_calificaciones_perfectas", "6 créditos",
     "Regresa **cuántas** calificaciones de `lista_calificaciones` son un `10`.\n`[10, 9, 10, 8]` → `2`",
     "**Pieza:** el contador de `contar_saltos_nulos` (1.2), comparando con `10` en lugar de `0`.",
     "• Contador que suma **2** en vez de 1.\n• `return` dentro del for.",
     "22 de 26. Es copiar el molde de 1.2."),
    ("escribe_completo-2", "6.2 · obtener_tiempo_mas_lento", "10 créditos",
     "Regresa el tiempo del corredor **más lento** de `lista_tiempos`.\n`[50, 53, 49]` → `53`",
     "**Pieza:** el mejor tiempo de 4.1 con la comparación **al revés**: el más lento hace **MÁS** tiempo (`>`).",
     "• `return` **dentro del for** (3 casos): con `[50, 53, 49]` funciona por suerte, pero falla si el primero es "
     "el más lento.",
     "20 de 26. Los tres casos de return dentro del for pasaron el ejemplo pero no las pruebas avanzadas."),
    ("escribe_completo-3", "6.3 · calcular_calificacion_clavado", "11 créditos",
     "Se quita **una sola vez** la más alta y **una sola vez** la más baja, y se promedian las que quedan.\n"
     "`[6, 8, 10, 10, 7]` → quedan `8, 10, 7` → `25 / 3`",
     "**Piezas:** la suma (5.1), el mayor y el menor (4.1 y 5.2) y el promedio sin la más alta (3.1): "
     "`(total - mayor - menor) / (len - 2)`.",
     "• Quitar **todas** las que valen lo mismo (`!= mayor`), como la opción equivocada de 3.1.\n• `return` "
     "dentro del for.",
     "16 de 26; 3 no la contestaron. El error de != mayor es exactamente la opción 2 de la pregunta 3.1."),
    ("escribe_completo-4", "6.4 · obtener_atleta_mas_rapido", "11 créditos",
     'Regresa el `"nombre"` del atleta **más rápido** (si empatan, el primero). Cada atleta: '
     '`{"nombre": "Ana", "tiempo": 12}`.',
     '**Pieza:** el bote más veloz de 5.3: comparar `["tiempo"]` con `<`, guardar el diccionario completo y sacar '
     'el `["nombre"]` **después** del for.',
     '• 7 no la contestaron.\n• `return` dentro del for.\n• `for atleta["tiempo"] in …` (la llave va al usarla, '
     'no en el for).',
     "15 de 26; 7 no la contestaron. Es casi idéntica a 5.3 (bote más veloz), que sí resolvieron 20."),
    ("escribe_completo-5", "6.5 · contar_parejas_mismo_tiempo", "12 créditos",
     'Cuenta las **parejas distintas** de nadadores con **el mismo** `"tiempo"`. Cada nadador: '
     '`{"nombre": "Ana", "tiempo": 52}`.',
     '**Piezas:** las parejas de 4.4 y 5.4 (`j` desde `i + 1`) + comparar la llave: '
     '`lista_atletas[i]["tiempo"] == lista_atletas[j]["tiempo"]`.',
     '• 8 no la contestaron.\n• Comparar los diccionarios completos (`lista_atletas[i] == lista_atletas[j]`).\n'
     '• `return` dentro del for.',
     "La que más costó: 10 de 26. Juntaba dos índices y diccionarios."),
]
for pid, titulo, cred, enunciado, piezas, errores, nota in cero_:
    p = P["escribe_completo"][int(pid[-1]) - 1]
    l = lamina_pregunta(pid, titulo, f"Sección 6 · Desde cero · {cred}", nota)
    regla(l, enunciado, w=12.2)
    # El código a todo el ancho, lo más grande que quepa dejando lugar abajo para las dos tarjetas
    n = len(p["solucion"].rstrip().split("\n"))
    tam = min(tam_para(p["solucion"], 12.2), int((5.35 - 2.45 - 0.64) * 72 / (1.13 * n) * 2) / 2)
    g = m.grupo(l)
    _, h = bloque(g.shapes, 0.55, 2.45, 12.2, p["solucion"], tam)
    m.clic(l, g)
    y = 2.45 + h + 0.15
    tarjeta_clic(l, 0.55, y, 6.0, 7.0 - y, "De dónde salía", piezas, AZUL_CL, "93C5FD", AZUL_OSC, 13)
    tarjeta_clic(l, 6.75, y, 6.0, 7.0 - y, "Lo que más se repitió", errores, ROJO_CL, "FCA5A5", ROJO, 13)

# La prueba de escritorio de 6.5 (la que más costó)
l = m.lamina("6.5 · Prueba de escritorio: ¿qué parejas se comparan?",
             'lista_atletas = [{"nombre": "Ana", "tiempo": 52}, {"nombre": "Beto", "tiempo": 54}, '
             '{"nombre": "Caro", "tiempo": 52}]', notas=(
    "Con j desde i + 1 se comparan sólo 3 parejas: (0, 1), (0, 2) y (1, 2). Nadie se compara consigo mismo y cada "
    "pareja aparece una sola vez. Sólo Ana y Caro tienen el mismo tiempo: 1 pareja."))
encab = [("Paso", 1.0), ("i", 0.8), ("j", 0.8), ('lista_atletas[i]["tiempo"]', 3.2),
         ('lista_atletas[j]["tiempo"]', 3.2), ("¿Iguales?", 1.4), ("parejas", 1.4)]
xx = 0.55
for t, w in encab:
    caja_texto(l.shapes, xx, 1.6, w, 0.42, t, 12, BLANCO, MARINO, None, True, redondeo=0, fuente=MONO if "[" in t else SANS)
    xx += w
pasos = [("1", "0", "1", "52  (Ana)", "54  (Beto)", "No", "0"), ("2", "0", "2", "52  (Ana)", "52  (Caro)", "Sí", "1"),
         ("3", "1", "2", "54  (Beto)", "52  (Caro)", "No", "1")]
for k, fila in enumerate(pasos):
    g = m.grupo(l)
    xx = 0.55
    for (t, w), valor in zip(encab, fila):
        caja_texto(g.shapes, xx, 2.02 + k * 0.5, w, 0.5, valor, 14, AZUL if valor == "Sí" else MARINO,
                   VERDE_CL if fila[5] == "Sí" else BLANCO, BORDE, valor == "Sí", redondeo=0,
                   fuente=MONO if valor[:1].isdigit() else SANS)
        xx += w
    m.clic(l, g)
tarjeta_clic(l, 0.55, 3.85, 12.2, 1.2, "Resultado: 1 pareja",
             "Sólo 3 comparaciones: `(0, 1)`, `(0, 2)` y `(1, 2)`. Con `j` desde `i + 1` nadie se compara consigo "
             "mismo y cada pareja aparece **una sola vez**.", VERDE_CL, "86EFAC", VERDE, 13)
tarjeta_clic(l, 0.55, 5.25, 12.2, 1.2, "Si comparas los diccionarios completos",
             "`{\"nombre\": \"Ana\", \"tiempo\": 52} == {\"nombre\": \"Caro\", \"tiempo\": 52}` es **False**: los "
             "nombres son distintos. Hay que comparar sólo la llave `[\"tiempo\"]`.", ROJO_CL, "FCA5A5", ROJO, 13)

# ---------------------------------------------------------------- Rescate
m.separador("RESCATE · SECCIONES 7, 8 Y 9", "Rescate (opcional)", "9 preguntas de 5 créditos cada una · recuperaba "
            "hasta el 60 % de lo que faltó en la sección 6", "FBBF24")

orden_ = [
    ("bug_orden-1", "7.1 · sumar_medallas",
     'Acumula en la variable `total` la suma de las `"medallas"`. Con México (5) y Japón (20) se esperaba `25`, pero '
     'regresa `20`.', 3, "`total = 0` va **antes** del for (subirlo un renglón y quitarle la sangría).",
     "Dentro del for, `total` vuelve a 0 en cada país y sólo queda el **último**: por eso regresa `20`."),
    ("bug_orden-2", "7.2 · contar_marcas_record",
     "Cuenta los saltos **mayores** que `record`. Con `[8.1, 8.5, 8.9]` y `record = 8.3` se esperaba `2`, pero "
     "regresa `0`.", 6, "El `return` va **después** del for: se le quita una sangría.",
     "Dentro del for, la función termina en la **primera vuelta** (8.1 no rompe el récord → `0`)."),
    ("bug_orden-3", "7.3 · obtener_tiempos_clasificados",
     "**Clasifican los tiempos menores a 50.** Con `[48, 52, 49]` se esperaba `[48, 49]`, pero regresa `[49]`.", 3,
     "`lista_clasificados = []` va **antes** del for.",
     "Dentro del for, la lista se **vacía** en cada vuelta y sólo queda lo del último tiempo."),
]
for pid, titulo, enunciado, renglon, correccion, clave in orden_:
    p = P["bug_orden"][int(pid[-1]) - 1]
    lamina_codigo(pid, titulo, "Sección 7 · Rescate: bugs de orden · 5 créditos", enunciado, p["codigo"], renglon,
                  correccion, clave, f"{BIEN[pid][0]} de {BIEN[pid][1]} que la intentaron.", rescate=True)

logica_r = [
    ("bug_logica_rescate-1", "8.1 · sumar_medallas_de_oro",
     'Suma las medallas de **oro**. Cada país: `{"pais": "México", "oro": 2, "plata": 3}`. Se esperaba `7`, pero '
     'regresa `4`.', 4, 'Renglón 4: `total = total + pais["oro"]`',
     'La llave es `"oro"`, no `"plata"`. Pista: `4 = 3 + 1`, justo la plata.'),
    ("bug_logica_rescate-2", "8.2 · obtener_esgrimista_ganador",
     '**Gana quien recibió menos toques.** Con Ana (3) y Beto (5) se esperaba `"Ana"`, pero regresa `"Beto"`.', 4,
     'Renglón 4: `if esgrimista["toques"] < ganador["toques"]:`',
     "Truco: aquí **ganar = MENOS** toques → `<`."),
    ("bug_logica_rescate-3", "8.3 · sumar_puntos_rutinas",
     "Suma **todas** las rutinas recorriendo los índices. Con `[8, 9, 7]` se esperaba `24`, pero regresa `16`.", 3,
     "Renglón 3: `for i in range(0, len(lista_puntos)):`",
     "El primer índice es **0**: con `range(1, …)` se salta la primera rutina (`24 - 8 = 16`).\n\nErrores vistos: "
     "cambiar `lista_puntos[i]` por `lista_puntos[1]` o por `i`."),
]
for pid, titulo, enunciado, renglon, correccion, clave in logica_r:
    p = P["bug_logica_rescate"][int(pid[-1]) - 1]
    lamina_codigo(pid, titulo, "Sección 8 · Rescate: bugs de lógica · 5 créditos", enunciado, p["codigo"], renglon,
                  correccion, clave, f"{BIEN[pid][0]} de {BIEN[pid][1]} que la intentaron.", rescate=True)

feature_ = [
    ("escribe_feature-1", "9.1 · sumar_puntos_ronda", "Acumula en la variable `total` la suma de `lista_puntos`, pero "
     "falta un renglón.", 2, "`total = 0`", "Un acumulador **empieza en 0** antes del for. Sin ese renglón, "
     "`total = total + puntos` falla: `total` no existe."),
    ("escribe_feature-2", "9.2 · contar_tiempos_bajo_record", "**Un tiempo rompe el récord si es menor que el récord** "
     "(igualarlo no cuenta). Acumula en `cantidad` cuántos lo rompen.", 4,
     "`if tiempo < record:`\n`    cantidad = cantidad + 1`",
     "Truco: romper un récord **de tiempo** es hacer **MENOS** tiempo → `<`.\n\nErrores vistos: `>` (3 casos) y "
     "sumar sin el if."),
    ("escribe_feature-3", "9.3 · obtener_nombres_medallistas", "**Ganan medalla los lugares 1, 2 y 3.** Agrega a "
     '`lista_nombres` el `"nombre"` de cada medallista.', 5, '`lista_nombres.append(atleta["nombre"])`',
     'Se agrega el `"nombre"` (un texto), no el diccionario.\n\nErrores vistos: `atleta.append(lista_nombres)` (al '
     'revés) y `lista_nombres = [...]` (borra lo anterior en cada vuelta).'),
]
for pid, titulo, enunciado, renglon, linea, clave in feature_:
    p = P["escribe_feature"][int(pid[-1]) - 1]
    lamina_codigo(pid, titulo, "Sección 9 · Rescate: completa el código · 5 créditos", enunciado,
                  corto(p["plantilla"]), renglon, linea, clave,
                  f"{BIEN[pid][0]} de {BIEN[pid][1]} que la intentaron.", rescate=True, color_barra=VERDE,
                  titulo_correccion="Se escribe en el renglón ✏️")

# =====================================================================================
# Para llevar
l = m.oscura(notas=(
    "Lo que más se repitió en todo el examen. El return dentro del for apareció en 6.1, 6.2, 6.3, 6.4 y 6.5. Las "
    "letras sueltas al final (return menord, return parejasd, totalh) hicieron que código correcto valiera 0: "
    "con ▶ Probar se habría visto el error."))
texto(l.shapes, 0.8, 0.55, 11, 0.6, "Para llevar", 30, BLANCO, True)
llevar = [("El return va después del for", "Dentro del for, la función termina en la primera vuelta. Fue el error "
           "más repetido de la sección 6."),
          ("Lee el truco", "Más rápido, mejor tiempo, récord, mejor flecha, gana con menos toques: todos son el "
           "**MENOR** → `<`."),
          ("Parejas: j desde i + 1", "`for j in range(i + 1, len(lista), 1)`: nadie consigo mismo y cada pareja "
           "una sola vez."),
          ("Diccionarios: la llave", 'Compara `["tiempo"]`, no el diccionario completo; regresa la llave que piden '
           '(`["nombre"]`).'),
          ("Empates: < o <=", "`<` se queda con el primero; `<=`, con el último. Revisa qué pide el enunciado."),
          ("Antes de enviar: ▶ Probar", "Una letra suelta (`return menord`) hace que todo el código valga 0.")]
for i, (t, c) in enumerate(llevar):
    x = 0.8 + (i % 3) * 3.95
    y = 1.6 + (i // 3) * 2.05
    caja(l.shapes, x, y, 3.75, 1.8, PIZARRA, None, 0.08)
    texto(l.shapes, x + 0.22, y + 0.2, 3.3, 0.3, t, 14, ACENTOS[i], True)
    texto(l.shapes, x + 0.22, y + 0.6, 3.3, 1.1, c, 12.5, "E2E8F0", color_codigo="93C5FD")
texto(l.shapes, 0.8, 5.95, 11.7, 0.8, "En la plataforma ya puedes ver tus respuestas, la correcta y la explicación "
      "de cada pregunta (Mis simulaciones).", 16, "CBD5E1", alinear="c")

nombre = "Clase_25_Parte_1_3_Dic_2026_Resolucion_Parcial_2"
salida = carpeta / (nombre + ".pptx")
m.guardar(str(salida))
notas_json = carpeta_notas / (nombre + ".notas.json")
notas_json.write_text(json.dumps(m.notas, ensure_ascii=False, indent=1))
notas_json.with_suffix(".gifs.json").write_text(json.dumps(m.gifs, ensure_ascii=False))
print(len(m.prs.slides), "láminas ·", m.clics_totales(), "clics →", salida)
