# Manim Community Edition v0.20.1
# Módulo común: paleta, datos, modo y funciones auxiliares.
# Cada escena hace `from comun import *` y reutiliza todo esto.
# (manim inserta esta carpeta en sys.path al renderizar, así que el import
#  directo `comun` resuelve sin necesidad de paquete instalado.)

from manim import *
import numpy as np

# ---------------------------------------------------------------------------
# Paleta
# ---------------------------------------------------------------------------
FONDO     = "#000000"
TEXTO     = "#F5F5F5"
TEXTO_SEC = "#777777"
ACENTO_1  = "#00D4FF"
ACENTO_2  = "#00E676"
ACENTO_3  = "#FFD740"
RESTA     = "#FF5252"
SESGO     = "#FF4081"
EJES      = "#1E1E1E"

# ---------------------------------------------------------------------------
# Modo
# ---------------------------------------------------------------------------
MODO = "APPROX"  # "REAL" activa embeddings reales (requiere gensim + cc.es.300.vec)

# ---------------------------------------------------------------------------
# Datos APPROX
# ---------------------------------------------------------------------------
ANIMALES_2D = {
    "tortuga":  (0.5, 0.5),
    "conejo":   (1.0, 0.6),
    "gato":     (2.0, 1.4),
    "perro":    (2.6, 1.1),
    "lobo":     (3.0, 3.6),
    "tigre":    (4.2, 4.4),
    "león":     (4.6, 4.1),
    "elefante": (5.0, 1.6),
}

ESPACIO_3D = {
    "perro":   (2.5, 2.2, 0.8),
    "gato":    (2.2, 2.5, 1.0),
    "lobo":    (2.8, 2.0, 0.6),
    "manzana": (-1.5, 1.0, 2.5),
    "plátano": (-1.8, 0.8, 2.6),
    "uva":     (-1.2, 1.2, 2.4),
}

# Analogías y sesgo en 3D. Coords elegidas para que el paralelogramo de la
# analogía se cumpla en las 3 componentes (la dirección semántica es constante).
ANALOGIA_GENERO_3D = {
    # dir género G=(2.5,0,1) constante; generación H=(0,2,1)
    "mujer":  (-2.0, -1.5, -1.0),
    "hombre": ( 0.5, -1.5,  0.0),   # mujer + G
    "madre":  (-2.0,  0.5,  0.0),   # mujer + H
    "padre":  ( 0.5,  0.5,  1.0),   # mujer + G + H  (= madre − mujer + hombre)
    "reina":  (-2.0,  2.5,  1.0),   # mujer + 2H
    "rey":    ( 0.5,  2.5,  2.0),   # mujer + G + 2H
}

ANALOGIA_GEO_3D = {
    # dir "capital de" K=(0,2,1) constante; entre países C=(2.5,0,1)
    "Francia": (-2.0, 0.5, -1.0),
    "Italia":  ( 0.5, 0.5,  0.0),   # Francia + C
    "España":  ( 3.0, 0.5,  1.0),   # Francia + 2C
    "París":   (-2.0, 2.5,  0.0),   # Francia + K
    "Roma":    ( 0.5, 2.5,  1.0),   # Italia + K  (= París − Francia + Italia)
    "Madrid":  ( 3.0, 2.5,  2.0),   # España + K
}

SESGO_3D = {
    # dir género G=(2.5,0,1); médico = enfermera + G (sesgo); enfermero fuera de esa línea
    "mujer":     (-2.0, -2.0, -1.0),
    "hombre":    ( 0.5, -2.0,  0.0),   # mujer + G
    "enfermera": (-1.5,  1.0,  0.5),
    "médico":    ( 1.0,  1.0,  1.5),   # enfermera + G  ← aterriza el sesgo
    "enfermero": (-1.5,  2.8, -0.5),   # esperado, fuera de la línea de sesgo
}

VEC_DEMO   = [0.62, -0.14, 0.88]
DIMS_HITO  = [3, 8, 16, 64, 384, 768]

PIPELINE_PASOS = [
    ("Documentos",       ACENTO_2),
    ("→ embeddings",     ACENTO_1),
    ("Índice vectorial", ACENTO_1),
    ("Consulta",         TEXTO),
    ("Vecinos cercanos", ACENTO_3),
    ("Resultados",       ACENTO_2),
]
CONSULTA_DEMO = "\"¿cómo cambio mi contraseña?\""
DOC_GANADOR   = "\"Restablecer credenciales de acceso\""

# ---------------------------------------------------------------------------
# Modo REAL (fallback a APPROX si no disponible)
# ---------------------------------------------------------------------------
RUTA_MODELO_REAL = "cc.es.300.vec"

def _coords_reales(grupo):
    try:
        from gensim.models import KeyedVectors
        from sklearn.decomposition import PCA
        import os
        if not os.path.exists(RUTA_MODELO_REAL):
            raise FileNotFoundError
        kv = KeyedVectors.load_word2vec_format(RUTA_MODELO_REAL, limit=200_000)
        palabras = list(grupo.keys())
        vecs = np.array([kv[p] for p in palabras])
        n_comp = len(next(iter(grupo.values())))
        pca = PCA(n_components=n_comp)
        red = pca.fit_transform(vecs)
        # Escalar al rango APPROX
        scale = max(abs(v) for coords in grupo.values() for v in coords)
        red_max = np.abs(red).max()
        if red_max > 1e-6:
            red = red * (scale / red_max)
        return {p: red[i] for i, p in enumerate(palabras)}
    except Exception:
        print("[MODO REAL] Dependencias/modelo no disponibles. Usando APPROX.")
        return None

