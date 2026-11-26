"""Clase 23 · Jueves 26 de noviembre de 2026 · Aula. Dos presentaciones:
Parte 1: P, NP y NP-completo, con la noticia de la semana (la demostración de la hipótesis de Riemann
verificada en Lean y el rumor de P = NP; VP ≠ VNP se revela hasta el «Para llevar»).
Parte 2: vistazo al mundo laboral (GitHub) y dos índices (dos for sobre la misma lista y listas de listas),
que no alcanzó a verse bien en el laboratorio.

    python3 herramientas/clase_23.py sesiones/11_26 [carpeta_notas]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from presentaciones import *  # noqa: E402,F403



def encabezados(formas, x, y, columnas, alto=0.34, relleno=MARINO, color=BLANCO, tam=11):
    """columnas: lista de (texto, ancho)."""
    xx = x
    for t, w in columnas:
        caja_texto(formas, xx, y, w, alto, t, tam, color, relleno, None, True, redondeo=0)
        xx += w


def renglon(formas, x, y, celdas, alto=0.34, relleno=BLANCO, tam=11.5, colores=None, negritas=None,
            alinear=None, mono=()):
    xx = x
    for k, (t, w) in enumerate(celdas):
        caja_texto(formas, xx, y, w, alto, t, tam, (colores or {}).get(k, TEXTO), relleno, BORDE,
                   (negritas or {}).get(k, False), alinear=(alinear or {}).get(k, "c"),
                   fuente=MONO if k in mono else SANS, redondeo=0)
        xx += w


def cajitas(formas, x, y, valores, lado=0.62, tam=15, indices=True, resaltar=(), relleno_res=AMBAR_CL,
            borde_res=AMBAR, color_indice=TENUE):
    """Una lista dibujada como cajas, con su índice arriba."""
    for k, v in enumerate(valores):
        r = k in resaltar
        caja_texto(formas, x + k * lado, y, lado, lado, str(v), tam, MARINO, relleno_res if r else BLANCO,
                   borde_res if r else "CBD5E1", r, fuente=MONO, redondeo=0, grosor=2 if r else 1)
        if indices:
            texto(formas, x + k * lado, y - 0.27, lado, 0.22, str(k), 11, AZUL if r else color_indice, True, "c",
                  fuente=MONO)


carpeta = Path(sys.argv[1])
carpeta.parent.mkdir(parents=True, exist_ok=True)
carpeta.mkdir(exist_ok=True)
carpeta_notas = Path(sys.argv[2]) if len(sys.argv) > 2 else carpeta


def guardar_mazo(mazo, nombre):
    salida = carpeta / (nombre + ".pptx")
    mazo.guardar(str(salida))
    notas_json = carpeta_notas / (nombre + ".notas.json")
    notas_json.write_text(json.dumps(mazo.notas, ensure_ascii=False, indent=1))
    notas_json.with_suffix(".gifs.json").write_text(json.dumps(mazo.gifs, ensure_ascii=False))
    print(len(mazo.prs.slides), "láminas ·", mazo.clics_totales(), "clics →", salida)


# =====================================================================================
# PARTE 1 · P, NP y NP-completo
# =====================================================================================
m = Mazo()
m.gifs = []

# =====================================================================================
# 1 · Portada
l = m.oscura(notas=(
    "P, NP y NP-completo: el problema del milenio de la computación, que esta semana está en todas las "
    "redes. Empezamos por la noticia y terminamos con un ejercicio para clasificar problemas."))
texto(l.shapes, 0.8, 2.0, 7.0, 1.4, '¿Qué tan difícil\nes un problema?', 40, BLANCO, True)
texto(l.shapes, 0.8, 3.55, 7.0, 0.5, 'P, NP y NP-completo', 16, "CBD5E1")
texto(l.shapes, 0.8, 4.45, 7.0, 0.3, "Clase 23 · Jueves 26 de noviembre de 2026 · Aula", 16, GRIS)
agenda = [('1', 'Noticia tech', 'Riemann, P = NP'), ('2', 'Resolver vs verificar', 'rápido o explosivo'), ('3', 'P y NP', 'resolver y verificar'), ('4', 'NP-completo', 'representar a todos'), ('5', '¿Qué se busca demostrar?', 'y por qué importa'), ('6', 'Ejercicio', '¿P, NP o NP-completo?')]
for i, (a, quien, idea) in enumerate(agenda):
    y = 1.35 + i * 0.78
    caja(l.shapes, 8.05, y, 4.75, 0.64, PIZARRA, None, 0.08)
    caja(l.shapes, 8.05, y, 0.09, 0.64, ACENTOS[i], None, 0)
    texto(l.shapes, 8.3, y + 0.2, 0.45, 0.25, a, 12, ACENTOS[i], True)
    texto(l.shapes, 8.75, y + 0.2, 2.3, 0.25, quien, 12.5, BLANCO, True)
    texto(l.shapes, 10.95, y + 0.23, 1.75, 0.2, idea, 10, GRIS, alinear="r")

# =====================================================================================
# 2 · Noticia tech
l = m.lamina("Noticia tech", "Esta semana: una inteligencia artificial ayudó a demostrar la hipótesis de Riemann, "
             "y en redes corre el rumor de que también se demostró P = NP.", notas=(
    "La hipótesis de Riemann la planteó Bernhard Riemann (matemático alemán) en 1859. La función zeta suma "
    "1 + 1/2ˢ + 1/3ˢ + …, donde s es un número complejo (parte real en el eje horizontal, parte imaginaria en el "
    "vertical). Los ceros «no triviales» están en la franja entre 0 y 1; la hipótesis dice que todos están en la "
    "línea de en medio (parte real ½). Los primeros están a alturas 14.13, 21.02, 25.01, 30.42, 32.94; con "
    "computadora se han revisado más de 10 billones (10¹³), todos en la línea. Por qué importa: los ceros "
    "controlan qué tan regular es la cantidad de primos hasta x; cientos de teoremas suponen que la hipótesis es "
    "cierta. El 20 de noviembre Levent Alpöge (matemático, investigador de Anthropic) publicó una demostración "
    "construida con Claude y escrita en Lean. El 21 de noviembre el Lean FRO y la iniciativa Mathlib certificaron "
    "que la demostración es correcta: 175,187 archivos (unos 17 millones de líneas). Falta una explicación en "
    "lenguaje humano y el Clay Institute todavía no cambia su lista. El rumor de P = NP: un post con 270 mil "
    "vistas. Dejarlo como pregunta abierta: se resuelve en el «Para llevar» del final. Aclarar que la plataforma "
    "del curso se hace con ayuda de Claude."))
datos = [("20 NOV", "Hipótesis de Riemann", "Levent Alpöge (matemático, investigador de Anthropic) publicó una "
          "demostración hecha con ayuda de la IA Claude.", BLANCO),
         ("21 NOV", "La revisó una computadora", "Un programa revisó cada paso: no tiene huecos. Son 175 mil "
          "archivos. Falta una explicación que un humano pueda leer.", VERDE_CL),
         ("EL RUMOR", "¿Ya se demostró P = NP?", "Un post viral (270 mil vistas) lo afirma. **¿Será cierto?** Al "
          "final de la clase lo revisamos.", ROJO_CL)]
for i, (e, t, c, f) in enumerate(datos):
    tarjeta(l.shapes, 0.55, 1.55 + i * 1.27, 5.6, 1.15, t, c, relleno=f, color_titulo=MARINO, etiqueta=e, tam=11)
g2 = m.grupo(l)
tarjeta(g2.shapes, 0.55, 5.36, 5.6, 1.15, "Verificar vs resolver: el tema de hoy",
        "Encontrar la demostración costó meses; **verificarla**, una computadora lo hizo en días. Esa diferencia "
        "es justo P vs NP.", relleno=AZUL_CL, color_titulo=AZUL_OSC, tam=11)

# Panel de la hipótesis de Riemann: la franja crítica y los primeros ceros
g1 = m.grupo(l)
caja(g1.shapes, 6.4, 1.55, 6.35, 4.96, FONDO, BORDE)
texto(g1.shapes, 6.6, 1.65, 6.0, 0.3, "La hipótesis de Riemann (1859)", 14, AZUL, True)
texto(g1.shapes, 6.6, 1.98, 6.0, 0.45, "ζ(s) = 1 + 1/2ˢ + 1/3ˢ + 1/4ˢ + …", 19, MARINO, True)


def x_re(re):
    return 7.15 + (re + 0.5) * 1.0


def y_im(im):
    return 6.05 - im * 0.092


caja(g1.shapes, x_re(0), y_im(34), x_re(1) - x_re(0), y_im(0) - y_im(34), AMBAR_CL, None, 0)
flecha(g1.shapes, x_re(-0.5), y_im(0), x_re(1.6), y_im(0), TENUE, 1.25)
flecha(g1.shapes, x_re(0), y_im(0) + 0.05, x_re(0), y_im(35.5), TENUE, 1.25)
flecha(g1.shapes, x_re(0.5), y_im(0), x_re(0.5), y_im(34), ROJO, 1.5, False, True)
texto(g1.shapes, x_re(0) - 0.2, y_im(34) - 0.27, 1.4, 0.22, "franja crítica", 9.5, AMBAR, True, "c")
for re, et in ((0, "0"), (0.5, "½"), (1, "1")):
    texto(g1.shapes, x_re(re) - 0.2, y_im(0) + 0.03, 0.4, 0.2, et, 9.5, TENUE, alinear="c")
texto(g1.shapes, x_re(0.95), y_im(0) + 0.2, 1.4, 0.2, "parte real →", 8.5, TENUE)
texto(g1.shapes, x_re(-0.5) - 0.15, y_im(31), 0.62, 0.4, "parte\nimagi-\nnaria ↑", 8.5, TENUE)
for t in (14.13, 21.02, 25.01, 30.42, 32.94):
    caja(g1.shapes, x_re(0.5) - 0.065, y_im(t) - 0.065, 0.13, 0.13, ROJO, None, forma=MSO_SHAPE.OVAL)
    texto(g1.shapes, x_re(1) + 0.05, y_im(t) - 0.1, 0.6, 0.2, str(t), 8.5, ROJO)
texto(g1.shapes, x_re(0.5) - 0.7, y_im(7) - 0.1, 1.4, 0.35, "línea crítica:\nparte real = ½", 8.5, ROJO, True,
      "c")
texto(g1.shapes, 9.7, 2.6, 2.9, 1.75, "**¿Qué dice?** Los «ceros» son los valores de s donde ζ(s) = 0. Los que "
      "encontró Riemann caían todos en la **línea roja**. La hipótesis: **todos** caen ahí. Con computadora ya se "
      "revisaron más de 10 billones.", 11, TEXTO, interlineado=1.08)
texto(g1.shapes, 9.7, 4.4, 2.9, 1.9, "**¿Por qué les importa?** Los ceros dicen qué tan ordenados aparecen los "
      "**números primos**. Cientos de teoremas empiezan con «si la hipótesis de Riemann es cierta…»: con ella, "
      "todos quedan demostrados.", 11, TEXTO, interlineado=1.08)
texto(l.shapes, 0.55, 6.6, 12.2, 0.2, "Fuentes: Scientific American (20 nov 2026); Wikipedia, «Alpöge's proof of the "
      "Riemann hypothesis»; Univ. de Waterloo (M. Rubinstein); FourWeekMBA (24 nov 2026).", 9, GRIS)
m.clic(l, g1)
m.clic(l, g2)

# =====================================================================================
# 6 · Problemas del milenio
l = m.lamina("¿Qué es un «problema del milenio»?", "En el año 2000 el Instituto Clay de Matemáticas (fundación "
             "privada de EE. UU.) eligió 7 preguntas abiertas y ofreció un millón de dólares por cada una.", notas=(
    "Un problema abierto es una pregunta que nadie ha podido demostrar ni refutar. Sólo uno de los siete está "
    "resuelto oficialmente: la conjetura de Poincaré (la forma de los espacios de 3 dimensiones), que demostró "
    "Grigori Perelman (matemático ruso) en 2003. Rechazó el millón de dólares en 2010. P vs NP es el único de "
    "computación. Navier–Stokes: el 8 de septiembre de 2026 OpenAI anunció una demostración hecha por IA "
    "(unos 10,000 agentes durante 88 horas) de que un fluido en 3 dimensiones puede «explotar» (singularidad) "
    "en tiempo finito, pero con una fuerza externa: no es exactamente la versión del premio, OpenAI dijo que "
    "no lo reclamará y el Instituto Clay lo evalúa con calma. La hipótesis de Riemann es otro de los siete: "
    "por eso la noticia es tan grande, aunque el Instituto Clay todavía no la da por resuelta. Primero dos "
    "problemas con IA… ¿será P vs NP el siguiente? (de ahí el rumor)."))
probs = [("Yang–Mills", "Física de partículas: las fuerzas dentro del átomo", ""),
         ("Conjetura de Hodge", "Geometría algebraica: formas descritas con ecuaciones", ""),
         ("Birch y Swinnerton-Dyer", "Números: soluciones de ciertas ecuaciones", ""),
         ("Conjetura de Poincaré", "Geometría: la forma de los espacios de 3 dimensiones",
          "✔ resuelta: Grigori Perelman (2003)")]
for i, (t, c, et) in enumerate(probs):
    x = 0.55 + i * 3.08
    caja(l.shapes, x, 1.6, 2.9, 1.4, FONDO, BORDE)
    texto(l.shapes, x + 0.18, 1.74, 2.55, 0.3, t, 13.5, MARINO, True)
    texto(l.shapes, x + 0.18, 2.1, 2.55, 0.6, c, 11, TEXTO)
    if et:
        texto(l.shapes, x + 0.18, 2.68, 2.6, 0.2, et, 10, VERDE, True)
noticia = [("Navier–Stokes", "Física: cómo se mueven el agua y el aire.",
            "Sept. 2026: OpenAI anunció una demostración hecha por IA. El Instituto Clay todavía la evalúa.",
            AMBAR_CL, "92400E"),
           ("Hipótesis de Riemann", "Números primos: ¿qué tan ordenados aparecen?",
            "Nov. 2026: demostración hecha con IA y revisada por computadora (la noticia).", VERDE_CL, "14532D"),
           ("P vs NP", "Computación: ¿revisar rápido implica resolver rápido?",
            "El tema de hoy. ¿Será el siguiente?", AZUL_CL, AZUL_OSC)]
for i, (t, c, et, f, col) in enumerate(noticia):
    g = m.grupo(l)
    x = 0.55 + i * 4.13
    caja(g.shapes, x, 3.2, 3.94, 1.6, f, BORDE)
    texto(g.shapes, x + 0.2, 3.32, 3.55, 0.3, t, 14.5, col, True)
    texto(g.shapes, x + 0.2, 3.7, 3.55, 0.3, c, 11.5, TEXTO)
    texto(g.shapes, x + 0.2, 4.05, 3.55, 0.6, et, 11, col, True, interlineado=1.05)
    m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.0, 12.2, 1.45, PIZARRA, None)
texto(g.shapes, 0.85, 5.15, 11.6, 1.2, "**P vs NP** lo planteó Stephen Cook (informático estadounidense-canadiense) en "
      "1971. Es el único problema del milenio de computación y, si se resolviera, cambiaría la seguridad de "
      "internet, la logística y la medicina. Para entenderlo sólo necesitas dos verbos: **resolver** y **verificar**.",
      14, BLANCO)
m.clic(l, g)

# =====================================================================================
# 4 · Objetivo
l = m.lamina("Objetivo de la sesión", 'Medir qué tan difícil es un problema.')
obj = [('1', 'La noticia', 'Qué pasó con la hipótesis de Riemann y el rumor de P = NP.'), ('2', 'Resolver vs verificar', 'Por qué algunos problemas se resuelven rápido y otros explotan, aunque revisar una respuesta sea fácil.'), ('3', 'P, NP y NP-completo', 'Las tres familias de problemas y cómo se comparan.'), ('4', '¿Qué se busca demostrar?', 'Qué tendría que pasar para que P = NP, y por qué importa.')]
for i, (n, t, c) in enumerate(obj):
    x = 0.55 + i * 3.08
    caja(l.shapes, x, 1.6, 2.9, 3.4, FONDO, BORDE)
    caja(l.shapes, x, 1.6, 2.9, 0.09, ACENTOS[i], None, 0)
    texto(l.shapes, x + 0.2, 1.85, 2.5, 0.6, n, 34, ACENTOS[i], True)
    texto(l.shapes, x + 0.2, 2.6, 2.5, 0.6, t, 15, MARINO, True)
    texto(l.shapes, x + 0.2, 3.3, 2.5, 1.6, c, 12, TEXTO)
caja(l.shapes, 0.55, 5.3, 12.2, 1.2, MARINO, None)
texto(l.shapes, 0.8, 5.47, 11.7, 0.9, 'Lo que ya sabes y hoy usamos: Big O (Clase 8: cuántos pasos da un algoritmo) y fuerza bruta (Clase 19: probar todas las opciones).', 14, BLANCO)

# =====================================================================================
# 7 · Resolver vs verificar
l = m.lamina("Resolver vs verificar: dos trabajos distintos", "Un ejemplo que todos conocen: el sudoku.", notas=(
    "Preguntar: ¿cuánto tardan en resolver un sudoku difícil? ¿Y en revisar uno que ya está lleno? Revisar es "
    "mecánico: recorrer filas, columnas y cuadros (un for). Resolver puede requerir probar muchas opciones. "
    "La contraseña es el mismo fenómeno: el sistema verifica tu contraseña en un instante, pero adivinarla "
    "exige probar combinaciones. Esa asimetría es la base de toda la seguridad de internet."))
tarjeta(l.shapes, 0.55, 1.55, 5.95, 2.2, "🧩 Resolver un sudoku", "Llenar las casillas vacías para que no se repita "
        "ningún número en filas, columnas ni cuadros. Si es difícil, hay que **probar opciones y regresar** cuando "
        "algo no cuadra: puede tardar horas.", relleno=ROJO_CL, color_titulo=ROJO, tam=12.5)
tarjeta(l.shapes, 6.8, 1.55, 5.95, 2.2, "✅ Verificar un sudoku lleno", "Alguien te da el sudoku resuelto. Para "
        "revisarlo basta **recorrer** cada fila, columna y cuadro y ver que no haya repetidos: un par de minutos.",
        relleno=VERDE_CL, color_titulo=VERDE, tam=12.5)
g = m.grupo(l)
encabezados(g.shapes, 0.55, 4.0, [("Problema", 3.6), ("Resolver (encontrar la respuesta)", 4.3),
                                  ("Verificar (revisar una respuesta)", 4.3)], 0.38, tam=12)
filas = [("Contraseña de 4 dígitos", "probar hasta 10,000 combinaciones", "1 comparación"),
         ("¿Qué productos suman mi saldo?", "probar todas las combinaciones", "sumar los elegidos: un for"),
         ("Agente viajero: 30 casas", "probar todos los órdenes posibles", "sumar los km de la ruta dada")]
m.clic(l, g)
for i, f in enumerate(filas):
    g = m.grupo(l)
    renglon(g.shapes, 0.55, 4.38 + i * 0.44, list(zip(f, (3.6, 4.3, 4.3))), 0.44, tam=12,
            colores={1: ROJO, 2: VERDE}, negritas={0: True})
    m.clic(l, g)
g = m.grupo(l)
texto(g.shapes, 0.55, 5.85, 12.2, 0.6, "La gran pregunta: si una respuesta se puede **verificar** rápido, ¿siempre "
      "existe una forma de **resolver** el problema igual de rápido?", 15, AZUL_OSC, True)
m.clic(l, g)

# =====================================================================================
# 7b · Antes: ¿qué es un polinomio?
l = m.lamina("Antes: ¿qué es un polinomio?", "De aquí viene la palabra «polinomial». Lo que importa es **dónde está la n**.",
             notas=(
    "Recordar de la prepa: un polinomio es una suma de términos donde la variable se eleva a exponentes fijos. "
    "En Big O sólo nos quedamos con el término que más crece (3n² + 2n + 5 es n²). La diferencia clave: en n² la n "
    "está en la base y el exponente (2) nunca cambia; en 2ⁿ la n está en el exponente. Si n crece en 1, n² crece "
    "poquito (de 100 a 121) y 2ⁿ se duplica (de 1,024 a 2,048). Ningún polinomio, por grande que sea su exponente, "
    "alcanza a 2ⁿ: n¹⁰ empieza ganando, pero desde n = 59 ya es más grande 2ⁿ y después nunca lo vuelve a alcanzar."))
caja(l.shapes, 0.55, 1.55, 5.95, 2.75, FONDO, BORDE)
texto(l.shapes, 0.75, 1.65, 5.6, 0.3, "Un polinomio", 14, AZUL, True)
texto(l.shapes, 0.75, 2.0, 5.6, 0.6, "Una suma de términos donde **n** se eleva a números **fijos**:", 12.5, TEXTO)
texto(l.shapes, 0.75, 2.45, 5.6, 0.6, "3n² + 2n + 5", 30, MARINO, True, "c")
texto(l.shapes, 0.75, 3.2, 5.6, 1.0, "- Los exponentes son 2, 1 y 0: **no cambian** aunque n crezca.\n- En Big O nos "
      "quedamos con el que más crece: **n²**.", 12, TEXTO)
g = m.grupo(l)
tarjeta(g.shapes, 6.8, 1.55, 5.95, 1.3, "n²: la n está en la base → polinomial ✓", "El exponente es fijo (2). Si n "
        "pasa de 10 a 11, los pasos pasan de **100 a 121**.", relleno=VERDE_CL, color_titulo=VERDE, tam=12)
m.clic(l, g)
g = m.grupo(l)
tarjeta(g.shapes, 6.8, 3.0, 5.95, 1.3, "2ⁿ: la n está en el exponente → NO es polinomial ✗", "El exponente crece con "
        "n. Si n pasa de 10 a 11, los pasos se **duplican**: de 1,024 a 2,048.", relleno=ROJO_CL, color_titulo=ROJO,
        tam=12)
m.clic(l, g)
texto(l.shapes, 0.55, 4.5, 12.2, 0.3, "¿Y un polinomio enorme, como n¹⁰? Empieza ganando… pero 2ⁿ lo alcanza y lo "
      "deja atrás para siempre.", 13, MARINO, True)
cols_p = (2.0, 3.0, 3.0, 4.2)
encabezados(l.shapes, 0.55, 4.9, list(zip(("n", "n¹⁰ (polinomial)", "2ⁿ (exponencial)", "¿Quién es más grande?"),
                                          cols_p)), 0.34, tam=12)
filas_p = [("10", "10¹⁰", "1,024", "n¹⁰"), ("59", "≈ 5.1 × 10¹⁷", "≈ 5.8 × 10¹⁷", "2ⁿ (desde aquí, siempre)"),
           ("100", "10²⁰", "≈ 1.3 × 10³⁰", "2ⁿ, por mucho")]
for i, f in enumerate(filas_p):
    g = m.grupo(l)
    renglon(g.shapes, 0.55, 5.24 + i * 0.36, list(zip(f, cols_p)), 0.36, tam=12, colores={1: VERDE, 2: ROJO},
            negritas={0: True, 3: True})
    m.clic(l, g)

# =====================================================================================
# 8 · ¿Qué es «rápido»? Polinomial vs exponencial
l = m.lamina("¿Qué es «rápido»? Polinomial contra exponencial", "Big O de la Clase 8, con una computadora que hace "
             "1,000 millones de operaciones por segundo.", notas=(
    "Polinomial: n elevado a un número fijo (n, n², n³). Exponencial: un número fijo elevado a n (2ⁿ). "
    "Con n = 100, n² son 10 mil pasos: nada. 2¹⁰⁰ son unos 1.3 × 10³⁰ pasos: unos 40 billones de años, cerca de "
    "2,900 veces la edad del universo (13,800 millones de años). Cada producto que agregas DUPLICA el tiempo del "
    "exponencial. Por eso, en computación, «rápido» quiere decir «polinomial»."))
tarjeta(l.shapes, 0.55, 1.55, 5.95, 1.25, "Polinomial: n, n², n³…", "**n** en la base, elevada a un número fijo. Ej.: dos for "
        "anidados sobre n productos = n × n = **n²** pasos.", relleno=VERDE_CL, color_titulo=VERDE, tam=12)
tarjeta(l.shapes, 6.8, 1.55, 5.95, 1.25, "Exponencial: 2ⁿ", "**n** en el exponente. Ej.: cada producto "
        "«entra o no entra» en la compra: 2 × 2 × … × 2 = **2ⁿ** combinaciones.", relleno=ROJO_CL, color_titulo=ROJO,
        tam=12)
cols = (1.4, 2.0, 2.4, 3.0, 3.4)
encabezados(l.shapes, 0.55, 3.0, list(zip(("n", "n² pasos", "tiempo (n²)", "2ⁿ pasos", "tiempo (2ⁿ)"), cols)), 0.36,
            tam=12)
tiempos = [("10", "100", "instantáneo", "1,024", "instantáneo"),
           ("20", "400", "instantáneo", "1,048,576", "0.001 segundos"),
           ("30", "900", "instantáneo", "≈ 1,074 millones", "1 segundo"),
           ("50", "2,500", "instantáneo", "≈ 1.1 × 10¹⁵", "13 días"),
           ("70", "4,900", "instantáneo", "≈ 1.2 × 10²¹", "37 mil años"),
           ("100", "10,000", "instantáneo", "≈ 1.3 × 10³⁰", "40 billones de años")]
for i, f in enumerate(tiempos):
    g = m.grupo(l)
    renglon(g.shapes, 0.55, 3.36 + i * 0.4, list(zip(f, cols)), 0.4, tam=12, colores={2: VERDE, 4: ROJO},
            negritas={0: True, 4: True})
    m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.9, 12.2, 0.65, MARINO, None)
texto(g.shapes, 0.8, 6.02, 11.7, 0.45, "En computación, **«rápido» = polinomial**. 40 billones de años ≈ 2,900 veces "
      "la edad del universo: una computadora más rápida no lo arregla.", 13.5, BLANCO)
m.clic(l, g)

# =====================================================================================
# 8b · El mapa de hoy (antes de las definiciones)
l = m.lamina("El mapa de hoy: tres familias de problemas", "Primero la imagen completa; en las siguientes láminas "
             "vemos cada familia con calma.", notas=(
    "Primer clic: el círculo NP con todos los problemas de hoy adentro. Segundo: se encierran los de P. Tercero: "
    "se encierran los NP-completos. Que se queden con esta imagen. No hace falta "
    "entender todo todavía; cada definición viene en su lámina. Factorizar queda en NP, fuera de las dos zonas "
    "(hasta donde se sabe). Sudoku: de cualquier tamaño (9×9, 16×16, 25×25…); "
    "un 9×9 lo resuelve una computadora en milisegundos. Lo que estudiamos es cómo crece el tiempo cuando crece "
    "el tablero, igual que n² contra 2ⁿ. Al final de la clase regresamos a este mapa con la pregunta del millón."))
caja(l.shapes, 0.55, 1.5, 6.6, 4.55, FONDO, BORDE)
TXT_P = (1.75, 3.25, 2.0, 1.4, "• precio más alto\n• ordenar\n• ¿es primo?")
TXT_NPC = (4.55, 3.45, 2.0, 1.3, "• sudoku\n• buscaminas\n• Tetris\n• agente viajero")
g = m.grupo(l)
caja(g.shapes, 0.8, 1.7, 6.1, 4.15, AMBAR_CL, AMBAR, forma=MSO_SHAPE.OVAL, grosor=2)
texto(g.shapes, 3.25, 1.88, 1.2, 0.35, "NP", 20, "92400E", True, "c")
texto(g.shapes, *TXT_P, 11.5, TEXTO)
texto(g.shapes, *TXT_NPC, 11.5, TEXTO)
texto(g.shapes, 2.2, 5.2, 3.3, 0.45, "• factorizar      • contraseñas", 11.5, TEXTO, alinear="c")
tarjeta(g.shapes, 7.45, 1.5, 5.3, 1.3, "NP: se verifica rápido", "Si te dan una posible respuesta, revisarla es rápido. "
        "**Todos** los problemas de hoy viven aquí adentro.", relleno=AMBAR_CL, color_titulo="92400E", tam=12)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 1.2, 2.45, 2.75, 2.75, AZUL_CL, AZUL, forma=MSO_SHAPE.OVAL, grosor=2)
texto(g.shapes, 1.2, 2.8, 2.75, 0.35, "P", 20, AZUL_OSC, True, "c")
texto(g.shapes, *TXT_P, 11.5, AZUL_OSC)
tarjeta(g.shapes, 7.45, 2.95, 5.3, 1.3, "P: se resuelve rápido", "Encontrar la respuesta es rápido (n, n², n³…). Si la "
        "resuelves rápido, también la verificas: por eso P está dentro de NP.", relleno=AZUL_CL, color_titulo=AZUL_OSC,
        tam=12)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 4.1, 2.45, 2.55, 2.75, ROJO_CL, ROJO, forma=MSO_SHAPE.OVAL, grosor=2)
texto(g.shapes, 4.1, 2.75, 2.55, 0.6, "NP-\ncompleto", 14, ROJO, True, "c")
texto(g.shapes, *TXT_NPC, 11.5, "7F1D1D")
tarjeta(g.shapes, 7.45, 4.4, 5.3, 1.65, "NP-completo: representan a todo NP", "Los más difíciles de NP: si uno se "
        "resuelve rápido, caen **todos**. **Sudoku**: de cualquier tamaño (9×9, 16×16, 25×25…).",
        relleno=ROJO_CL, color_titulo=ROJO, tam=12)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 6.15, 12.2, 0.5, MARINO, None)
texto(g.shapes, 0.8, 6.22, 11.7, 0.35, "La pregunta del millón: ¿P y NP son en realidad el mismo círculo? Eso es "
      "**P vs NP**.", 13.5, BLANCO)
m.clic(l, g)

# =====================================================================================
# 9 · P
l = m.lamina("P: los problemas que sabemos resolver rápido", "P viene de «tiempo Polinomial».", notas=(
    "Definición informal: un problema está en P si existe un algoritmo que lo RESUELVE en un número de pasos "
    "polinomial respecto al tamaño de la entrada. Cada renglón dice cuántos pasos da, en términos de n. "
    "En Google Maps, n es la cantidad de lugares (cruces) del mapa: la versión sencilla de Dijkstra da unos n² "
    "pasos. En el último renglón el tamaño no es el número sino su cantidad de dígitos d: lo explicamos en la "
    "siguiente lámina."))
caja(l.shapes, 0.55, 1.55, 12.2, 0.95, AZUL_CL, None)
texto(l.shapes, 0.8, 1.68, 11.7, 0.75, "**P** = los problemas que una computadora puede **resolver** en un número de "
      "pasos polinomial (n, n², n³…), donde n es el tamaño de la entrada (por ejemplo, cuántos productos hay).",
      15, AZUL_OSC)
ej_p = [("Encontrar el precio más alto", "un for", "n"),
        ("Ordenar una lista", "merge sort: divide y vencerás (Clase 19)", "n log n"),
        ("¿Dos productos suman mi saldo?", "dos for (hoy)", "n²"),
        ("Ruta más corta en Google Maps", "algoritmo de Dijkstra (n = lugares del mapa)", "n²"),
        ("¿Este número es primo?", "algoritmo AKS (2002)", "d⁶  (d = cantidad de dígitos)")]
COLS_P = (4.2, 5.0, 3.0)
encabezados(l.shapes, 0.55, 2.75, list(zip(("Problema", "Cómo se resuelve", "Pasos"), COLS_P)), 0.36, tam=12)
for i, f in enumerate(ej_p):
    g = m.grupo(l)
    renglon(g.shapes, 0.55, 3.11 + i * 0.42, list(zip(f, COLS_P)), 0.42, tam=12,
            colores={2: VERDE}, negritas={0: True, 2: True})
    m.clic(l, g)
g = m.grupo(l)
texto(g.shapes, 0.55, 5.4, 12.2, 1.0, "El último es importante: durante siglos no se sabía si había un método rápido "
      "para saber si un número es primo. En 2002, Manindra Agrawal, Neeraj Kayal y Nitin Saxena (informáticos indios) "
      "demostraron que sí. **¿Cómo, si la fuerza bruta es lenta? Siguiente lámina.**", 13, TEXTO)
m.clic(l, g)

# =====================================================================================
# 9b · ¿Es primo? Saberlo sin encontrar los factores
l = m.lamina("¿Es primo? Se puede saber sin encontrar sus factores", "Ojo: con números, el tamaño de la entrada es "
             "su cantidad de dígitos (d), no el número.", notas=(
    "La fuerza bruta es el for que hicimos en clase: dividir n entre 2, 3, 4… hasta n − 1 (no mencionar el atajo "
    "de la raíz cuadrada: no lo vimos). Si n es primo, son unas n divisiones. Un número de 4 dígitos: unas 10 mil, "
    "nada. Pero un número de d dígitos vale unos 10^d: cada dígito más, 10 veces más divisiones. Eso es "
    "exponencial en d. En la lámina no se menciona el nombre para no confundir; es el pequeño teorema de Fermat (Pierre de "
    "Fermat, 1640): si n es primo, 2 elevado a n − 1, dividido entre n, deja residuo 1. Si el residuo no es 1, "
    "n NO es primo, aunque no sepamos sus factores. Calcular 2³²³² parece imposible, pero se hace elevando al "
    "cuadrado (cada cuadrado duplica el exponente) y sacando el residuo en cada paso para que los números no "
    "crezcan: para un número de 600 dígitos son unas 4,000 multiplicaciones. El teorema a veces se equivoca: 561 "
    "(= 3 × 11 × 17) pasa la prueba sin ser primo. AKS es una versión refinada de esta idea que nunca se "
    "equivoca y sigue siendo polinomial; sus detalles son de posgrado. La conclusión que importa para la "
    "siguiente parte: saber SI es primo es fácil; encontrar los factores, no se sabe hacer rápido."))
caja(l.shapes, 0.55, 1.55, 5.95, 3.9, ROJO_CL, None)
texto(l.shapes, 0.75, 1.65, 5.6, 0.3, "Fuerza bruta (lo que ya conoces)", 14, ROJO, True)
texto(l.shapes, 0.75, 2.0, 5.6, 0.6, "El for de clase: dividir n entre 2, 3, 4… hasta n − 1. Si ninguno divide exacto, es primo.", 12.5,
      TEXTO)
COLS_F = (2.0, 0.9, 2.75)
encabezados(l.shapes, 0.7, 2.55, list(zip(("Número", "Dígitos", "Divisiones si es primo (≈ n)"), COLS_F)), 0.32, tam=11)
filas_f = [("uno de 4 dígitos", "4", "≈ 10⁴ · instantáneo"), ("uno de 20 dígitos", "20", "≈ 10²⁰ · 3,000 años"),
           ("uno de 600 dígitos", "600", "≈ 10⁶⁰⁰ · imposible")]
for i, f in enumerate(filas_f):
    g = m.grupo(l)
    renglon(g.shapes, 0.7, 2.87 + i * 0.4, list(zip(f, COLS_F)), 0.4, tam=11.5, colores={2: ROJO}, negritas={2: i == 2})
    m.clic(l, g)
texto(l.shapes, 0.75, 4.2, 5.6, 1.1, "Cada **dígito más = 10 veces más divisiones**: es exponencial en d. Y en la "
      "criptografía se usan números de cientos de dígitos.", 12, "7F1D1D")
caja(l.shapes, 6.75, 1.55, 6.0, 3.9, VERDE_CL, None)
texto(l.shapes, 6.95, 1.65, 5.6, 0.3, "La idea rápida: un teorema que casi siempre funciona", 14, VERDE, True)
texto(l.shapes, 6.95, 2.0, 5.6, 0.6, "Un teorema dice: **si n es primo, entonces 2ⁿ⁻¹ % n da 1.** Si no da 1, n no "
      "es primo.", 12.5, TEXTO)
fermat = [("n = 7", "2⁶ = 64  →  64 % 7 = **1**", "pasa: 7 es primo"),
          ("n = 15", "2¹⁴ = 16,384  →  16,384 % 15 = **4**", "no es primo… y no dijo que 15 = 3 × 5"),
          ("n = 3,233", "2³²³² % 3,233 = **1,581**", "no es primo… pero no dice sus factores")]
for i, (n_, cuenta, dice) in enumerate(fermat):
    g = m.grupo(l)
    y = 2.6 + i * 0.6
    caja(g.shapes, 6.95, y, 5.6, 0.52, BLANCO, BORDE)
    texto(g.shapes, 7.08, y + 0.06, 1.1, 0.4, n_, 12, MARINO, True, ancla="m")
    texto(g.shapes, 8.15, y + 0.04, 4.3, 0.25, cuenta, 11.5, TEXTO)
    texto(g.shapes, 8.15, y + 0.27, 4.3, 0.22, dice, 10.5, VERDE if i == 0 else ROJO, True)
    m.clic(l, g)
g = m.grupo(l)
texto(g.shapes, 6.95, 4.45, 5.6, 0.95, "¿2³²³² no es enorme? Se calcula **elevando al cuadrado** (2 → 4 → 16 → 256…: "
      "cada cuadrado duplica el exponente). Con 600 dígitos: ≈ 4,000 multiplicaciones.", 11.5, "14532D")
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.65, 12.2, 0.9, MARINO, None)
texto(g.shapes, 0.8, 5.75, 11.7, 0.72, "AKS (2002) es una versión refinada de esta idea que **nunca se equivoca** "
      "(el teorema a veces sí: 561 lo engaña). Conclusión: **saber si** un número es primo es rápido (P); **encontrar sus "
      "factores**, nadie sabe hacerlo rápido.", 13, BLANCO)
m.clic(l, g)

# =====================================================================================
# 10 · NP
l = m.lamina("NP: los problemas que sabemos verificar rápido", "El nombre viene de «tiempo Polinomial No determinista» "
             "(lo explicamos en las siguientes láminas). **No** significa «no polinomial».", notas=(
    "Definición informal: un problema de sí o no está en NP si, cuando alguien te da una posible solución, la puedes "
    "revisar en un número de pasos polinomial. La analogía del examen: resolverlo cuesta, revisarlo con la clave es "
    "rápido. Todo lo que está en P está en NP: si sabes resolverlo rápido, para verificar una respuesta basta con "
    "resolverlo y comparar. La pregunta es si hay problemas en NP que NO están en P."))
caja(l.shapes, 0.55, 1.55, 12.2, 0.95, AMBAR_CL, None)
texto(l.shapes, 0.8, 1.68, 11.7, 0.75, "**NP** = los problemas de sí o no en los que, si alguien te da una posible "
      "solución, puedes **verificarla** en un número de pasos polinomial.", 15, "78350F")
tarjeta(l.shapes, 0.55, 2.75, 3.95, 2.3, "La idea: revisar un examen", "Resolver un examen difícil te toma horas. Al "
        "profesor, **revisarlo** con la clave le toma minutos. En NP, revisar una respuesta siempre es rápido; "
        "encontrarla, no siempre.", tam=12)
tarjeta(l.shapes, 4.68, 2.75, 3.95, 2.3, "Ejemplos", "- Sudoku: ¿tiene solución?\n- Saldo: ¿algunos productos suman "
        "exacto?\n- Agente viajero: ¿hay una ruta por todas las ciudades de menos de 100 km?\n- Contraseña: encontrar la que abre la cuenta "
        "(probar una es rápido).", tam=12)
g = m.grupo(l)
tarjeta(g.shapes, 8.81, 2.75, 3.94, 2.3, "P está dentro de NP", "Si sabes **resolver** rápido, también sabes "
        "**verificar** rápido: lo resuelves y comparas. Todo problema de P es de NP.", relleno=AZUL_CL,
        color_titulo=AZUL_OSC, tam=12)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.3, 12.2, 1.2, MARINO, None)
texto(g.shapes, 0.85, 5.45, 11.6, 0.95, "La pregunta del millón: **¿P = NP?** ¿Todo lo que se verifica rápido "
      "también se resuelve rápido? Hasta hoy nadie conoce un algoritmo rápido para el sudoku de cualquier tamaño… ni ha "
      "demostrado que sea imposible.", 15, BLANCO)
m.clic(l, g)

# =====================================================================================
# 10a · Concepto: determinista y no determinista
l = m.lamina("¿Qué significa «determinista»?", "Viene de «determinado»: en cada paso ya está decidido qué se hace.",
             notas=(
    "Primero el concepto, sin computadoras: determinista es seguir instrucciones donde en cada paso sólo hay una "
    "opción; por eso con la misma entrada siempre sale lo mismo. Todos los programas que han escrito son así. "
    "No determinista: en algunos pasos hay varias opciones y la máquina escoge una sin probar las demás. La que "
    "se usa en NP es imaginaria: siempre escoge bien. No existe, pero sirve como regla para medir. Insistir en el "
    "«ojo»: no es «al azar» (una máquina al azar se equivoca) ni «no polinomial». En la siguiente lámina, el "
    "ejemplo con la tarjeta de regalo."))
tarjeta(l.shapes, 0.55, 1.55, 5.95, 2.75, "Determinista", "En cada paso hay **una sola** cosa que hacer. Con la "
        "**misma entrada**, siempre da **los mismos pasos** y **el mismo resultado**.\n\n- Tus programas de Python: "
        "buscar el precio más alto de [50, 30, 20] siempre recorre igual y siempre da 50.\n- Una receta de cocina "
        "seguida al pie de la letra.\n- En un laberinto: pruebas un camino, si no sale regresas y pruebas el "
        "siguiente.", relleno=AZUL_CL, color_titulo=AZUL_OSC, tam=12.5)
g = m.grupo(l)
tarjeta(g.shapes, 6.8, 1.55, 5.95, 2.75, "No determinista", "En algunos pasos hay **varias opciones** y la máquina "
        "**escoge una** sin probar las demás.\n\nLa de NP es **imaginaria**: siempre escoge **bien**.\n\n- En el "
        "laberinto: en cada cruce toma el camino correcto a la primera.\n- No existe, pero nos sirve como regla para "
        "medir.", relleno=VERDE_CL, color_titulo=VERDE, tam=12.5)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 4.55, 12.2, 1.15, MARINO, None)
texto(g.shapes, 0.85, 4.68, 11.6, 0.95, "Ojo: «no determinista» **no** significa «al azar» (al azar te equivocas) ni "
      "«no polinomial». Es una computadora imaginaria que adivina bien. Lo que ella hace en pocos pasos es justo lo "
      "que nosotros podemos **verificar** en pocos pasos.", 13.5, BLANCO)
m.clic(l, g)

# =====================================================================================
# 10b · ¿Qué significa «no determinista»?
l = m.lamina("Determinista vs no determinista: la tarjeta de regalo", "lista_precios = [50, 30, 20]: ¿qué productos "
             "suman exactamente 50?", notas=(
    "Determinista: en cada paso hay una sola cosa que hacer; así son todos los programas que han escrito. "
    "No determinista: una computadora imaginaria que, cada vez que hay que elegir, elige bien (como si probara "
    "todos los caminos a la vez). No existe, pero sirve para medir: lo que esa computadora resolvería rápido es "
    "justo lo que nosotros podemos VERIFICAR rápido, porque verificar es revisar la elección que ella haría. "
    "En el árbol: cada nivel es una decisión (¿este producto entra?). La determinista recorre las 8 hojas; la "
    "imaginaria baja directo por el camino verde: 3 decisiones y una suma. Aquí está lo «polinomial» de NP: con n "
    "productos la imaginaria hace n elecciones y una suma de n precios, unos 2n pasos; la determinista revisa 2ⁿ "
    "combinaciones. Polinomial para la que adivina = polinomial para verificar."))
tarjeta(l.shapes, 0.55, 1.55, 5.95, 1.25, "Determinista (tus programas)", "En cada paso hay **una sola** cosa que hacer. "
        "Para saber qué productos suman 50, revisa las combinaciones **una por una**.", relleno=AZUL_CL,
        color_titulo=AZUL_OSC, tam=12)
tarjeta(l.shapes, 6.8, 1.55, 5.95, 1.25, "No determinista (una computadora imaginaria)", "Cada vez que hay que elegir "
        "(¿este producto entra o no?), **elige bien**, como si probara todos los caminos a la vez.",
        relleno=VERDE_CL, color_titulo=VERDE, tam=12)
texto(l.shapes, 0.55, 3.0, 2.4, 0.5, "lista_precios =\n[50, 30, 20], saldo = 50", 10.5, AZUL_OSC, fuente=MONO)
NIVELES = [("inicio",), ("50",), ("30",), ("20",)]
YN = [3.0, 3.6, 4.2, 4.8]
XH = [3.3 + k * 0.95 for k in range(8)]  # x de las 8 hojas
nodos_x = {3: XH}
for nivel in (2, 1, 0):
    hijos = nodos_x[nivel + 1]
    nodos_x[nivel] = [(hijos[2 * k] + hijos[2 * k + 1]) / 2 for k in range(len(hijos) // 2)]
WN, HN = 0.78, 0.3


def etiqueta_nodo(nivel, k):
    if nivel == 0:
        return "inicio"
    elige = "sí" if k % 2 == 0 else "no"
    return f"{NIVELES[nivel][0]} {elige}"


for nivel in range(4):
    for k, x in enumerate(nodos_x[nivel]):
        if nivel > 0:
            px = nodos_x[nivel - 1][k // 2]
            flecha(l.shapes, px, YN[nivel - 1] + HN, x, YN[nivel], GRIS, 1.25, punta=False)
        caja_texto(l.shapes, x - WN / 2, YN[nivel], WN, HN, etiqueta_nodo(nivel, k), 10, MARINO, BLANCO, "CBD5E1",
                   True, redondeo=0.05)
precios = [50, 30, 20]
sumas = []
for k in range(8):
    bits = [(k >> (2 - b)) & 1 for b in range(3)]  # 0 = sí, 1 = no
    sumas.append(sum(p for p, b in zip(precios, bits) if b == 0))
g = m.grupo(l)
for k, s in enumerate(sumas):
    ok = s == 50
    caja_texto(g.shapes, XH[k] - WN / 2, 5.3, WN, 0.32, f"= {s}", 11, VERDE if ok else ROJO, VERDE_CL if ok else ROJO_CL,
               None, True, redondeo=0.05)
    texto(g.shapes, XH[k] - WN / 2, 5.66, WN, 0.2, f"prueba {k + 1}", 9, AZUL, True, "c")
texto(g.shapes, 0.55, 5.3, 2.3, 0.6, "Determinista:\nrevisa las 8 hojas", 11, AZUL_OSC, True)
m.clic(l, g)
# camino que «elige bien»: 50 no → 30 sí → 20 sí
camino = [(0, 0), (1, 1), (2, 2), (3, 4)]
g = m.grupo(l)
for (n1, k1), (n2, k2) in zip(camino, camino[1:]):
    flecha(g.shapes, nodos_x[n1][k1], YN[n1] + HN, nodos_x[n2][k2], YN[n2], VERDE, 3.5, punta=False)
for n_, k_ in camino:
    caja_texto(g.shapes, nodos_x[n_][k_] - WN / 2, YN[n_], WN, HN, etiqueta_nodo(n_, k_), 10, BLANCO, VERDE, None, True,
               redondeo=0.05)
caja_texto(g.shapes, XH[4] - WN / 2, 5.3, WN, 0.32, "= 50 ✓", 11, BLANCO, VERDE, None, True, redondeo=0.05)
texto(g.shapes, 10.95, 3.55, 1.85, 1.2, "No determinista: baja directo, **3 elecciones** y una suma.", 11, "14532D")
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 6.0, 12.2, 0.6, MARINO, None)
texto(g.shapes, 0.8, 6.06, 11.7, 0.5, "Lo **polinomial** de NP: con n productos, la imaginaria hace n elecciones y "
      "una suma, unos **2n pasos**, lo mismo que cuesta **verificar**. La determinista revisa **2ⁿ**.", 12.5, BLANCO)
m.clic(l, g)

# =====================================================================================
# 11 · En Python: verificar vs resolver. Quitada por ahora (26 nov); para usarla, llamar a la función.
def lamina_verificar_vs_resolver():
    l = m.lamina("Verificar es un for; resolver, probar 2ⁿ combinaciones",
                 "La tarjeta de regalo de la simulación 3, pero ahora con cualquier cantidad de productos.", notas=(
        "Verificar: te dan los índices de los productos elegidos y sólo sumas, un for: n pasos. Resolver: cada "
        "producto entra o no entra, así que hay 2ⁿ combinaciones. Con 3 productos son 8 y se pueden escribir a mano; "
        "con 60 productos son más de un trillón (10¹⁸): 36 años a mil millones por segundo. Este problema se llama "
        "suma de subconjuntos y es NP-completo. Con DOS productos exactamente (la simulación 3) basta con dos for: n²."))
    codigo(l.shapes, 0.55, 1.55, 6.4, 2.45, '''def es_compra_exacta(lista_precios, lista_elegidos, saldo):
        total = 0
        for indice in lista_elegidos:
            total = total + lista_precios[indice]
        resultado = total == saldo
        return resultado''', 11, "Verificar: n pasos")
    texto(l.shapes, 0.55, 4.15, 6.4, 0.5, "es_compra_exacta([50, 30, 20], [1, 2], 50)  →  True\n"
          "es_compra_exacta([50, 30, 20], [0, 2], 50)  →  False", 11, AZUL_OSC, fuente=MONO)
    texto(l.shapes, 7.2, 1.55, 5.5, 0.3, "Resolver: ¿qué combinación suma 50?", 14, ROJO, True)
    texto(l.shapes, 7.2, 1.88, 5.5, 0.3, "lista_precios = [50, 30, 20] · cada producto entra (✓) o no (·)", 11, TENUE,
          fuente=SANS)
    encabezados(l.shapes, 7.2, 2.25, [("50", 0.9), ("30", 0.9), ("20", 0.9), ("Suma", 1.1), ("¿50?", 1.2)], 0.32, tam=11)
    combos = [("·", "·", "·", "0"), ("✓", "·", "·", "50"), ("·", "✓", "·", "30"), ("·", "·", "✓", "20"),
              ("✓", "✓", "·", "80"), ("✓", "·", "✓", "70"), ("·", "✓", "✓", "50"), ("✓", "✓", "✓", "100")]
    g = m.grupo(l)
    for i, (a, b, c, s) in enumerate(combos):
        ok = s == "50"
        renglon(g.shapes, 7.2, 2.57 + i * 0.3, [(a, 0.9), (b, 0.9), (c, 0.9), (s, 1.1), ("✓ sí" if ok else "no", 1.2)],
                0.3, tam=11, relleno=VERDE_CL if ok else BLANCO, colores={4: VERDE if ok else GRIS}, negritas={4: ok})
    m.clic(l, g)
    g = m.grupo(l)
    texto(g.shapes, 7.2, 5.05, 5.5, 0.4, "3 productos → 2 × 2 × 2 = **8** combinaciones.", 12.5, TEXTO)
    m.clic(l, g)
    g = m.grupo(l)
    caja(g.shapes, 0.55, 5.5, 12.2, 1.0, PIZARRA, None)
    texto(g.shapes, 0.85, 5.62, 11.6, 0.8, "Con 60 productos: verificar son **60 pasos**; probar todo son 2⁶⁰ ≈ "
          "**10¹⁸ combinaciones (36 años)**. Este problema se llama «suma de subconjuntos» y nadie conoce un algoritmo "
          "polinomial para resolverlo.", 13.5, BLANCO)
    m.clic(l, g)


# =====================================================================================
# 12a · Colorear mapas: el teorema de los cuatro colores (Sudamérica)
DATOS_SA = json.loads((Path(__file__).parent / "datos_sudamerica.json").read_text())["paises"]
MINX_SA = min(x for anillos in DATOS_SA.values() for r in anillos for x, _ in r)
MINY_SA = min(y for anillos in DATOS_SA.values() for r in anillos for _, y in r)
VECINOS_SA = {"VEN": ["COL", "BRA", "GUY"], "GUY": ["VEN", "BRA", "SUR"], "SUR": ["GUY", "BRA", "GUF"],
              "GUF": ["SUR", "BRA"], "COL": ["VEN", "BRA", "PER", "ECU"], "ECU": ["COL", "PER"],
              "PER": ["ECU", "COL", "BRA", "BOL", "CHL"],
              "BRA": ["VEN", "GUY", "SUR", "GUF", "COL", "PER", "BOL", "PRY", "ARG", "URY"],
              "BOL": ["BRA", "PER", "CHL", "ARG", "PRY"], "CHL": ["PER", "BOL", "ARG"],
              "ARG": ["CHL", "BOL", "PRY", "BRA", "URY"], "PRY": ["BOL", "BRA", "ARG"], "URY": ["ARG", "BRA"]}
COLORES_4 = [AZUL_CL, VERDE_CL, AMBAR_CL, ROJO_CL]


def colorear_mapa(vecinos, cantidad):
    """Backtracking: regresa {país: número de color} o None si no alcanza."""
    orden = sorted(vecinos, key=lambda k: -len(vecinos[k]))
    asignado = {}

    def intentar(k):
        if k == len(orden):
            return True
        pais = orden[k]
        for c in range(cantidad):
            if all(asignado.get(v) != c for v in vecinos[pais]):
                asignado[pais] = c
                if intentar(k + 1):
                    return True
                del asignado[pais]
        return False

    return dict(asignado) if intentar(0) else None


COLOR_SA = colorear_mapa(VECINOS_SA, 4)
assert colorear_mapa(VECINOS_SA, 3) is None  # Brasil, Bolivia, Paraguay y Argentina se tocan entre sí


def dibujar_pais(formas, pais, x0, y0, esc, relleno, borde=MARINO, grosor=0.75):
    for r in DATOS_SA[pais]:
        puntos = [(Inches(x0 + (x - MINX_SA) * esc), Inches(y0 + (y - MINY_SA) * esc)) for x, y in r]
        trazo = formas.build_freeform(puntos[0][0], puntos[0][1], scale=1.0)
        trazo.add_line_segments(puntos[1:], close=True)
        f = trazo.convert_to_shape()
        if relleno:
            f.fill.solid()
            f.fill.fore_color.rgb = rgb(relleno)
        else:
            f.fill.background()
        f.line.color.rgb = rgb(borde)
        f.line.width = Pt(grosor)
        f.shadow.inherit = False


X_SA, Y_SA, ESC_SA = 1.0, 1.5, 0.0725
ETIQUETAS_SA = [("Venezuela", -66.5, 7.3), ("Colombia", -73.0, 3.0), ("Ecuador", -84.5, -1.3), ("Perú", -75.3, -9.8),
                ("Brasil", -51.0, -10.0), ("Bolivia", -64.8, -16.7), ("Paraguay", -58.6, -23.0),
                ("Chile", -79.0, -30.0), ("Argentina", -66.0, -36.0), ("Uruguay", -46.5, -33.5)]


def poner_etiquetas_sa(formas, color=MARINO):
    for nombre, lon, lat in ETIQUETAS_SA:
        x = X_SA + (lon * 0.9397 - MINX_SA) * ESC_SA
        y = Y_SA + (-lat - MINY_SA) * ESC_SA
        texto(formas, x - 0.5, y - 0.1, 1.0, 0.2, nombre, 8.5, color, True, "c")


l = m.lamina("Colorear mapas: el teorema de los cuatro colores", "Otro problema de NP, para ver cómo un problema "
             "se convierte en otro. Un pedazo del mapamundi: Sudamérica.", notas=(
    "El problema: pintar cada país de un color distinto al de los países con los que comparte frontera (tocarse "
    "en un solo punto no cuenta). El teorema de los cuatro colores dice que con 4 siempre alcanza, para cualquier "
    "mapa. Se planteó en 1852 (Francis Guthrie, estudiante inglés, coloreando los condados de Inglaterra) y lo "
    "demostraron en 1976 Kenneth Appel y Wolfgang Haken, de la Universidad de Illinois, con una computadora que "
    "revisó 1,936 casos: fue la primera gran demostración hecha con computadora, y muchos matemáticos la "
    "aceptaron a regañadientes. Igual que Riemann esta semana. En Sudamérica 3 colores no alcanzan: Brasil, "
    "Bolivia, Paraguay y Argentina se tocan los cuatro entre sí. La pregunta difícil: ¿se puede completar el "
    "mapa con los colores que tengo, si sólo tengo 3 o si algunos países ya vienen pintados? Es NP-completa: "
    "verificar una coloración es rápido (revisar cada frontera), encontrarla no. Esto prepara la siguiente "
    "lámina: un sudoku es un mapa con 4 colores donde algunas casillas ya vienen pintadas."))
for pais in DATOS_SA:
    dibujar_pais(l.shapes, pais, X_SA, Y_SA, ESC_SA, BLANCO)
poner_etiquetas_sa(l.shapes, TENUE)
tarjeta(l.shapes, 5.3, 1.55, 7.45, 1.05, "El problema", "Pintar cada país de un color **distinto al de sus vecinos** "
        "(los que comparten frontera), usando los menos colores posibles.", tam=12)
g = m.grupo(l)
for pais in DATOS_SA:
    dibujar_pais(g.shapes, pais, X_SA, Y_SA, ESC_SA, COLORES_4[COLOR_SA[pais]])
poner_etiquetas_sa(g.shapes)
caja(g.shapes, 5.3, 2.8, 7.45, 1.55, AZUL_CL, None)
texto(g.shapes, 5.5, 2.9, 7.1, 0.65, "**Teorema de los cuatro colores (1976):** cualquier mapa se puede pintar con "
      "**4 colores** sin que dos vecinos tengan el mismo.", 14, AZUL_OSC)
texto(g.shapes, 5.5, 3.6, 7.1, 0.7, "Lo demostraron Kenneth Appel y Wolfgang Haken (Universidad de Illinois) con una "
      "computadora que revisó 1,936 casos. Fue la primera gran demostración hecha con computadora… como Riemann "
      "esta semana.", 11.5, TEXTO)
m.clic(l, g)
g = m.grupo(l)
for pais in ("BRA", "BOL", "PRY", "ARG"):
    dibujar_pais(g.shapes, pais, X_SA, Y_SA, ESC_SA, None, ROJO, 2.25)
caja(g.shapes, 5.3, 4.55, 7.45, 0.85, ROJO_CL, None)
texto(g.shapes, 5.5, 4.64, 7.1, 0.7, "**¿Y con 3?** Aquí no alcanza: **Brasil, Bolivia, Paraguay y Argentina** "
      "se tocan los cuatro entre sí, así que necesitan 4 colores distintos.", 12.5, "7F1D1D")
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 5.3, 5.6, 7.45, 0.95, MARINO, None)
texto(g.shapes, 5.5, 5.68, 7.1, 0.8, "Con 4 siempre alcanza. Pero si sólo tienes **3**, o si algunos países **ya vienen "
      "pintados** (como los números de un sudoku), **¿se puede completar?** Verificar es rápido (revisar cada "
      "frontera); encontrar cómo pintarlo, nadie sabe hacerlo rápido.", 12.5, BLANCO)
m.clic(l, g)

# =====================================================================================
# 12c · Convertir un problema en otro: del sudoku al mapa
SUDOKU = [[1, 2, 3, 4], [3, 4, 1, 2], [2, 1, 4, 3], [4, 3, 2, 1]]
VACIAS = {(0, 1), (0, 2), (1, 0), (1, 3), (2, 0), (2, 3), (3, 1), (3, 2)}
COLOR_NUM = {1: (AZUL_CL, AZUL), 2: (VERDE_CL, VERDE), 3: (AMBAR_CL, AMBAR), 4: (ROJO_CL, ROJO)}
LADO_S = 0.5


def tablero(formas, x0, y0, color=False, vecinas=False, lado=LADO_S, resuelto=False):
    for r in range(4):
        for c in range(4):
            f = BLANCO
            if color:
                f = COLOR_NUM[SUDOKU[r][c]][0]
            elif vecinas and r == 0 and c == 0:
                f = MORADO_CL
            elif vecinas and (r == 0 or c == 0 or (r < 2 and c < 2)):
                f = AMBAR_CL
            caja(formas, x0 + c * lado, y0 + r * lado, lado, lado, f, GRIS, 0)
            if not color and (resuelto or (r, c) not in VACIAS):
                texto(formas, x0 + c * lado, y0 + r * lado, lado, lado, str(SUDOKU[r][c]), 15 * lado / LADO_S,
                      MARINO, True, "c", "m")
    for k in (0, 2, 4):
        flecha(formas, x0 + k * lado, y0, x0 + k * lado, y0 + 4 * lado, MARINO, 2.5 * lado / LADO_S, False)
        flecha(formas, x0, y0 + k * lado, x0 + 4 * lado, y0 + k * lado, MARINO, 2.5 * lado / LADO_S, False)


l = m.lamina("¿Qué significa «convertir» un problema en otro?", "Ejemplo: un sudoku se convierte en el problema de "
             "colorear un mapa, como el de Sudamérica.", notas=(
    "Conectar con la lámina anterior: en el mapa, cada país es una región; los que comparten frontera son vecinos "
    "y no pueden repetir color; alcanzan 4 colores. El sudoku (4 × 4 para que quepa; las reglas son las del 9 × 9) "
    "es un «mapa» igual: cada casilla es un país; las casillas de la misma fila, columna o cuadro son vecinas "
    "(no pueden repetir), aunque en el dibujo no se toquen; cada número es un color (4 colores, como el mapa); y "
    "las casillas que ya traen número son países que ya vienen pintados. Señalar la casilla morada y sus 7 "
    "vecinas en amarillo. Pintar ese mapa sin que dos vecinas tengan el mismo color ES resolver el sudoku: "
    "después sólo se cambia cada color por su número. Por eso quien sepa colorear mapas rápido, resuelve "
    "sudokus rápido."))
caja(l.shapes, 0.55, 1.55, 5.95, 4.05, FONDO, BORDE)
texto(l.shapes, 0.75, 1.65, 5.6, 0.3, "1 · El mapa de la lámina anterior", 14, AZUL, True)
X_MINI, Y_MINI, ESC_MINI = 0.95, 2.1, 0.0505
for pais in DATOS_SA:
    dibujar_pais(l.shapes, pais, X_MINI, Y_MINI, ESC_MINI, COLORES_4[COLOR_SA[pais]], grosor=0.5)
texto(l.shapes, 3.4, 2.3, 2.95, 3.2, "- **Cada país** es una región.\n- Si comparten frontera, son **vecinos**: no "
      "repiten color.\n- Alcanzan **4 colores**.\n- Si algunos países **ya vienen pintados**, hay que respetarlos.",
      12, TEXTO, interlineado=1.15)
g = m.grupo(l)
caja(g.shapes, 6.75, 1.55, 6.0, 4.05, FONDO, BORDE)
texto(g.shapes, 6.95, 1.65, 5.6, 0.3, "2 · Un sudoku es un mapa así", 14, AZUL, True)
texto(g.shapes, 6.95, 2.0, 5.6, 0.95, "- **Cada casilla = un país.** Misma fila, columna o cuadro = **vecinas**.\n"
      "- **Cada número = un color**: 4 colores, como el mapa.\n- Las casillas con número **ya vienen pintadas**.",
      11.5, TEXTO)
tablero(g.shapes, 7.2, 3.05, vecinas=True)
texto(g.shapes, 6.95, 5.12, 2.5, 0.4, "En amarillo: las 7 vecinas\nde la casilla morada", 9.5, TENUE, alinear="c")
m.clic(l, g)
g = m.grupo(l)
flecha(g.shapes, 9.45, 4.05, 10.05, 4.05, MARINO, 2)
tablero(g.shapes, 10.2, 3.05, color=True)
texto(g.shapes, 9.95, 5.12, 2.5, 0.4, "1 = azul · 2 = verde\n3 = amarillo · 4 = rojo", 9.5, TENUE, alinear="c")
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.8, 12.2, 0.75, MARINO, None)
texto(g.shapes, 0.8, 5.88, 11.7, 0.6, "Pintar este «mapa» con 4 colores respetando los que ya vienen = **resolver el "
      "sudoku**. Quien sepa colorear mapas rápido, resuelve sudokus rápido.", 13, BLANCO)
m.clic(l, g)

# =====================================================================================
# 12 · ¿Un problema puede representar a todos?
l = m.lamina("¿Un problema puede representar a todos los demás?", "Ya escribimos un sudoku como un mapa. ¿Habrá "
             "un problema en el que se pueda escribir cualquier otro?", notas=(
    "Idea central antes del nombre: algunos problemas de NP, por sus características, son tan generales que "
    "cualquier otro problema de NP se puede escribir como uno de ellos (con una receta rápida). Otros son "
    "particulares: se pueden escribir como sudoku, pero no al revés. Una partida de Tetris, una pantalla de "
    "buscaminas, la tarjeta de regalo, colorear un mapa, factorizar, incluso los problemas fáciles de P: todos se "
    "pueden escribir como un sudoku (de cualquier tamaño). Al revés, nadie sabe escribir un sudoku como una "
    "factorización. Los que representan por completo a todo NP se llaman NP-completos: de ahí la palabra "
    "«completo». Igual que en la lámina anterior escribimos un sudoku como un mapa. Las contraseñas: el sistema "
    "guarda una «huella» de tu contraseña; encontrar una contraseña con esa huella se escribe como sudoku, pero "
    "nadie sabe escribir un sudoku como «encontrar una contraseña»."))
caja_texto(l.shapes, 5.3, 2.75, 2.7, 0.85, "Sudoku\n(de cualquier tamaño)", 15, ROJO, ROJO_CL, ROJO, True, grosor=2)
ESTILO_CLASE = {"P": (AZUL_CL, AZUL_OSC), "NP": (AMBAR_CL, "92400E"), "NP-completo": (ROJO_CL, ROJO)}


def etiqueta_clase(formas, x, y, clase):
    f, c = ESTILO_CLASE[clase]
    caja_texto(formas, x, y, 1.1, 0.26, clase, 8.5, c, f, c, True, redondeo=0.1, grosor=0.75)


fuentes_izq = [("Tetris", "NP-completo"), ("Buscaminas", "NP-completo"), ("Colorear un mapa", "NP-completo"),
               ("Tarjeta: ¿algunos productos suman?", "NP-completo")]
fuentes_der = [("Agente viajero", "NP-completo"), ("Factorizar", "NP"), ("Encontrar una contraseña", "NP"),
               ("¿Dos productos suman?", "P")]
g = m.grupo(l)
for k, (t, clase) in enumerate(fuentes_izq):
    y = 1.6 + k * 0.85
    f, c = ESTILO_CLASE[clase] if clase != "NP-completo" else (FONDO, MARINO)
    caja_texto(g.shapes, 1.6, y, 2.35, 0.5, t, 11.5, c, f, BORDE, True)
    etiqueta_clase(g.shapes, 0.45, y + 0.12, clase)
    flecha(g.shapes, 3.98, y + 0.25, 5.25, 3.17, VERDE, 2)
for k, (t, clase) in enumerate(fuentes_der):
    y = 1.6 + k * 0.85
    f, c = ESTILO_CLASE[clase] if clase != "NP-completo" else (FONDO, MARINO)
    caja_texto(g.shapes, 9.35, y, 2.25, 0.5, t, 11.5, c, f, BORDE, True)
    etiqueta_clase(g.shapes, 11.68, y + 0.12, clase)
    flecha(g.shapes, 9.32, y + 0.25, 8.05, 3.17, VERDE, 2)
etiqueta_clase(g.shapes, 6.1, 2.62, "NP-completo")
texto(g.shapes, 4.4, 2.3, 4.5, 0.3, "✓ todos se pueden escribir como un sudoku", 11.5, VERDE, True, "c")
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 5.05, 3.8, 3.2, 0.95, AMBAR_CL, None)
texto(g.shapes, 5.15, 3.86, 3.0, 0.85, "¿Y al revés? ¿Un sudoku se puede escribir como una factorización o una "
      "contraseña? **No se conoce cómo.**", 12, "78350F", alinear="c")
m.clic(l, g)
g = m.grupo(l)
tarjeta(g.shapes, 0.55, 4.95, 5.95, 1.0, "Factorizar y contraseñas: problemas particulares", "Se escriben como "
        "sudoku, pero no al revés: sólo se representan a sí mismos (hasta donde se sabe).", relleno=AMBAR_CL, color_titulo="92400E",
        tam=11.5)
tarjeta(g.shapes, 6.8, 4.95, 5.95, 1.0, "Sudoku: representa a todos", "Cualquier problema de NP se escribe como "
        "sudoku: quien resuelva sudokus rápido, resuelve todo NP.", relleno=ROJO_CL, color_titulo=ROJO, tam=11.5)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 6.1, 12.2, 0.55, MARINO, None)
texto(g.shapes, 0.8, 6.18, 11.7, 0.4, "Los problemas que representan **por completo** a todo NP se llaman "
      "**NP-completos**. De ahí la palabra «completo».", 14, BLANCO)
m.clic(l, g)

# =====================================================================================
# 12 · NP-completo: la definición y la llave maestra
FILAS_TETRIS = ["..TTT.", "...T..", "......", "......", "......", "A.....", "AA..BB", "AAC.BD", "CCC.DD"]
COLOR_TETRIS = {"T": MORADO, "A": AZUL, "B": VERDE, "C": AMBAR, "D": ROJO}


def dibujar_tetris(formas, x0, y0, lado):
    caja(formas, x0, y0, 6 * lado, 9 * lado, "F1F5F9", MARINO, 0, grosor=1.5)
    for r, fila in enumerate(FILAS_TETRIS):
        for c, letra in enumerate(fila):
            if letra != ".":
                caja(formas, x0 + c * lado, y0 + r * lado, lado, lado, COLOR_TETRIS[letra], BLANCO, 0, grosor=0.75)


MINAS = {(0, 3), (2, 1), (3, 4)}
OCULTAS = MINAS | {(0, 4), (4, 4), (2, 0)}
COLOR_NUMERO_MINA = {1: AZUL, 2: VERDE, 3: ROJO}


def dibujar_buscaminas(formas, x0, y0, lado):
    for r in range(5):
        for c in range(5):
            x, y = x0 + c * lado, y0 + r * lado
            if (r, c) in OCULTAS:
                caja(formas, x, y, lado, lado, "CBD5E1", "94A3B8", 0, grosor=1)
                continue
            caja(formas, x, y, lado, lado, BLANCO, BORDE, 0)
            vecinas = sum(1 for (a, b) in MINAS if abs(a - r) <= 1 and abs(b - c) <= 1)
            if vecinas:
                texto(formas, x, y, lado, lado, str(vecinas), 15 * lado / 0.36, COLOR_NUMERO_MINA[vecinas], True,
                      "c", "m")


def dibujar_precios(formas, x0, y0):
    caja_texto(formas, x0, y0, 1.8, 0.42, "🎁 Saldo: $80", 13, MARINO, AMBAR_CL, AMBAR, True)
    for k, precio in enumerate(("$50", "$30", "$20", "$45", "$15", "$25")):
        caja_texto(formas, x0 + (k % 2) * 0.95, y0 + 0.55 + (k // 2) * 0.45, 0.85, 0.36, precio, 13, AZUL_OSC, AZUL_CL,
                   None, True)


CIUDADES = [(0.15, 0.35), (0.85, 0.1), (1.6, 0.4), (1.55, 1.3), (0.95, 0.9), (0.8, 1.7), (0.15, 1.25)]
RUTA = [0, 1, 4, 2, 3, 5, 6, 0]


def dibujar_ciudades(formas, x0, y0):
    for a, b in zip(RUTA, RUTA[1:]):
        (xa, ya), (xb, yb) = CIUDADES[a], CIUDADES[b]
        flecha(formas, x0 + xa, y0 + ya, x0 + xb, y0 + yb, AZUL, 2, False)
    for k, (x, y) in enumerate(CIUDADES):
        caja_texto(formas, x0 + x - 0.13, y0 + y - 0.13, 0.26, 0.26, "ABCDEFG"[k], 9, BLANCO,
                   ROJO if k == 0 else MARINO, None, True, redondeo=0.13)


def dibujar_mapa_mini(formas, x0, y0, esc):
    pintados = {"BRA": AZUL_CL, "ARG": VERDE_CL, "PER": AMBAR_CL}
    for pais in DATOS_SA:
        dibujar_pais(formas, pais, x0, y0, esc, pintados.get(pais, BLANCO), grosor=0.5)


l = m.lamina("NP-completo: la llave maestra de NP", "Ya tienen nombre: los problemas que representan a todo NP.",
             notas=(
    "Insistir en qué significa «todos»: TODOS los problemas de NP, no sólo los que se parecen. Ejemplo puntual: "
    "si mañana alguien inventa un método rápido para el sudoku, también resuelve rápido Tetris: convierte la "
    "partida de Tetris en un sudoku (existe una receta rápida para hacerlo; es larga y no la vamos a ver), "
    "resuelve ese sudoku y traduce la respuesta. Lo mismo con buscaminas, la tarjeta de regalo y hasta "
    "factorizar y encontrar contraseñas. Por eso se le llama llave maestra. Historia: Stephen Cook (1971) y "
    "Leonid Levin (1973) encontraron el primero; Richard Karp (1972) mostró 21 más; hoy se conocen miles."))
caja(l.shapes, 0.55, 1.55, 12.2, 0.95, ROJO_CL, None)
texto(l.shapes, 0.8, 1.64, 11.7, 0.8, "Un problema es **NP-completo** cuando está en NP y **cualquier** problema de "
      "NP se puede **convertir** en él con una receta rápida: lo representa **por completo**.", 15, "7F1D1D")
texto(l.shapes, 0.55, 2.68, 12.2, 0.3, "Ejemplo: ¿resolver rápido el sudoku resuelve rápido Tetris? Sí.", 14, AZUL, True)
pasos_npc = [("1", "Tienes una partida de **Tetris**: ¿se pueden limpiar todas las filas?"),
             ("2", "La **conviertes** en un sudoku con la receta (rápida, aunque larga)."),
             ("3", "**Resuelves** el sudoku con tu método rápido y **traduces** la respuesta a Tetris.")]
for k, (n_, t_) in enumerate(pasos_npc):
    x = 0.55 + k * 4.2
    g = m.grupo(l)
    caja(g.shapes, x, 3.05, 3.8, 2.3, FONDO, BORDE)
    caja_texto(g.shapes, x + 0.15, 3.15, 0.4, 0.4, n_, 14, BLANCO, AZUL, None, True, redondeo=0.2)
    texto(g.shapes, x + 0.65, 3.13, 3.05, 0.6, t_, 11.5, TEXTO)
    if k == 0:
        dibujar_tetris(g.shapes, x + 1.4, 3.8, 0.16)
    elif k == 1:
        dibujar_tetris(g.shapes, x + 0.55, 3.95, 0.12)
        flecha(g.shapes, x + 1.4, 4.5, x + 2.0, 4.5, MARINO, 2)
        tablero(g.shapes, x + 2.15, 4.0, lado=0.27)
    else:
        tablero(g.shapes, x + 1.2, 3.85, lado=0.3, resuelto=True)
        texto(g.shapes, x + 0.2, 5.07, 3.4, 0.25, "→ «sí» o «no» para Tetris", 10.5, VERDE, True, "c")
    if k < 2:
        flecha(g.shapes, x + 3.83, 4.2, x + 4.17, 4.2, MARINO, 2)
    m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.55, 12.2, 1.0, PIZARRA, None)
texto(g.shapes, 0.85, 5.65, 11.6, 0.85, "🔑 Como la **llave maestra** de un hotel: abre todos los cuartos. Un método "
      "rápido para el sudoku resolvería rápido **todo NP**: rutas de reparto, Tetris, buscaminas, ¡hasta factorizar "
      "y encontrar contraseñas! Eso sería P = NP.", 13.5, BLANCO)
m.clic(l, g)

# =====================================================================================
# 12e · Galería de problemas NP-completos, con imagen
l = m.lamina("Algunos problemas NP-completos", "Todos están en NP, y cada uno representa a todo NP. Para ninguno se "
             "conoce un método rápido.", notas=(
    "Uno por clic. Sudoku: de cualquier tamaño. Agente viajero (Karp, 1972): la versión de sí o no, ¿hay una ruta "
    "de menos de K km que pase por todas las ciudades? Es el problema de las paqueterías y apps de reparto. "
    "Contrastar con Google Maps: ir de un punto a otro (Dijkstra) es P; pasar por todos es NP-completo. La versión "
    "«encuentra LA ruta más corta» es todavía más difícil de verificar (NP-difícil). Tetris: versión en la que conoces todas las piezas que van a caer "
    "(MIT, 2002). Buscaminas: ¿hay una forma de acomodar las minas que respete todos los números? (Richard Kaye, "
    "2000); en el dibujo sí la hay. Tarjeta de regalo: suma de subconjuntos; aquí sí: 50 + 30 o 45 + 20 + 15. "
    "Mapa: con 3 colores y Brasil, Argentina y Perú ya pintados, ¿se puede completar? Para todos, verificar una "
    "respuesta es rápido; encontrarla, nadie sabe hacerlo rápido."))
galeria = [("Sudoku", "¿Este tablero tiene solución? De cualquier tamaño: 9×9, 16×16, 25×25…"),
           ("Agente viajero", "¿Hay una ruta que pase por **todas** las ciudades y regrese en menos de 500 km? "
            "(Ir sólo de A a B, como Google Maps, sí es rápido: P.)"),
           ("Tarjeta de regalo", "¿Algunos productos (los que sean) suman exactamente $80?"),
           ("Tetris", "Si conoces todas las piezas que van a caer, ¿puedes limpiar todas las filas?"),
           ("Buscaminas", "Con estos números, ¿hay forma de acomodar las minas? ¿La pantalla es posible?"),
           ("Colorear un mapa", "Con 3 colores y algunos países ya pintados, ¿se puede completar?")]
for k, (t, q) in enumerate(galeria):
    x = 0.55 + (k % 3) * 4.13
    y = 1.5 + (k // 3) * 2.27
    g = m.grupo(l)
    caja(g.shapes, x, y, 3.95, 2.15, FONDO, BORDE)
    xi, yi = x + 0.15, y + 0.17
    if t == "Sudoku":
        tablero(g.shapes, xi, yi, lado=0.45)
    elif t == "Agente viajero":
        dibujar_ciudades(g.shapes, xi, yi)
    elif t == "Tarjeta de regalo":
        dibujar_precios(g.shapes, xi, yi)
    elif t == "Tetris":
        dibujar_tetris(g.shapes, xi + 0.3, yi, 0.2)
    elif t == "Buscaminas":
        dibujar_buscaminas(g.shapes, xi, yi, 0.36)
    else:
        dibujar_mapa_mini(g.shapes, xi + 0.3, yi, 0.027)
    texto(g.shapes, x + 2.1, y + 0.15, 1.75, 0.3, t, 13.5, ROJO, True)
    texto(g.shapes, x + 2.1, y + 0.55, 1.75, 1.5, q, 11, TEXTO)
    m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 6.1, 12.2, 0.55, MARINO, None)
texto(g.shapes, 0.8, 6.18, 11.7, 0.4, "🔑 Si alguien resolviera rápido **cualquiera** de los seis, tendría la llave "
      "maestra: caería todo NP (P = NP).", 13.5, BLANCO)
m.clic(l, g)

# =====================================================================================
# 12b · Comparación P, NP y NP-completo
l = m.lamina("Comparemos: un problema P, uno NP y uno NP-completo", "Los tres se pueden verificar rápido (los tres "
             "están en NP). La diferencia está en resolverlos.", notas=(
    "Ir columna por columna. P: dos productos que suman el saldo, dos for, n². NP: factorizar, encontrar los dos "
    "primos que multiplicados dan un número. Verificar es una multiplicación: 53 × 61 = 3,233. Con 3,233 el for "
    "de clase encuentra el 53 en unas 50 divisiones, pero con números de 600 dígitos (los que usa la criptografía) "
    "son hasta 10⁶⁰⁰ y "
    "nadie conoce un método rápido. Recordar la lámina de los primos: AKS dice SI es primo, no cuáles son los "
    "factores. Hasta donde se sabe no es NP-completo (no está demostrado, pero casi nadie lo cree). NP-completo: "
    "suma de subconjuntos (algunos productos, los que sean). Qué arrastra cada uno: siguiente lámina."))
COLS_C = [("", 2.6), ("P", 3.2), ("NP (no se cree NP-completo)", 3.2), ("NP-completo", 3.2)]
fondos = {1: (AZUL_CL, AZUL_OSC), 2: (AMBAR_CL, "92400E"), 3: (ROJO_CL, ROJO)}
xs = [0.55]
for _, w in COLS_C[:-1]:
    xs.append(xs[-1] + w)
filas_c = [("Ejemplo", "¿**Dos** productos suman exacto mi saldo?",
            "Factorizar: ¿qué dos primos multiplicados dan este número? (ej.: **3,233**)",
            "¿**Algunos** productos (los que sean) suman exacto mi saldo?"),
           ("¿Verificar una respuesta es rápido?", "✓ Sí: sumar dos precios", "✓ Sí: 53 × 61 = 3,233",
            "✓ Sí: sumar los elegidos (un for)"),
           ("¿Resolverlo es rápido?", "✓ Sí: dos for (n²)", "✗ Con 600 dígitos no se conoce un método rápido "
            "(fuerza bruta: 10⁶⁰⁰ divisiones)", "✗ No se conoce: probar 2ⁿ combinaciones")]
Y_C, ALTO_H, ALTO_F = 1.6, 0.55, 0.92
for k, (t, w) in enumerate(COLS_C):
    if k == 0:
        continue
    f, c = fondos[k]
    caja_texto(l.shapes, xs[k], Y_C, w, ALTO_H, t, 15, c, f, BORDE, True, redondeo=0)
for r, fila in enumerate(filas_c):
    caja_texto(l.shapes, xs[0], Y_C + ALTO_H + r * ALTO_F, COLS_C[0][1], ALTO_F, fila[0], 12.5, MARINO, FONDO, BORDE,
               True, alinear="l", redondeo=0)
for k in (1, 2, 3):
    g = m.grupo(l)
    for r, fila in enumerate(filas_c):
        t = fila[k]
        color = VERDE if t.startswith("✓") else ROJO if t.startswith("✗") else TEXTO
        caja_texto(g.shapes, xs[k], Y_C + ALTO_H + r * ALTO_F, COLS_C[k][1], ALTO_F, t, 12, color, BLANCO, BORDE,
                   False, redondeo=0)
    m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.3, 12.2, 0.6, MARINO, None)
texto(g.shapes, 0.8, 5.4, 11.7, 0.4, "Verificar: los tres rápido. Resolver: sólo P rápido. ¿Y si mañana alguien "
      "resolviera rápido alguno? Siguiente lámina.", 14, BLANCO)
m.clic(l, g)

# =====================================================================================
# 12d · ¿Qué cae si alguien resuelve rápido…? La conversión va en una sola dirección
l = m.lamina("Si mañana alguien resuelve rápido…, ¿qué más cae?", "Los NP-completos representan a todo NP; "
             "factorizar y las contraseñas son casos particulares.", notas=(
    "Leer renglón por renglón. Los problemas de P ya eran rápidos: no arrastran nada. Factorizar rápido rompería "
    "el candado de las compras en línea, pero el sudoku seguiría difícil: hasta donde se sabe, no hay forma de "
    "convertir un sudoku en una factorización. El sudoku es NP-completo: cualquier problema de NP se "
    "convierte en él, también factorizar; resolverlo rápido tumba todo NP (P = NP). La clave es la dirección de la "
    "conversión: de factorizar hacia el sudoku sí hay receta; del sudoku hacia factorizar no se conoce. Por eso los "
    "NP-completos son los «representantes» de todo NP y factorizar no está entre ellos. Matiz: no está demostrado "
    "que factorizar no sea NP-completo, pero casi nadie lo cree. Analogía: la llave maestra abre el cuarto de "
    "factorizar; la llave de ese cuarto no abre los demás."))
COLS_Q = [("Si mañana alguien resuelve rápido…", 3.8), ("¿Caen los de P?", 2.4), ("¿Caen factorizar y contraseñas?", 2.6),
          ("¿Cae el sudoku (y todo NP)?", 3.4)]
xq = [0.55]
for _, w in COLS_Q[:-1]:
    xq.append(xq[-1] + w)
for k, (t, w) in enumerate(COLS_Q):
    caja_texto(l.shapes, xq[k], 1.5, w, 0.55, t, 12.5, BLANCO, MARINO, BORDE, True, redondeo=0)
filas_q = [("un problema de **P**\n(¿dos productos suman mi saldo?)", AZUL_CL, AZUL_OSC,
            ("Ya eran rápidos", "✗ No", "✗ No")),
           ("**factorizar** o una **contraseña**\n(NP: casos particulares)", AMBAR_CL, "92400E",
            ("Ya eran rápidos", "✓ Sí: se rompe el candado de las compras en línea", "✗ No, hasta donde se sabe")),
           ("el **sudoku**\n(NP-completo)", ROJO_CL, ROJO,
            ("Ya eran rápidos", "✓ Sí", "✓ Sí: cae **todo NP**. P = NP"))]
for r, (t, f, c, celdas) in enumerate(filas_q):
    g = m.grupo(l)
    y = 2.05 + r * 0.7
    caja_texto(g.shapes, xq[0], y, COLS_Q[0][1], 0.7, t, 12, c, f, BORDE, alinear="l", redondeo=0)
    for k, celda in enumerate(celdas):
        color = VERDE if celda.startswith("✓") else ROJO if celda.startswith("✗") else TENUE
        caja_texto(g.shapes, xq[k + 1], y, COLS_Q[k + 1][1], 0.7, celda, 12, color, BLANCO, BORDE,
                   celda.startswith(("✓", "✗")), redondeo=0)
    m.clic(l, g)

# La conversión va en una sola dirección
g = m.grupo(l)
texto(g.shapes, 0.55, 4.3, 12.2, 0.3, "¿Por qué? La conversión va en una sola dirección", 14, AZUL, True)
cajas_dir = [("Un problema de P", AZUL_CL, AZUL_OSC, 1.0), ("Factorizar o contraseña", AMBAR_CL, "92400E", 5.1),
             ("Sudoku (NP-completo)", ROJO_CL, ROJO, 9.2)]
for t, f, c, x in cajas_dir:
    caja_texto(g.shapes, x, 4.95, 3.1, 0.55, t, 13, c, f, None, True)
for x1, x2 in ((4.1, 5.1), (8.2, 9.2)):
    flecha(g.shapes, x1 + 0.05, 5.1, x2 - 0.05, 5.1, VERDE, 2.25)
    flecha(g.shapes, x2 - 0.05, 5.36, x1 + 0.05, 5.36, ROJO, 1.5, punteada=True)
texto(g.shapes, 4.1, 4.68, 1.0, 0.25, "✓ se convierte", 9, VERDE, True, "c")
texto(g.shapes, 8.2, 4.68, 1.0, 0.25, "✓ se convierte", 9, VERDE, True, "c")
texto(g.shapes, 4.1, 5.5, 1.0, 0.25, "✗ no se conoce", 9, ROJO, True, "c")
texto(g.shapes, 8.2, 5.5, 1.0, 0.25, "✗ no se conoce", 9, ROJO, True, "c")
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.9, 12.2, 0.75, MARINO, None)
texto(g.shapes, 0.8, 5.98, 11.7, 0.6, "Los **NP-completos representan a todo NP**: cualquiera se convierte en ellos. "
      "**Factorizar y las contraseñas son casos particulares**: se convierten en el sudoku, pero el sudoku no en "
      "ellos. Por eso no son NP-completos (hasta donde se sabe).", 12.5, BLANCO)
m.clic(l, g)

# =====================================================================================
# 13 · El mapa: dos mundos posibles
l = m.lamina("El mapa: dos mundos posibles", "Todavía no sabemos en cuál vivimos.", notas=(
    "Izquierda: lo que cree la mayoría. P está dentro de NP, y los NP-completos son la parte más difícil de NP, "
    "fuera de P. Derecha: si alguien demuestra P = NP, todo se junta: lo que se verifica rápido se resuelve rápido. "
    "(Detalle técnico que no hace falta en clase: si P = NP, casi todos los problemas de P serían también "
    "NP-completos.) Señalar dónde quedan los ejemplos que hemos visto."))
caja(l.shapes, 0.55, 1.5, 6.0, 5.0, FONDO, BORDE)
texto(l.shapes, 0.75, 1.62, 5.6, 0.3, "Si P ≠ NP (lo que cree la mayoría)", 14, MARINO, True)
caja(l.shapes, 0.85, 2.0, 5.4, 3.9, AMBAR_CL, AMBAR, forma=MSO_SHAPE.OVAL, grosor=2)
texto(l.shapes, 2.95, 2.15, 1.2, 0.3, "NP", 18, "92400E", True, "c")
caja(l.shapes, 1.15, 2.6, 2.5, 2.7, AZUL_CL, AZUL, forma=MSO_SHAPE.OVAL, grosor=2)
texto(l.shapes, 1.15, 2.9, 2.5, 0.3, "P", 18, AZUL_OSC, True, "c")
texto(l.shapes, 1.6, 3.35, 1.95, 1.5, "• precio más alto\n• ordenar\n• dos productos\n• ¿es primo?", 11, AZUL_OSC)
caja(l.shapes, 3.8, 2.6, 2.2, 2.7, ROJO_CL, ROJO, forma=MSO_SHAPE.OVAL, grosor=2)
texto(l.shapes, 3.8, 2.9, 2.2, 0.5, "NP-\ncompleto", 13, ROJO, True, "c")
texto(l.shapes, 4.2, 3.7, 1.75, 1.4, "• sudoku\n• agente viajero\n• buscaminas\n• colorear mapas\n• subconjuntos", 11, "7F1D1D")
texto(l.shapes, 1.9, 5.35, 3.3, 0.3, "• factorizar      • contraseñas", 11, "92400E", True, "c")
g = m.grupo(l)
caja(g.shapes, 6.75, 1.5, 6.0, 5.0, FONDO, BORDE)
texto(g.shapes, 6.95, 1.62, 5.6, 0.3, "Si P = NP", 14, MARINO, True)
caja(g.shapes, 7.35, 2.05, 4.8, 4.2, VERDE_CL, VERDE, forma=MSO_SHAPE.OVAL, grosor=2)
texto(g.shapes, 7.35, 3.45, 4.8, 0.5, "P = NP = NP-completo", 20, "14532D", True, "c")
texto(g.shapes, 7.75, 4.2, 4.0, 1.2, "Todo lo que se verifica rápido\nse resuelve rápido: las rutas\nde reparto, el sudoku… "
      "y también\nadivinar contraseñas.", 12, "14532D", alinear="c")
m.clic(l, g)

# =====================================================================================
# 14 · ¿Qué se busca demostrar?
l = m.lamina("Entonces, ¿qué se busca demostrar?", "Una duda frecuente: «si muchos problemas de NP ya resultaron estar "
             "en P, ¿no se trata de demostrar que los NP-completos están en P?»", notas=(
    "Sí, con un matiz. Todo P ya está dentro de NP, así que la pregunta no es sobre los problemas fáciles. "
    "Algunos problemas que parecían difíciles resultaron estar en P: los primos (2002) y la programación lineal "
    "(Leonid Khachiyan, matemático soviético, 1979). Pero ninguno de esos era NP-completo. Para demostrar P = NP "
    "basta encontrar un algoritmo polinomial para UN NP-completo (cualquiera: todos se traducen entre sí). Para "
    "demostrar P ≠ NP hay que probar que NINGÚN algoritmo posible, ni los que aún no se inventan, resuelve rápido "
    "un NP-completo. Demostrar que algo es imposible para todos los algoritmos es muchísimo más difícil."))
tarjeta(l.shapes, 0.55, 1.65, 3.95, 2.6, "1 · Lo que ya pasó", "Algunos problemas de NP que parecían difíciles "
        "resultaron estar en P: **¿es primo?** (2002) y la **programación lineal** (Leonid Khachiyan, matemático "
        "soviético, 1979). Pero **ninguno era NP-completo**.", tam=12)
g = m.grupo(l)
tarjeta(g.shapes, 4.68, 1.65, 3.95, 2.6, "2 · Para demostrar P = NP", "Basta con **un** algoritmo polinomial para "
        "**un** solo problema NP-completo, el que sea: como todo NP se convierte en él, caería todo NP.",
        relleno=VERDE_CL, color_titulo=VERDE, tam=12)
m.clic(l, g)
g = m.grupo(l)
tarjeta(g.shapes, 8.81, 1.65, 3.94, 2.6, "3 · Para demostrar P ≠ NP", "Hay que probar que **ningún** algoritmo "
        "posible, ni los que aún no se inventan, resuelve rápido un NP-completo. Demostrar lo imposible es mucho "
        "más difícil.", relleno=ROJO_CL, color_titulo=ROJO, tam=12)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 4.5, 12.2, 1.0, AZUL_CL, None)
texto(g.shapes, 0.8, 4.62, 11.7, 0.8, "En resumen: **P = NP ⇔ algún problema NP-completo está en P.** Por eso la "
      "pregunta no es sobre los problemas fáciles de NP, sino sobre los más difíciles.", 15, AZUL_OSC)
m.clic(l, g)
g = m.grupo(l)
texto(g.shapes, 0.55, 5.75, 12.2, 0.8, "¿Qué opinan los expertos? En una encuesta de William Gasarch (informático "
      "estadounidense, 2019), **88 %** cree que P ≠ NP. Una minoría, como Donald Knuth (autor de «The Art of "
      "Computer Programming»), sospecha que P = NP.", 12.5, TEXTO)
m.clic(l, g)

# =====================================================================================
# 15 · ¿Por qué importa?
l = m.lamina("¿Por qué importa? Lo bueno y lo peligroso de P = NP", "Mucho de lo que usas todos los días depende de "
             "la respuesta.", notas=(
    "Lo peligroso: la criptografía de los bancos, de WhatsApp y de las contraseñas se basa en problemas fáciles "
    "de verificar y difíciles de resolver. RSA depende de que factorizar números grandes sea difícil; factorizar "
    "está en NP. Si P = NP con un algoritmo práctico, ese candado se abre. Lo bueno: rutas de reparto óptimas, "
    "horarios sin choques, diseño de medicinas, y las computadoras encontrarían demostraciones matemáticas casi "
    "solas. El matiz: un algoritmo polinomial de n¹⁰⁰ pasos no sirve en la práctica, y la demostración podría "
    "no dar el algoritmo."))
tarjeta(l.shapes, 0.55, 1.55, 5.95, 2.5, "🔓 Lo peligroso", "- Contraseñas, bancos y WhatsApp usan problemas fáciles de "
        "**verificar** y difíciles de **resolver**.\n- Ej.: multiplicar dos primos es fácil; regresar del resultado "
        "a los primos (**factorizar**) es difícil. Si P = NP, ese candado se podría abrir.", relleno=ROJO_CL,
        color_titulo=ROJO, tam=12)
tarjeta(l.shapes, 6.8, 1.55, 5.95, 2.5, "🚀 Lo bueno", "- Rutas óptimas para paqueterías y apps de comida (agente viajero).\n- "
        "Horarios sin choques, diseño de medicinas y de chips.\n- Encontrar demostraciones sería casi tan fácil como "
        "verificarlas.", relleno=VERDE_CL, color_titulo=VERDE, tam=12)
g = m.grupo(l)
caja(g.shapes, 0.55, 4.3, 12.2, 1.0, AMBAR_CL, None)
texto(g.shapes, 0.8, 4.42, 11.7, 0.8, "El matiz: un algoritmo de **n¹⁰⁰** pasos es polinomial, pero inútil en la "
      "práctica. Y una demostración podría probar que el algoritmo existe **sin decir cuál es**.", 13.5, "78350F")
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.5, 12.2, 1.0, PIZARRA, None)
texto(g.shapes, 0.8, 5.62, 11.7, 0.8, "¿Y la hipótesis de Riemann? Habla de los primos, pero demostrarla **no da** "
      "una forma rápida de factorizar: la criptografía sigue igual.", 13.5, BLANCO)
m.clic(l, g)

# =====================================================================================
# 16 · Quizás se pregunten
l = m.lamina("Quizás se pregunten", "Sobre P, NP y la noticia.", notas=(
    "El rumor se aclara en el «Para llevar» del final: aquí sólo se responde que no hay artículo. "
    "Navier–Stokes y Riemann muestran que la IA ya produce demostraciones; falta que los humanos las entiendan."))
faq = [("¿NP quiere decir «no polinomial»?", "No: «polinomial **no determinista**». Y todo lo que está en P también "
        "está en NP."),
       ("¿Cómo se demuestra que algo es NP-completo?", "Convirtiendo en él un problema que ya se sabe que es "
        "NP-completo, como hicimos con el sudoku y el mapa."),
       ("¿Una IA podría resolver P vs NP?", "Ya produce demostraciones que una computadora verifica (Navier–Stokes, Riemann). "
        "Pero falta que los humanos las revisen y entiendan."),
       ("¿Y si mañana alguien dice que lo logró?", "Busca el artículo, quién lo revisó y si una computadora lo verificó. "
        "Ha habido cientos de «demostraciones» falsas.")]
for i, (q, a) in enumerate(faq):
    x = 0.55 + (i % 2) * 6.25
    y = 1.6 + (i // 2) * 2.35
    caja(l.shapes, x, y, 5.95, 2.1, FONDO, BORDE)
    texto(l.shapes, x + 0.22, y + 0.18, 5.5, 0.35, q, 14, MARINO, True)
    g = m.grupo(l)
    texto(g.shapes, x + 0.22, y + 0.7, 5.5, 1.3, a, 13, TEXTO)
    m.clic(l, g)

# =====================================================================================
# 17 · Ejercicio de clasificación
l = m.lamina("Ejercicio · ¿P, NP o NP-completo?", "¿Conocemos una forma rápida de resolverlo? "
             "Discute con tu compañero; después revisamos con un clic.", notas=(
    "Ir uno por uno. El 3 y el 4 son el contraste de hoy: con exactamente dos productos son dos for (n²); con "
    "cualquier cantidad son 2ⁿ combinaciones. El 5 y el 6 son el otro contraste: saber si es primo es rápido "
    "(AKS), encontrar los factores no. El 7 es verificar, no resolver: está en P. El 8 es el agente viajero: "
    "NP-completo (Richard Karp, 1972). Contrastar con Google Maps (ir de A a B), que es P. El 9 es como factorizar: verificar es probar una contraseña (rápido), pero "
    "nadie sabe encontrarla rápido y no se cree que sea NP-completo. Ojo: las contraseñas débiles caen por "
    "diccionario («123456»), eso es otro tema."))
clasif = [("1", "Encontrar el precio más alto de una lista", "P · un for: n pasos", VERDE),
          ("2", "Ordenar una lista de calificaciones", "P · merge sort: n log n", VERDE),
          ("3", "¿Hay **dos** productos que sumen exacto mi saldo?", "P · dos for: n²", VERDE),
          ("4", "¿Hay **algunos** productos (los que sean) que sumen exacto mi saldo?", "NP-completo · 2ⁿ", ROJO),
          ("5", "¿Este número de 300 dígitos **es primo**?", "P · AKS (2002)", VERDE),
          ("6", "¿Qué dos primos multiplicados dan este número de 300 dígitos?", "NP · nadie sabe rápido", AMBAR),
          ("7", "Me dan un sudoku lleno: ¿está bien resuelto?", "P · sólo verificar", VERDE),
          ("8", "Un repartidor: ¿hay una ruta por sus 20 entregas de menos de 30 km?", "NP-completo", ROJO),
          ("9", "Encontrar la contraseña de una cuenta sin probar todas", "NP · nadie sabe rápido", AMBAR)]
FONDO_RESP = {VERDE: VERDE_CL, ROJO: ROJO_CL, AMBAR: AMBAR_CL}
encabezados(l.shapes, 0.55, 1.6, [("#", 0.6), ("Problema", 7.9), ("Respuesta", 3.7)], 0.36, tam=12)
for i, (n, p, r, col) in enumerate(clasif):
    y = 1.96 + i * 0.5
    renglon(l.shapes, 0.55, y, [(n, 0.6), (p, 7.9), ("", 3.7)], 0.5, tam=13, alinear={1: "l"}, negritas={0: True})
    g = m.grupo(l)
    caja_texto(g.shapes, 9.05 + 0.08, y + 0.06, 3.7 - 0.16, 0.38, r, 12.5, col, FONDO_RESP[col], None, True)
    m.clic(l, g)

# =====================================================================================
# Para llevar · Parte 1
l = m.oscura(notas=(
    "Último clic: la verdad del rumor. Nadie ha demostrado P = NP. Lo que sí se publicó el 23 de noviembre: "
    "Anthropic y OpenAI, por separado, publicaron demostraciones hechas por IA de VP ≠ VNP, la versión algebraica "
    "de P vs NP que propuso Leslie Valiant (informático británico) en 1979. En lugar de problemas de sí o no, "
    "compara fórmulas con sumas y multiplicaciones: ¿hay fórmulas que se escriben corto pero no se calculan "
    "rápido? Ningún humano las ha revisado completas y no implican P ≠ NP. Lección: verificar la fuente."))
texto(l.shapes, 0.8, 0.55, 11, 0.6, "Para llevar", 30, BLANCO, True)
llevar = [("Resolver vs verificar", "Revisar un sudoku lleno es rápido; llenarlo puede ser explosivo (2ⁿ)."),
          ("P", "Lo que se **resuelve** rápido (n, n log n, n²…). Buscar, ordenar, ¿es primo?"),
          ("NP", "Lo que se **verifica** rápido si te dan una posible solución. Todo P está en NP."),
          ("NP-completo", "Los más difíciles de NP: si uno se resuelve rápido, todos. P = NP ⇔ uno de ellos está en P."),
          ("Convertir", "Un sudoku se convierte en colorear un mapa: quien resuelva rápido uno, resuelve el otro.")]
for i, (t, c) in enumerate(llevar):
    x = 0.8 + (i % 3) * 3.95
    y = 1.6 + (i // 3) * 2.05
    caja(l.shapes, x, y, 3.75, 1.8, PIZARRA, None, 0.08)
    texto(l.shapes, x + 0.22, y + 0.2, 3.3, 0.3, t, 14, ACENTOS[i], True)
    texto(l.shapes, x + 0.22, y + 0.6, 3.3, 1.1, c, 12.5, "E2E8F0", color_codigo="93C5FD")
g = m.grupo(l)
caja(g.shapes, 8.7, 3.65, 3.75, 1.8, "7F1D1D", None, 0.08)
texto(g.shapes, 8.92, 3.85, 3.3, 0.3, "¿Y el rumor?", 14, "FCA5A5", True)
texto(g.shapes, 8.92, 4.2, 3.3, 1.2, "Nadie ha demostrado P = NP. Lo que sí se publicó: dos laboratorios de IA "
      "presentaron demostraciones de una **versión algebraica** (VP ≠ VNP), aún sin revisión humana.", 12, "FEE2E2")
m.clic(l, g)
texto(l.shapes, 0.8, 5.95, 11.7, 0.8, "¿Todo lo que se verifica rápido se resuelve rápido? Nadie lo sabe, y vale un "
      "millón de dólares.", 16, "CBD5E1", alinear="c")

guardar_mazo(m, "Clase_23_Parte_1_26_Nov_2026_P_NP_y_NP_completo")

# =====================================================================================
# PARTE 2 · Mundo laboral y dos índices
# =====================================================================================
m = Mazo()
m.gifs = []

# =====================================================================================
# 1 · Portada
l = m.oscura(notas=(
    "Primero el vistazo al mundo laboral: el portafolio en GitHub. Después, dos índices, que en el "
    "laboratorio del martes no alcanzamos a ver con calma."))
texto(l.shapes, 0.8, 2.0, 7.0, 1.4, 'Dos índices', 40, BLANCO, True)
texto(l.shapes, 0.8, 3.55, 7.0, 0.5, 'i y j sobre la misma lista\ny listas de listas', 16, "CBD5E1")
texto(l.shapes, 0.8, 4.45, 7.0, 0.3, "Clase 23 · Jueves 26 de noviembre de 2026 · Aula", 16, GRIS)
agenda = [('1', 'Mundo laboral', 'tu GitHub'), ('2', 'Repaso', 'un índice'), ('3', 'Dos for anidados', 'una cuadrícula'), ('4', 'Prueba de escritorio', 'i y j paso a paso'), ('5', 'Listas de listas', 'cine y hotel'), ('6', 'Práctica', 'y errores comunes')]
for i, (a, quien, idea) in enumerate(agenda):
    y = 1.35 + i * 0.78
    caja(l.shapes, 8.05, y, 4.75, 0.64, PIZARRA, None, 0.08)
    caja(l.shapes, 8.05, y, 0.09, 0.64, ACENTOS[i], None, 0)
    texto(l.shapes, 8.3, y + 0.2, 0.45, 0.25, a, 12, ACENTOS[i], True)
    texto(l.shapes, 8.75, y + 0.2, 2.3, 0.25, quien, 12.5, BLANCO, True)
    texto(l.shapes, 10.95, y + 0.23, 1.75, 0.2, idea, 10, GRIS, alinear="r")

# =====================================================================================
# 3 · Vistazo al mundo laboral: GitHub
l = m.lamina("Vistazo al mundo laboral", "Para una vacante junior, tu GitHub es tu currículum técnico: demuestra lo "
             "que sabes hacer, no sólo lo que dices que sabes.", notas=(
    "git es un programa que guarda cada versión de tu código (lo creó Linus Torvalds, ingeniero finlandés, el "
    "creador de Linux, en 2005). GitHub es un sitio donde se suben esos proyectos para compartirlos; Microsoft lo "
    "compró en 2018. En una vacante junior casi nadie tiene experiencia laboral, así que el reclutador abre tu "
    "perfil para ver qué has construido. Insistir en dos cosas: no subir respuestas de exámenes ni tareas "
    "copiadas, y poder explicar cada línea de lo que suben: en la entrevista les van a pedir justo eso. "
    "GitHub Education da beneficios gratis a estudiantes con su correo de la universidad."))
cards = [("¿Qué es GitHub?", "Un sitio para guardar y compartir proyectos de código. Usa **git**, un programa que "
          "guarda cada versión de tu código (como el historial de un documento)."),
         ("¿Qué revisa un reclutador?", "Un **README** claro (qué hace, cómo correrlo, una captura), buenos nombres "
          "de variables y **constancia**: cambios a lo largo de meses, no todo en un día."),
         ("¿Qué subir desde ya?", "Todo lo que vas aprendiendo, en esta y en otras materias: desde un **for dentro de "
          "otro for** hasta el **algoritmo de la burbuja**, o lo que te parezca interesante. Nunca respuestas de "
          "exámenes."),
         ("Con IA, todavía más", "Hoy cualquiera genera código. Lo que te distingue: **explicar tu proyecto línea por "
          "línea**. Haz la prueba de escritorio de tu propio código.")]
for i, (t, c) in enumerate(cards):
    tarjeta(l.shapes, 0.55 + i * 3.08, 1.6, 2.9, 2.4, t, c, tam=11.5)
caja(l.shapes, 0.55, 4.25, 12.2, 1.5, PIZARRA, None, 0.08)
texto(l.shapes, 0.8, 4.38, 11.7, 0.25, "Tu plan en tres pasos", 12, GRIS, True)
pasos_gh = [("1", "Crea tu cuenta", "con tu correo personal: te acompaña al graduarte"),
            ("2", "Escribe tu README de perfil", "quién eres, qué estudias, qué te interesa"),
            ("3", "Fija 3 proyectos", "cada uno con su README y su código ordenado")]
for i, (n, t, c) in enumerate(pasos_gh):
    x = 0.8 + i * 3.95
    texto(l.shapes, x, 4.72, 0.5, 0.5, n, 26, ACENTOS[i], True)
    texto(l.shapes, x + 0.5, 4.76, 3.3, 0.3, t, 13, BLANCO, True)
    texto(l.shapes, x + 0.5, 5.08, 3.3, 0.5, c, 11, "CBD5E1")
caja(l.shapes, 0.55, 5.95, 12.2, 0.75, AZUL_CL, None)
texto(l.shapes, 0.8, 6.07, 11.7, 0.55, "En entrevistas: **«Muéstrame un proyecto tuyo y explícame cómo funciona»**. "
      "Con GitHub Education (gratis con tu correo de la UNAM) tienes herramientas para estudiantes.", 12.5, AZUL_OSC)

# =====================================================================================
# 4 · Objetivo
l = m.lamina("Objetivo de la sesión", 'Practicar el recorrido de una lista con dos índices.')
obj = [('1', 'Tu portafolio', 'Qué subir a GitHub y qué revisa un reclutador.'), ('2', 'Dos índices', 'Dos for sobre la misma lista: comparar cada elemento con todos los demás (i y j).'), ('3', 'Prueba de escritorio', 'Seguir i y j paso a paso para saber qué regresa la función.'), ('4', 'Listas de listas', 'Una sala de cine y un hotel: primero la fila (o el piso), después el asiento (o la habitación).')]
for i, (n, t, c) in enumerate(obj):
    x = 0.55 + i * 3.08
    caja(l.shapes, x, 1.6, 2.9, 3.4, FONDO, BORDE)
    caja(l.shapes, x, 1.6, 2.9, 0.09, ACENTOS[i], None, 0)
    texto(l.shapes, x + 0.2, 1.85, 2.5, 0.6, n, 34, ACENTOS[i], True)
    texto(l.shapes, x + 0.2, 2.6, 2.5, 0.6, t, 15, MARINO, True)
    texto(l.shapes, x + 0.2, 3.3, 2.5, 1.6, c, 12, TEXTO)
caja(l.shapes, 0.55, 5.3, 12.2, 1.2, MARINO, None)
texto(l.shapes, 0.8, 5.47, 11.7, 0.9, 'Lo que ya sabes y hoy usamos: recorrer una lista con un for y su índice, y la prueba de escritorio (Clase 17).', 14, BLANCO)

# =====================================================================================
# 19 · Repaso: un índice
l = m.lamina("Repaso: un índice", "Cada elemento de una lista tiene una posición, su índice, que empieza en 0.", notas=(
    "lista_precios[1] es 30 porque el índice empieza en 0. El for con range recorre los índices 0, 1, 2: con "
    "un índice podemos mirar UN elemento a la vez. Pregunta para abrir el tema: ¿cómo comparamos cada precio con "
    "todos los demás? Necesitamos mirar dos posiciones a la vez: dos índices."))
texto(l.shapes, 0.55, 1.6, 6.0, 0.3, "lista_precios = [50, 30, 20]", 15, AZUL_OSC, fuente=MONO)
cajitas(l.shapes, 0.75, 2.4, [50, 30, 20], 0.9, 18, resaltar=(1,))
texto(l.shapes, 0.55, 3.55, 6.0, 0.9, "`lista_precios[1]` es `30`\n`len(lista_precios)` es `3`: los índices van de "
      "`0` a `2`", 14, TEXTO)
codigo(l.shapes, 6.8, 1.55, 5.95, 1.55, '''for i in range(0, len(lista_precios), 1):
    print(i, lista_precios[i])''', 12.5, "Un for: un índice")
texto(l.shapes, 6.8, 3.25, 5.95, 0.9, "Imprime:\n`0 50`\n`1 30`\n`2 20`", 12.5, TEXTO)
g = m.grupo(l)
caja(g.shapes, 0.55, 4.45, 12.2, 2.15, MARINO, None)
texto(g.shapes, 0.85, 4.55, 11.6, 0.35, "¿Y si necesito mirar dos posiciones a la vez?", 16, BLANCO, True)
texto(g.shapes, 0.85, 4.98, 5.6, 0.3, "**Dos índices en la misma lista**: ¿qué dos productos suman 50?", 12.5,
      "CBD5E1")
caja(g.shapes, 0.85, 5.35, 5.6, 0.4, PIZARRA, None, 0.05)
texto(g.shapes, 0.95, 5.39, 5.4, 0.3, "if lista_precios[i] + lista_precios[j] == 50:", 12, "93C5FD", fuente=MONO)
texto(g.shapes, 0.85, 5.85, 5.6, 0.7, "Con `lista_precios = [50, 30, 20]`, `i = 1` y `j = 2`: 30 + 20 = 50 ✓", 11.5,
      "CBD5E1", color_codigo="93C5FD")
texto(g.shapes, 6.75, 4.98, 5.8, 0.3, "**Una lista de listas**: ¿qué asiento de la sala está libre?", 12.5, "CBD5E1")
caja(g.shapes, 6.75, 5.35, 5.8, 0.4, PIZARRA, None, 0.05)
texto(g.shapes, 6.85, 5.39, 5.6, 0.3, "if lista_sala[fila][asiento] == 0:", 12, "93C5FD", fuente=MONO)
texto(g.shapes, 6.75, 5.85, 5.8, 0.7, "Con `lista_sala = [[1, 0, 1], [0, 0, 1]]`, `fila = 1` y `asiento = 0`: libre ✓",
      11.5, "CBD5E1", color_codigo="93C5FD")
m.clic(l, g)

# =====================================================================================
# 20 · Dos for: una cuadrícula
l = m.lamina("Dos for anidados = recorrer una cuadrícula", "El for de adentro da **todas** sus vueltas por cada "
             "vuelta del de afuera. Como un reloj: el minutero da 60 vueltas por cada hora.", notas=(
    "Mostrar fila por fila. En la primera vuelta del for de afuera, i vale 0 y j toma 0, 1 y 2. Luego i vale 1 "
    "y j vuelve a empezar en 0. El número dentro de cada casilla es el orden en que se visita. Total: 3 × 3 = 9 "
    "visitas. Con n productos: n × n = n² (Big O, Clase 8). La diagonal (i == j) es comparar un producto "
    "consigo mismo: por eso en buscar_pareja_tarjeta se pide i != j."))
codigo(l.shapes, 0.55, 1.55, 5.6, 1.6, '''for i in range(0, 3, 1):
    for j in range(0, 3, 1):
        print(i, j)''', 13, "Python")
texto(l.shapes, 0.55, 3.35, 5.6, 2.0, "- `i` es la **fila**: cambia lento.\n- `j` es la **columna**: cambia rápido y "
      "vuelve a 0 en cada fila.\n- Total: 3 × 3 = **9** vueltas. Con n elementos: **n²**.", 13.5, TEXTO)
X0, Y0, L = 7.6, 2.0, 1.15
texto(l.shapes, X0, Y0 - 0.55, 3 * L, 0.3, "j (columna) →", 13, AZUL, True, "c")
texto(l.shapes, X0 - 0.85, Y0 + 3 * L + 0.05, 0.8, 0.3, "i (fila) ↓", 12, ROJO, True, "c")
for k in range(3):
    texto(l.shapes, X0 + k * L, Y0 - 0.22, L, 0.2, f"j = {k}", 11, AZUL, True, "c", fuente=MONO)
    texto(l.shapes, X0 - 0.75, Y0 + k * L + L / 2 - 0.1, 0.7, 0.2, f"i = {k}", 11, ROJO, True, "c", fuente=MONO)
    for j in range(3):
        caja(l.shapes, X0 + j * L, Y0 + k * L, L, L, BLANCO, "CBD5E1", 0)
for i in range(3):
    g = m.grupo(l)
    for j in range(3):
        diag = i == j
        caja_texto(g.shapes, X0 + j * L + 0.06, Y0 + i * L + 0.06, L - 0.12, L - 0.12,
                   f"{i * 3 + j + 1}\n({i}, {j})", 12, GRIS if diag else AZUL_OSC, FONDO if diag else AZUL_CL, None,
                   True, fuente=MONO)
    m.clic(l, g)
g = m.grupo(l)
texto(g.shapes, 7.0, 5.85, 5.8, 0.7, "Las casillas grises son `i == j`: un elemento comparado **consigo mismo**. "
      "Por eso en `buscar_pareja_tarjeta` (la tarjeta de regalo de la simulación 3) se pide `i != j`.", 12.5, TEXTO)
m.clic(l, g)

# =====================================================================================
# 21–22 · Prueba de escritorio: buscar_pareja_tarjeta
CODIGO_PAREJA = '''def buscar_pareja_tarjeta(lista_precios, saldo):
    for i in range(0, len(lista_precios), 1):
        for j in range(0, len(lista_precios), 1):
            if i != j and lista_precios[i] + lista_precios[j] == saldo:
                lista_pareja = [i, j]
                return lista_pareja
    return None'''
LINEAS_PAREJA = CODIGO_PAREJA.split("\n")
PRECIOS = [50, 30, 20]
pasos = []  # (línea, i, j, lista_pareja, cambió, regresa, casilla)
i_v = j_v = par = None
for i_ in range(3):
    i_v = i_
    pasos.append((2, i_v, j_v, par, {"i"}, None, None))
    for j_ in range(3):
        j_v = j_
        pasos.append((3, i_v, j_v, par, {"j"}, None, None))
        pasos.append((4, i_v, j_v, par, set(), None, (i_, j_)))
        if i_ != j_ and PRECIOS[i_] + PRECIOS[j_] == 50:
            par = [i_, j_]
            pasos.append((5, i_v, j_v, par, {"lista_pareja"}, None, None))
            pasos.append((6, i_v, j_v, par, set(), repr(par), None))
            break
    else:
        pasos.append((3, i_v, j_v, par, set(), None, None))
        continue
    break
assert len(pasos) == 17
mitad = (len(pasos) + 1) // 2
COLS = [("Paso", 0.6), ("Línea", 0.65), ("Se ejecuta", 6.05), ("lista_precios", 1.55), ("saldo", 0.75),
        ("i", 0.55), ("j", 0.55), ("lista_pareja", 1.25)]


def lamina_pareja(parte, desde, hasta):
    l = m.lamina(f"Prueba de escritorio con dos índices · {parte} de 2",
                 "buscar_pareja_tarjeta([50, 30, 20], 50): ¿qué dos productos suman exactamente 50? Un renglón por "
                 "paso, como en el laboratorio.", notas=(
        "Columnas iguales a las del laboratorio. En cada clic se resalta la línea que se ejecuta y en la cuadrícula "
        "se marca la pareja (i, j) que revisa el if: gris si i == j (se salta), rojo si la suma no es 50, verde si "
        "sí. Hacer notar que al terminar el for de j (paso 8) se regresa al for de i, y que j vuelve a empezar en 0. "
        "La primera pareja que encuentra es [1, 2]: 30 + 20 = 50."
        if parte == 1 else
        "Segunda parte. En el paso 15 la condición por fin es verdadera: i = 1, j = 2, 30 + 20 = 50. Se guarda "
        "[1, 2] en lista_pareja y el return termina la función: ya no se revisan las demás parejas. Si ninguna "
        "pareja sumara 50, los dos for terminarían y se ejecutaría la línea 7: return None."))
    _, y0 = codigo(l.shapes, 0.55, 1.45, 8.3, 1.95, CODIGO_PAREJA, 11.5, "Python")
    alto = 11.5 * 1.13 / 72  # alto real del renglón de Menlo en Keynote (medido en el PDF)
    # cuadrícula de parejas (i, j)
    gx, gy, gl = 9.85, 1.78, 0.5
    texto(l.shapes, 9.15, 1.45, 3.6, 0.22, "Parejas que revisa el if", 10.5, TENUE, True, "c")
    for k in range(3):
        texto(l.shapes, gx + k * gl, gy - 0.02, gl, 0.2, f"j={k}", 9, AZUL, True, "c", fuente=MONO)
        texto(l.shapes, gx - 0.55, gy + 0.2 + k * gl + 0.15, 0.5, 0.2, f"i={k}", 9, ROJO, True, "c", fuente=MONO)
        for jj in range(3):
            caja(l.shapes, gx + jj * gl, gy + 0.2 + k * gl, gl, gl, BLANCO, "CBD5E1", 0)

    def marca(formas, casilla):
        ii, jj = casilla
        if ii == jj:
            t, f, c = "=", FONDO, GRIS
        elif PRECIOS[ii] + PRECIOS[jj] == 50:
            t, f, c = "50", VERDE_CL, VERDE
        else:
            t, f, c = str(PRECIOS[ii] + PRECIOS[jj]), ROJO_CL, ROJO
        caja_texto(formas, gx + jj * gl + 0.04, gy + 0.2 + ii * gl + 0.04, gl - 0.08, gl - 0.08, t, 10.5, c, f, None,
                   True, fuente=MONO)
    for p in pasos[:desde]:
        if p[6]:
            marca(l.shapes, p[6])
    encabezados(l.shapes, 0.55, 3.6, COLS, 0.32, tam=10.5)
    barra_previa = None
    for n in range(desde, hasta):
        linea, iv, jv, lp, cambio, regresa, casilla = pasos[n]
        g = m.grupo(l)
        se_ejecuta = LINEAS_PAREJA[linea - 1].strip() + (f"   ↩ {regresa}" if regresa else "")
        valores = {"lista_precios": "[50, 30, 20]", "saldo": "50", "i": "" if iv is None else str(iv),
                   "j": "" if jv is None else str(jv), "lista_pareja": "" if lp is None else repr(lp)}
        celdas = [(str(n + 1), 0.6), (str(linea), 0.65), (se_ejecuta, 6.05)] + \
                 [(valores[c], w) for c, w in COLS[3:]]
        cambiadas = {k for k, (c, _) in enumerate(COLS) if c in cambio}
        renglon(g.shapes, 0.55, 3.92 + (n - desde) * 0.32, celdas, 0.32, tam=10,
                colores={**{k: AZUL for k in cambiadas}, 2: VERDE if regresa else TEXTO},
                negritas={**{k: True for k in cambiadas}, 2: bool(regresa)}, alinear={2: "l"},
                mono=(2, 3, 4, 5, 6, 7))
        if casilla:
            marca(g.shapes, casilla)
        barra = caja(l.shapes, 0.62, y0 + (linea - 1) * alto - 0.02, 8.15, alto + 0.02, None, AMBAR, 0.02, grosor=2)
        m.clic(l, g, barra, salen=(barra_previa,) if barra_previa is not None else ())
        barra_previa = barra
    return l


lamina_pareja(1, 0, mitad)
l2 = lamina_pareja(2, mitad, len(pasos))
g = m.grupo(l2)
caja(g.shapes, 0.55, 6.5, 11.95, 0.45, VERDE_CL, None)
texto(g.shapes, 0.75, 6.58, 11.6, 0.3, "Regresa **[1, 2]**: el producto 1 (30) más el producto 2 (20) = 50. El return "
      "termina la función: las parejas que faltaban ya no se revisan.", 12.5, "14532D")
m.clic(l2, g)

# =====================================================================================
# 23 · Listas de listas
l = m.lamina("Listas de listas: la sala de cine", "Cada elemento de `lista_sala` es una fila, y cada fila es una "
             "lista de asientos: `1` = ocupado, `0` = libre.", notas=(
    "lista_sala[1] es la fila 1 completa: [0, 0, 1]. lista_sala[1][2] es el asiento 2 de esa fila: 1. Primero el "
    "índice de afuera (fila) y luego el de adentro (asiento). len(lista_sala) cuenta filas; len(lista_sala[fila]) "
    "cuenta los asientos de esa fila. En una sala las filas pueden tener distinto número de asientos: por eso el "
    "for de asiento usa len(lista_sala[fila]) y no len(lista_sala). Señalar los colores: cada lista interna del código "
    "(azul, morada) es una fila de la sala del mismo color."))
COLORES_FILA = [(AZUL_CL, AZUL), (MORADO_CL, MORADO), (AMBAR_CL, AMBAR)]


def linea_lista_de_listas(formas, x, y, nombre, lista, tam=15):
    """Escribe «nombre = [[…], […]]» con cada lista interna en un recuadro de su color."""
    ancho_letra = tam * 0.62 / 72

    def pieza(t, xx, relleno=None, borde=None, color=AZUL_OSC):
        w = len(t) * ancho_letra + 0.22
        forma = caja_texto(formas, xx, y, w, 0.42, t, tam, color, relleno, borde, False, fuente=MONO,
                           redondeo=0.08 if relleno else 0, grosor=1.5)
        forma.text_frame.word_wrap = False
        return xx + w

    xx = pieza(nombre + " = [", x)
    for k, fila in enumerate(lista):
        f, c = COLORES_FILA[k]
        xx = pieza("[" + ", ".join(str(v) for v in fila) + "]", xx, f, c, c)
        if k < len(lista) - 1:
            xx = pieza(",", xx - 0.05) - 0.05
    pieza("]", xx)


linea_lista_de_listas(l.shapes, 0.55, 1.5, "lista_sala", [[1, 0, 1], [0, 0, 1]])
SALA = [[1, 0, 1], [0, 0, 1]]
SX, SY, SL, RP = 1.75, 2.75, 0.85, 1.05
texto(l.shapes, SX, 2.05, 3 * SL, 0.25, "asiento →", 12, TENUE, True, "c")
for jj in range(3):
    texto(l.shapes, SX + jj * SL, 2.35, SL, 0.22, str(jj), 12, TENUE, True, "c", fuente=MONO)
for ii, fila in enumerate(SALA):
    f, c = COLORES_FILA[ii]
    y = SY + ii * RP
    caja(l.shapes, SX - 0.08, y - 0.08, 3 * SL + 0.16, SL + 0.16, f, c, 0.06, grosor=3)
    texto(l.shapes, 0.3, y + 0.15, 1.35, 0.25, f"fila {ii}", 13, c, True, "r")
    texto(l.shapes, 0.3, y + 0.45, 1.35, 0.22, f"lista_sala[{ii}]", 9, c, alinear="r", fuente=MONO)
    for jj, v in enumerate(fila):
        caja_texto(l.shapes, SX + jj * SL, y, SL, SL, str(v), 20, ROJO if v else VERDE,
                   ROJO_CL if v else VERDE_CL, "CBD5E1", True, fuente=MONO, redondeo=0)
texto(l.shapes, 0.3, SY + 2 * RP - 0.05, 1.35, 0.25, "fila ↓", 12, TENUE, True, "r")
lectura = [("`lista_sala[1]`", "`[0, 0, 1]` · la fila 1 completa (la morada)", [(1, 0), (1, 1), (1, 2)]),
           ("`lista_sala[1][2]`", "`1` · fila 1, asiento 2: ocupado", [(1, 2)]),
           ("`len(lista_sala)`", "`2` · cuántas filas hay (cuántas listas internas)", []),
           ("`len(lista_sala[0])`", "`3` · cuántos asientos tiene la fila 0 (la azul)", [])]
previo = None
for k, (expr, valor, celdas) in enumerate(lectura):
    g = m.grupo(l)
    caja(g.shapes, 6.25, 1.6 + k * 0.95, 6.5, 0.8, FONDO, BORDE)
    texto(g.shapes, 6.45, 1.68 + k * 0.95, 6.15, 0.3, expr, 15, AZUL_OSC)
    texto(g.shapes, 6.45, 2.03 + k * 0.95, 6.15, 0.3, valor, 12.5, TEXTO)
    marco = None
    if celdas:
        marco = m.grupo(l)
        for ii, jj in celdas:
            caja(marco.shapes, SX + jj * SL + 0.03, SY + ii * RP + 0.03, SL - 0.06, SL - 0.06, None, AMBAR, 0, grosor=3)
    formas = [g] + ([marco] if marco else [])
    m.clic(l, *formas, salen=(previo,) if previo else ())
    previo = marco
g = m.grupo(l)
caja(g.shapes, 0.55, 5.75, 12.2, 0.8, MARINO, None)
texto(g.shapes, 0.8, 5.85, 11.7, 0.65, "Se lee de afuera hacia adentro: `lista_sala[fila][asiento]`. Primero `[fila]` elige "
      "la **fila** y después `[asiento]` elige el **asiento** dentro de esa fila.", 14, BLANCO, color_codigo="93C5FD")
m.clic(l, g, salen=(previo,) if previo else ())

# =====================================================================================
# 24 · Contar asientos ocupados: diagrama de flujo + código
l = m.lamina("Contar los asientos ocupados: diagrama y código", "El for de `fila` recorre las filas; el de `asiento`, "
             "los asientos de esa fila.", notas=(
    "Mismo estilo de la Clase 15 y de la plataforma: el hexágono es el ciclo, «siguiente» entra al cuerpo y "
    "«terminó» sale. Seguir las flechas: cuando el for de asiento termina, regresa al for de fila (siguiente "
    "fila). Cuando el for de fila termina, se regresa ocupados. El contador empieza en 0 una sola vez, antes de los dos "
    "for, y el return va después de los dos: justo las dos trampas de la pregunta de diagramas de la simulación 3."))
caja(l.shapes, 0.4, 1.45, 6.45, 5.15, FONDO, BORDE)
cx = 3.4
fl_figura(l.shapes, "terminal", cx, 1.6, 3.6, 0.34, "contar_asientos_ocupados(lista_sala)", 9.5)
fl_figura(l.shapes, "proceso", cx, 2.1, 2.2, 0.32, "ocupados = 0", 10)
_, _, ci_izq, ci_der = fl_figura(l.shapes, "ciclo", cx, 2.6, 4.4, 0.42, "for fila in range(0, len(lista_sala), 1)", 8.5)
_, _, cj_izq, cj_der = fl_figura(l.shapes, "ciclo", cx, 3.2, 4.4, 0.42, "for asiento in range(0, len(lista_sala[fila]), 1)", 8.5)
_, _, d_izq, d_der = fl_figura(l.shapes, "decision", cx, 3.8, 4.3, 0.65, "lista_sala[fila][asiento] == 1", 9)
fl_figura(l.shapes, "proceso", cx, 4.6, 3.0, 0.32, "ocupados = ocupados + 1", 10)
fl_figura(l.shapes, "salida", cx, 5.55, 2.3, 0.32, "return ocupados", 10)
fl_figura(l.shapes, "terminal", cx, 6.05, 1.0, 0.28, "Fin", 10)
for y1, y2 in ((1.94, 2.1), (2.42, 2.6), (3.02, 3.2), (3.62, 3.8), (4.45, 4.6), (5.87, 6.05)):
    fl_linea(l.shapes, [(cx, y1), (cx, y2)])
fl_etiqueta(l.shapes, cx + 0.08, 3.03, "siguiente")
fl_etiqueta(l.shapes, cx + 0.08, 3.62, "siguiente")
fl_etiqueta(l.shapes, cx + 0.08, 4.44, "Sí")
# No: rodea por la derecha y se une debajo del proceso
fl_etiqueta(l.shapes, d_der[0] + 0.03, d_der[1] - 0.24, "No")
fl_linea(l.shapes, [d_der, (5.75, d_der[1]), (5.75, 5.05), (cx, 5.05)])
fl_linea(l.shapes, [(cx, 4.92), (cx, 5.05)], punta=False)
# regreso al for de j (siguiente asiento)
fl_linea(l.shapes, [(cx, 5.05), (0.95, 5.05), (0.95, cj_izq[1]), cj_izq])
# el for de j terminó: regresa al for de i (siguiente fila)
fl_etiqueta(l.shapes, cj_der[0] + 0.03, cj_der[1] - 0.24, "terminó")
fl_linea(l.shapes, [cj_der, (6.0, cj_der[1]), (6.0, 5.25), (0.65, 5.25), (0.65, ci_izq[1]), ci_izq])
# el for de i terminó: return
fl_etiqueta(l.shapes, ci_der[0] + 0.03, ci_der[1] - 0.24, "terminó")
fl_linea(l.shapes, [ci_der, (6.45, ci_der[1]), (6.45, 5.42), (cx, 5.42), (cx, 5.55)])
codigo(l.shapes, 7.05, 1.45, 5.7, 2.5, '''def contar_asientos_ocupados(lista_sala):
    ocupados = 0
    for fila in range(0, len(lista_sala), 1):
        for asiento in range(0, len(lista_sala[fila]), 1):
            if lista_sala[fila][asiento] == 1:
                ocupados = ocupados + 1
    return ocupados''', 10, "Python")
texto(l.shapes, 7.05, 4.1, 5.7, 0.3, "contar_asientos_ocupados([[1, 0, 1], [0, 0, 1]])  →  3", 11, AZUL_OSC,
      fuente=MONO)
g = m.grupo(l)
tarjeta(g.shapes, 7.05, 4.55, 5.7, 2.05, "Dónde va cada cosa", "- `ocupados = 0` **antes** de los dos for: si va "
        "dentro del for de `fila`, se reinicia en cada fila.\n- `return` **después** de los dos for: si va dentro, sólo "
        "revisa la primera fila.", tam=11.5)
m.clic(l, g)

# =====================================================================================
# 24a · Primero un motel: un solo piso, un solo índice
MOTEL = [2, 0, 1]
CODIGO_MOTEL = '''def contar_huespedes_motel(lista_motel):
    total = 0
    for habitacion in range(0, len(lista_motel), 1):
        total = total + lista_motel[habitacion]
    return total'''
CODIGO_HOTEL = '''def contar_huespedes(lista_hotel):
    total = 0
    for piso in range(0, len(lista_hotel), 1):
        for habitacion in range(0, len(lista_hotel[piso]), 1):
            total = total + lista_hotel[piso][habitacion]
    return total'''


def dibujar_habitacion(formas, x, y, indice, huespedes, relleno, borde, ancho=0.95, alto=0.72):
    caja(formas, x + 0.04, y, ancho - 0.08, alto, relleno, borde, 0.05, grosor=2)
    texto(formas, x + 0.06, y + 0.02, 0.3, 0.2, str(indice), 8, borde, True, fuente=MONO)
    texto(formas, x, y + 0.08, ancho, 0.35, str(huespedes), 17, MARINO, True, "c")
    texto(formas, x, y + 0.42, ancho, 0.25, "🧍" * huespedes if huespedes else "vacía", 9, TENUE, alinear="c")


l = m.lamina("Primero un motel: sólo planta baja", "Un solo piso → una lista de habitaciones → **un** índice.",
             notas=(
    "Empezamos con lo que ya saben: una lista y un for. Cada número es cuántos huéspedes hay en esa habitación. "
    "El índice se llama habitacion porque eso es lo que recorre. Hacer la prueba rápida: 2 + 0 + 1 = 3. "
    "Pregunta para la siguiente lámina: ¿y si el dueño construye más pisos? ¿Tiramos este código o lo "
    "expandimos?"))
texto(l.shapes, 0.55, 1.55, 6.0, 0.35, "lista_motel = [2, 0, 1]", 16, AZUL_OSC, fuente=MONO)
MX, MY = 1.1, 2.75
caja(l.shapes, MX - 0.35, MY - 0.75, 3 * 0.95 + 0.7, 0.55, "CBD5E1", GRIS, forma=MSO_SHAPE.ISOSCELES_TRIANGLE)
caja(l.shapes, MX - 0.15, MY - 0.15, 3 * 0.95 + 0.3, 1.0, "F1F5F9", GRIS, 0)
flecha(l.shapes, MX - 0.5, MY + 0.85, MX + 3 * 0.95 + 0.5, MY + 0.85, GRIS, 3, False)
f0, c0 = COLORES_FILA[0]
for jj, huespedes in enumerate(MOTEL):
    dibujar_habitacion(l.shapes, MX + jj * 0.95, MY, jj, huespedes, f0, c0)
texto(l.shapes, MX, MY + 0.95, 3 * 0.95, 0.25, "habitacion →", 12, TENUE, True, "c")
texto(l.shapes, 0.55, 4.25, 5.6, 0.9, "`lista_motel[2]` es `1`: la habitación 2 tiene 1 huésped.\n"
      "`len(lista_motel)` es `3`: hay 3 habitaciones.", 13, TEXTO)
g = m.grupo(l)
codigo(g.shapes, 6.3, 1.55, 6.45, 1.85, CODIGO_MOTEL, 11.5, "Python · un índice")
texto(g.shapes, 6.3, 3.55, 6.45, 0.3, "contar_huespedes_motel([2, 0, 1])  →  3", 11.5, AZUL_OSC, fuente=MONO)
m.clic(l, g)
g = m.grupo(l)
caja(g.shapes, 0.55, 5.45, 12.2, 1.0, MARINO, None)
texto(g.shapes, 0.8, 5.55, 11.7, 0.85, "Un piso = una lista = **un** índice (`habitacion`). Pero el dueño quiere construir "
      "más pisos… ¿tiramos este código o lo **expandimos**?", 14, BLANCO, color_codigo="93C5FD")
m.clic(l, g)

# =====================================================================================
# 24b · Otro ejemplo: el hotel
HOTEL = [[2, 0, 1], [3, 1], [0, 2, 2, 1]]
HX, HY, RW, RH, PP = 2.0, 2.55, 0.95, 0.72, 0.85


def pos_habitacion(i, j):
    return HX + j * RW, HY + (2 - i) * PP


l = m.lamina("El motel crece: ahora es un hotel de varios pisos", "Cada elemento de `lista_hotel` es un piso, y "
             "cada piso es una lista de habitaciones. La planta baja es el motel de antes.", notas=(
    "Hacer notar que lista_hotel[0] es [2, 0, 1]: exactamente la lista del motel. Ahora hay una lista por piso. "
    "Mismo esquema que el cine, pero en un edificio: el piso 0 es la planta baja (abajo en el dibujo), aunque en "
    "el código sea la primera lista. Lo que manda es el índice y el color: la lista azul es el piso 0, la morada "
    "el piso 1 y la amarilla el piso 2. Cada piso tiene distinto número de habitaciones: 3, 2 y 4. Por eso "
    "len(lista_hotel[piso]) cambia de piso a piso. lista_hotel[2][1] es el piso 2, habitación 1: 2 huéspedes."))
linea_lista_de_listas(l.shapes, 0.55, 1.5, "lista_hotel", HOTEL)
caja(l.shapes, HX - 0.35, HY - 0.75, 4 * RW + 0.7, 0.55, "CBD5E1", GRIS, forma=MSO_SHAPE.ISOSCELES_TRIANGLE)
caja(l.shapes, HX - 0.15, HY - 0.15, 4 * RW + 0.3, 3 * PP + 0.15, "F1F5F9", GRIS, 0)
flecha(l.shapes, HX - 0.5, HY + 3 * PP, HX + 4 * RW + 0.5, HY + 3 * PP, GRIS, 3, False)
for ii, piso in enumerate(HOTEL):
    f, c = COLORES_FILA[ii]
    _, y = pos_habitacion(ii, 0)
    texto(l.shapes, 0.2, y + 0.12, 1.55, 0.25, f"piso {ii}", 13, c, True, "r")
    texto(l.shapes, 0.2, y + 0.42, 1.55, 0.22, f"lista_hotel[{ii}]", 9, c, alinear="r", fuente=MONO)
    for jj, huespedes in enumerate(piso):
        x, y = pos_habitacion(ii, jj)
        caja(l.shapes, x + 0.04, y, RW - 0.08, RH, f, c, 0.05, grosor=2)
        texto(l.shapes, x + 0.06, y + 0.02, 0.3, 0.2, str(jj), 8, c, True, fuente=MONO)
        texto(l.shapes, x, y + 0.08, RW, 0.35, str(huespedes), 17, MARINO, True, "c")
        texto(l.shapes, x, y + 0.42, RW, 0.25, "🧍" * huespedes if huespedes else "vacía", 9, TENUE, alinear="c")
lectura_h = [("`lista_hotel[2]`", "`[0, 2, 2, 1]` · el piso 2 completo (el amarillo)", [(2, 0), (2, 1), (2, 2), (2, 3)]),
             ("`lista_hotel[2][1]`", "`2` · piso 2, habitación 1: 2 huéspedes", [(2, 1)]),
             ("`len(lista_hotel)`", "`3` · cuántos pisos hay", []),
             ("`len(lista_hotel[1])`", "`2` · el piso 1 sólo tiene 2 habitaciones", [])]
previo = None
for k, (expr, valor, celdas) in enumerate(lectura_h):
    g = m.grupo(l)
    caja(g.shapes, 6.75, 2.15 + k * 0.85, 6.0, 0.72, FONDO, BORDE)
    texto(g.shapes, 6.95, 2.2 + k * 0.85, 5.7, 0.3, expr, 14, AZUL_OSC)
    texto(g.shapes, 6.95, 2.52 + k * 0.85, 5.7, 0.3, valor, 12, TEXTO)
    marco = None
    if celdas:
        marco = m.grupo(l)
        for ii, jj in celdas:
            x, y = pos_habitacion(ii, jj)
            caja(marco.shapes, x + 0.02, y - 0.02, RW - 0.04, RH + 0.04, None, ROJO, 0.05, grosor=3)
    m.clic(l, *([g] + ([marco] if marco else [])), salen=(previo,) if previo else ())
    previo = marco
g = m.grupo(l)
caja(g.shapes, 0.55, 5.75, 12.2, 0.8, MARINO, None)
texto(g.shapes, 0.8, 5.85, 11.7, 0.65, "Igual que en el cine: `lista_hotel[piso][habitacion]`. Cada piso tiene distinto "
      "número de habitaciones: por eso el largo es `len(lista_hotel[piso])`.", 13.5, BLANCO,
      color_codigo="93C5FD")
m.clic(l, g, salen=(previo,) if previo else ())

# =====================================================================================
# 24b2 · Expandir el código: del motel al hotel
l = m.lamina("Expandir el código: de un índice a dos", "No empezamos de cero: tomamos la función del motel y le hacemos "
             "cuatro cambios.", notas=(
    "Ir cambio por cambio, señalando la línea marcada. 1: el parámetro ahora es una lista de pisos. 2: se agrega un "
    "for por FUERA que recorre los pisos. 3: el for de habitacion queda dentro (un nivel más de sangría) y su "
    "largo ya no es len(lista_motel) sino len(lista_hotel[piso]): las habitaciones de ese piso. 4: el acceso "
    "agrega el índice del piso. Lo que NO cambia: total = 0 antes de todo y return al final. Esta es la receta "
    "para expandir cualquier código de un índice a dos: un for nuevo por fuera, el de adentro se mete, y cada "
    "acceso gana un índice."))
codigo(l.shapes, 0.55, 1.5, 5.7, 1.75, CODIGO_MOTEL, 10.5, "Antes · motel (un índice)")
texto(l.shapes, 6.3, 2.15, 0.4, 0.4, "→", 24, MARINO, True, "c")
_, y_hotel = codigo(l.shapes, 6.75, 1.5, 6.0, 1.95, CODIGO_HOTEL, 10.5, "Después · hotel (dos índices)")
ALTO_H = 10.5 * 1.05 / 72  # renglón real de Menlo 10.5 en Keynote (medido en el PDF)
cambios = [([1], "1", "El parámetro ahora es una **lista de pisos**: `lista_hotel = [[2, 0, 1], [3, 1], [0, 2, 2, 1]]`."),
           ([3], "2", "**Nuevo** for por fuera: recorre los pisos con el índice `piso`."),
           ([4], "3", "El for de `habitacion` se mete un nivel y su largo es `len(lista_hotel[piso])`: las "
                      "habitaciones de **ese** piso."),
           ([5], "4", "Cada acceso gana un índice: `lista_motel[habitacion]` → `lista_hotel[piso][habitacion]`."),
           ([2, 6], "✓", "**No se mueven**: `total = 0` antes de todo y `return total` al final.")]
previas = []
for k, (lineas, n_, t_) in enumerate(cambios):
    g = m.grupo(l)
    y = 3.7 + k * 0.56
    ok = n_ == "✓"
    caja_texto(g.shapes, 0.55, y, 0.42, 0.42, n_, 14, BLANCO, VERDE if ok else AMBAR, None, True, redondeo=0.21)
    texto(g.shapes, 1.1, y + 0.05, 11.6, 0.4, t_, 12.5, TEXTO, color_codigo=AZUL_OSC)
    barras = [caja(l.shapes, 6.85, y_hotel + (ln - 1) * ALTO_H - 0.03, 5.8, ALTO_H + 0.03, None,
                   VERDE if ok else AMBAR, 0.02, grosor=2) for ln in lineas]
    m.clic(l, g, *barras, salen=tuple(previas))
    previas = barras

# =====================================================================================
# 24c · Contar los huéspedes
l = m.lamina("Probamos el código expandido", "Contamos los huéspedes del hotel piso por piso: los mismos dos for "
             "que en el cine.", notas=(
    "Recorrer la tabla piso por piso: el for de habitacion suma las habitaciones de ese piso y el total sigue "
    "creciendo. "
    "total = 0 va antes de los dos for (si se reinicia en cada piso, regresaría 5, sólo el último). El return va "
    "después de los dos for. Diferencia con el cine: allá cada asiento era 1 o 0 y contábamos con un if; aquí "
    "cada habitación ya trae cuántos huéspedes hay, así que se suma directo."))
codigo(l.shapes, 0.55, 1.5, 6.1, 2.45, '''def contar_huespedes(lista_hotel):
    total = 0
    for piso in range(0, len(lista_hotel), 1):
        for habitacion in range(0, len(lista_hotel[piso]), 1):
            total = total + lista_hotel[piso][habitacion]
    return total''', 10, "Python")
texto(l.shapes, 0.55, 4.1, 6.0, 0.3, "contar_huespedes([[2, 0, 1], [3, 1], [0, 2, 2, 1]])  →  12", 10.5, AZUL_OSC,
      fuente=MONO)
COLS_H = (0.65, 1.95, 2.05, 1.15)
encabezados(l.shapes, 6.85, 1.5, list(zip(("piso", "lista_hotel[piso]", "suma del piso", "total"), COLS_H)), 0.38,
            tam=11.5)
filas_h = [("0", "[2, 0, 1]", "2 + 0 + 1 = 3", "3"), ("1", "[3, 1]", "3 + 1 = 4", "7"),
           ("2", "[0, 2, 2, 1]", "0 + 2 + 2 + 1 = 5", "12")]
for k, fila in enumerate(filas_h):
    g = m.grupo(l)
    f, c = COLORES_FILA[k]
    renglon(g.shapes, 6.85, 1.88 + k * 0.5, list(zip(fila, COLS_H)), 0.5, relleno=f, tam=12, colores={0: c, 1: c},
            negritas={0: True, 3: True}, mono=(1,))
    m.clic(l, g)
g = m.grupo(l)
texto(g.shapes, 6.85, 3.45, 5.8, 0.3, "total = 12 huéspedes en todo el hotel", 13, VERDE, True, "c")
m.clic(l, g)
g = m.grupo(l)
tarjeta(g.shapes, 0.55, 4.7, 5.95, 1.85, "Cine vs hotel", "- Cine: cada asiento es `1` o `0` → se **cuenta** con un "
        "`if`.\n- Hotel: cada habitación ya trae cuántos hay → se **suma** directo, sin `if`.\n- Los dos for son "
        "**los mismos**.", tam=12)
tarjeta(g.shapes, 6.8, 4.7, 5.95, 1.85, "Dónde va cada cosa", "- `total = 0` **antes** de los dos for: si va dentro "
        "del for de `piso`, regresaría 5 (sólo el último piso).\n- `return` **después** de los dos for.", tam=12)
m.clic(l, g)

# =====================================================================================
# 25 · Errores comunes
l = m.lamina("Errores comunes con dos índices", "Los cuatro que más aparecieron en las simulaciones. Cada uno se "
             "detecta con una prueba de escritorio.", notas=(
    "Revisar uno por uno con lista_sala = [[1, 0, 1], [0, 0, 1]]. 1: lista_sala[asiento][fila] con asiento = 2 "
    "pide la fila 2, que no existe: IndexError. 2: si el for de asiento usa len(lista_sala), con filas de distinto "
    "tamaño se sale o se queda corto. 3: el contador dentro del for de fila regresa sólo lo de la última fila: 1 "
    "en vez de 3. 4: el return dentro del for de fila regresa 2 (sólo la fila 0)."))
errores = [("1 · Índices al revés", "`lista_sala[asiento][fila]`", "`lista_sala[fila][asiento]`", "Primero la fila, luego el asiento. "
            "Al revés pide filas que no existen: IndexError."),
           ("2 · El largo equivocado", "`for asiento in range(0, len(lista_sala), 1)`",
            "`for asiento in range(0, len(lista_sala[fila]), 1)`", "`asiento` recorre los asientos de esa fila, no las filas."),
           ("3 · Contador dentro del for de fila", "`for fila …:`\n`    ocupados = 0`", "`ocupados = 0`\n`for fila …:`",
            "Se reinicia en cada fila: regresa 1 en vez de 3."),
           ("4 · return dentro del for de fila", "`        …`\n`    return ocupados`  (dentro)", "`return ocupados`  (después de los dos for)",
            "Sólo revisa la fila 0: regresa 2 en vez de 3.")]
for k, (t, mal, bien, por) in enumerate(errores):
    x = 0.55 + (k % 2) * 6.25
    y = 1.55 + (k // 2) * 2.5
    g = m.grupo(l)
    caja(g.shapes, x, y, 5.95, 2.3, FONDO, BORDE)
    texto(g.shapes, x + 0.2, y + 0.12, 5.6, 0.3, t, 14, MARINO, True)
    texto(g.shapes, x + 0.2, y + 0.5, 0.4, 0.3, "✗", 14, ROJO, True)
    texto(g.shapes, x + 0.55, y + 0.5, 5.2, 0.5, mal, 12, ROJO, color_codigo=ROJO)
    texto(g.shapes, x + 0.2, y + 1.05, 0.4, 0.3, "✓", 14, VERDE, True)
    texto(g.shapes, x + 0.55, y + 1.05, 5.2, 0.5, bien, 12, VERDE, color_codigo=VERDE)
    texto(g.shapes, x + 0.2, y + 1.65, 5.6, 0.6, por, 11.5, TEXTO)
    m.clic(l, g)

# =====================================================================================
# 26 · Práctica
l = m.lamina("Práctica", "En tu cuaderno o en equipos. Primero haz la prueba de escritorio; después revisamos con un "
             "clic.", notas=(
    "Dar unos 15 minutos. El 1 conecta con Big O (Clase 8): n². El 2 y el 3 son del estilo de la simulación 3, "
    "que está abierta toda la semana en la plataforma. El 4 tiene truco: la diagonal sólo necesita un índice."))
ejs = [("1 · ¿Cuántas vueltas?", "En `buscar_pareja_tarjeta` con **4** productos y ninguna pareja que sume el saldo: "
        "¿cuántas veces se ejecuta el `if`? ¿En cuántas de ellas `i != j`?"),
       ("2 · Ventas por sucursal (OXXO)", "`sumar_ventas_sucursales(lista_sucursales)`: cada sucursal es una lista de "
        "ventas. Regresa una lista con el total de cada una.\n`[[100, 50], [20]]` → `[150, 20]`"),
       ("3 · Primer asiento libre (Cinemex)", "`buscar_asiento_libre(lista_sala)`: regresa `[fila, asiento]` del primer `0` "
        "que encuentre, o `None` si la sala está llena.\n`[[1, 1], [1, 0]]` → `[1, 1]`"),
       ("4 · Reto: la diagonal", "`sumar_diagonal(lista_tablero)`: el tablero es cuadrado. Suma "
        "`lista_tablero[0][0]`, `lista_tablero[1][1]`… ¿Necesitas dos for?\n`[[1, 2], [3, 4]]` → `5`")]
for k, (t, c) in enumerate(ejs):
    x = 0.55 + (k % 2) * 6.25
    y = 1.55 + (k // 2) * 2.5
    tarjeta(l.shapes, x, y, 5.95, 2.3, t, c, tam=12.5, tam_titulo=14)

# =====================================================================================
# 27 · Soluciones 1 y 2
l = m.lamina("Soluciones · Ejercicios 1 y 2", "Una solución posible: los nombres de las variables pueden variar.",
             notas=("1: el for de i da 4 vueltas y por cada una el de j da 4: 16 veces el if. Las 4 de la diagonal "
                    "tienen i == j, así que 12 parejas válidas. 2: un for por sucursal y otro por venta (por eso se llaman así); el total se "
                    "reinicia en CADA sucursal (aquí sí va dentro del for de afuera) y el append va después del for "
                    "de adentro."))
caja(l.shapes, 0.55, 1.55, 4.6, 4.95, FONDO, BORDE)
texto(l.shapes, 0.75, 1.68, 4.2, 0.3, "1 · ¿Cuántas vueltas?", 14, AZUL, True)
g = m.grupo(l)
texto(g.shapes, 0.75, 2.15, 4.2, 4.2, "- El for de `i` da **4** vueltas.\n- Por cada una, el de `j` da **4**.\n- "
      "El `if` se ejecuta 4 × 4 = **16** veces.\n- 4 de ellas son la diagonal (`i == j`): quedan **12** parejas "
      "válidas.\n\nCon n productos: **n²** revisiones (Big O, Clase 8).", 13, TEXTO)
m.clic(l, g)
texto(l.shapes, 5.4, 1.55, 7.35, 0.3, "2 · Ventas por sucursal", 14, AZUL, True)
g = m.grupo(l)
codigo(g.shapes, 5.4, 1.95, 7.35, 3.1, '''def sumar_ventas_sucursales(lista_sucursales):
    lista_totales = []
    for sucursal in range(0, len(lista_sucursales), 1):
        total = 0
        for venta in range(0, len(lista_sucursales[sucursal]), 1):
            total = total + lista_sucursales[sucursal][venta]
        lista_totales.append(total)
    return lista_totales''', 10.5, "Python")
texto(g.shapes, 5.4, 5.2, 7.35, 1.3, "Aquí `total = 0` **sí** va dentro del for de `sucursal`: cada sucursal empieza "
      "su propia suma. El `append` va después del for de `venta`, cuando la suma de esa sucursal ya terminó.", 12, TEXTO)
m.clic(l, g)

# =====================================================================================
# 28 · Soluciones 3 y 4
l = m.lamina("Soluciones · Ejercicios 3 y 4", "En el 3, el return dentro de los dos for sí es correcto: queremos el "
             "**primer** asiento libre.", notas=(
    "3: en cuanto encuentra un 0 regresa [fila, asiento] y la función termina; si los dos for terminan sin encontrarlo, "
    "regresa None (después de los dos for). Igual que la tarjeta de regalo. 4: la diagonal es donde la fila y la "
    "columna son iguales, así que basta un índice: lista_tablero[i][i]. Dos for darían n² pasos para hacer lo "
    "que uno hace en n."))
texto(l.shapes, 0.55, 1.55, 6.6, 0.3, "3 · Primer asiento libre", 14, AZUL, True)
g = m.grupo(l)
codigo(g.shapes, 0.55, 1.95, 6.6, 2.75, '''def buscar_asiento_libre(lista_sala):
    for fila in range(0, len(lista_sala), 1):
        for asiento in range(0, len(lista_sala[fila]), 1):
            if lista_sala[fila][asiento] == 0:
                lista_asiento = [fila, asiento]
                return lista_asiento
    return None''', 10, "Python")
texto(g.shapes, 0.55, 4.85, 6.6, 1.5, "Igual que la tarjeta de regalo: el `return` de adentro termina en cuanto "
      "encuentra un lugar; `return None` va **después** de los dos for (sólo llega ahí si la sala está llena).", 12,
      TEXTO)
m.clic(l, g)
texto(l.shapes, 7.4, 1.55, 5.35, 0.3, "4 · Reto: la diagonal", 14, AZUL, True)
g = m.grupo(l)
codigo(g.shapes, 7.4, 1.95, 5.35, 2.05, '''def sumar_diagonal(lista_tablero):
    total = 0
    for i in range(0, len(lista_tablero), 1):
        total = total + lista_tablero[i][i]
    return total''', 11, "Python")
texto(g.shapes, 7.4, 4.15, 5.35, 2.2, "**Un solo for**: en la diagonal la fila y la columna son iguales, así que el "
      "mismo `i` sirve para las dos: `lista_tablero[i][i]`.\n\nDos for revisarían n² casillas para usar sólo n.", 12,
      TEXTO)
m.clic(l, g)

# =====================================================================================
# Para llevar · Parte 2
l = m.oscura()
texto(l.shapes, 0.8, 0.55, 11, 0.6, "Para llevar", 30, BLANCO, True)
llevar = [('Tu GitHub', 'Tu currículum técnico: README claro, constancia y proyectos que puedas explicar línea por línea.'), ('Un índice', '`lista[i]`: el índice empieza en 0 y llega a `len(lista) - 1`.'), ('Dos índices', 'El for de `j` da todas sus vueltas por cada vuelta del de `i`: n × n = n².'), ('Prueba de escritorio', 'Una tabla con `i`, `j` y cada variable: un renglón por paso.'), ('Listas de listas', '`lista_sala[fila][asiento]`: primero la fila, luego el asiento. El largo de la fila es `len(lista_sala[fila])`.'), ('Errores comunes', 'Índices al revés, contador dentro del for, return dentro del for.')]
for i, (t, c) in enumerate(llevar):
    x = 0.8 + (i % 3) * 3.95
    y = 1.6 + (i // 3) * 2.05
    caja(l.shapes, x, y, 3.75, 1.8, PIZARRA, None, 0.08)
    texto(l.shapes, x + 0.22, y + 0.2, 3.3, 0.3, t, 14, ACENTOS[i], True)
    texto(l.shapes, x + 0.22, y + 0.6, 3.3, 1.1, c, 12.5, "E2E8F0", color_codigo="93C5FD")
texto(l.shapes, 0.8, 5.95, 11.7, 0.8, 'La simulación 3 está abierta toda la semana: ahí están los dos índices, con sus pruebas avanzadas a la vista.', 16, "CBD5E1", alinear="c")

guardar_mazo(m, "Clase_23_Parte_2_26_Nov_2026_GitHub_y_Dos_Indices")