def coords_de(grupo):
    if MODO == "REAL":
        resultado = _coords_reales(grupo)
        if resultado is not None:
            return resultado
    return {p: np.array(c, dtype=float) for p, c in grupo.items()}

# ---------------------------------------------------------------------------
# Funciones auxiliares
# ---------------------------------------------------------------------------

def subtitulo(texto, color=TEXTO_SEC):
    t = Text(texto, font_size=26, color=color)
    if t.width > 12:
        mid = len(texto) // 2
        sp = texto.rfind(" ", 0, mid)
        if sp == -1:
            sp = texto.find(" ", mid)
        if sp != -1:
            texto = texto[:sp] + "\n" + texto[sp+1:]
        t = Text(texto, font_size=26, color=color)
    t.to_edge(DOWN, buff=0.4)
    return t

def cambiar_subtitulo(escena, viejo, nuevo_texto):
    nuevo = subtitulo(nuevo_texto)
    escena.play(FadeOut(viejo), FadeIn(nuevo), run_time=0.4)
    return nuevo

def flecha_2d(origen, punta, color, stroke_width=4):
    return Arrow(
        origen, punta, buff=0, color=color,
        stroke_width=stroke_width,
        max_tip_length_to_length_ratio=0.15,
    )

def flecha_3d(origen, punta, color, thickness=0.02):
    return Arrow3D(start=origen, end=punta, color=color, thickness=thickness)

def vector_emb(ax, coords, color, thickness=0.03):
    # Embedding como vector desde el origen (en vez de un punto suelto).
    return flecha_3d(ax.c2p(0, 0, 0), ax.c2p(*coords), color, thickness=thickness)

def arco_angulo_3d(ax, coords_a, coords_b, color, radio=0.9, stroke_width=4):
    # Arco del ángulo entre dos vectores desde el origen, en el plano que
    # ambos generan. Se calcula en COORDENADAS DE ESCENA (vía c2p) por slerp
    # entre los vectores unitarios, así el ángulo se ve correcto tal como se
    # renderiza. Retorna (arco, grados).
    o = np.array(ax.c2p(0, 0, 0))
    a = np.array(ax.c2p(*coords_a)) - o
    b = np.array(ax.c2p(*coords_b)) - o
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    ua = a / na if na > 1e-8 else a
    ub = b / nb if nb > 1e-8 else b
    theta = np.arccos(np.clip(np.dot(ua, ub), -1.0, 1.0))

    def slerp(t):
        if theta < 1e-6:
            return o + radio * ua
        s = np.sin(theta)
        return o + radio * (np.sin((1 - t) * theta) / s * ua
                            + np.sin(t * theta) / s * ub)

    arco = ParametricFunction(slerp, t_range=[0, 1], color=color,
                              stroke_width=stroke_width)
    arco.set_shade_in_3d(True)
    return arco, np.degrees(theta)


def offset_radial(ax, coords, dist=0.5):
    # Desplaza la etiqueta más allá de la punta, en la dirección del vector,
    # para que no se solape con la flecha.
    o = ax.c2p(0, 0, 0)
    d = ax.c2p(*coords) - o
    n = np.linalg.norm(d)
    return d / n * dist if n > 1e-6 else np.array([0.2, 0.2, 0.2])

def etiqueta_3d(escena, texto, punto, color, font_size=20, offset=np.array([0.18, 0.18, 0.18])):
    # Etiqueta que mira siempre a cámara (billboard) en una escena 3D.
    lbl = Text(texto, font_size=font_size, color=color).move_to(punto + offset)
    escena.add_fixed_orientation_mobjects(lbl)
    return lbl

def punto_etiquetado(texto, punto, color, font_size=24, desplazamiento=UP*0.3):
    d = Dot(punto, color=color)
    lbl = Text(texto, font_size=font_size, color=color).next_to(punto, desplazamiento)
    return VGroup(d, lbl)

def ejes_2d(x_range, y_range, x_len, y_len):
    return Axes(
        x_range=x_range, y_range=y_range,
        x_length=x_len, y_length=y_len,
        axis_config={"color": EJES, "stroke_width": 2, "include_numbers": False},
    )

def ejes_3d(x_range=[-4,4,1], y_range=[-4,4,1], z_range=[-3,3,1]):
    return ThreeDAxes(
        x_range=x_range, y_range=y_range, z_range=z_range,
        axis_config={"color": EJES, "stroke_width": 2},
    )

def caja_etiquetada(texto, color, w=2.2, h=1.0):
    rect = RoundedRectangle(
        corner_radius=0.12, width=w, height=h,
        color=color, fill_color=color, fill_opacity=0.15,
        stroke_width=2,
    )
    lbl = Text(texto, font_size=22, color=TEXTO)
    lbl.move_to(rect.get_center())
    if lbl.width > w - 0.2:
        lbl.scale((w - 0.2) / lbl.width)
    return VGroup(rect, lbl)
