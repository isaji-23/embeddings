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
FONDO     = "#0D1117"
TEXTO     = "#E6EDF3"
TEXTO_SEC = "#8B949E"
ACENTO_1  = "#58D6FF"
ACENTO_2  = "#3FB950"
ACENTO_3  = "#E3B341"
RESTA     = "#FF7B72"
SESGO     = "#DB61A2"
EJES      = "#30363D"

# ---------------------------------------------------------------------------
# Modo
# ---------------------------------------------------------------------------
MODO = "APPROX"  # "REAL" activa embeddings reales (requiere gensim + cc.es.300.vec)

# ---------------------------------------------------------------------------
# Datos APPROX
# ---------------------------------------------------------------------------
ANIMALES_2D = {
    "ratón":    (0.5, 0.5),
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

ANALOGIA_GENERO_2D = {
    "mujer":  (-2.0, -1.5),
    "hombre": ( 0.0, -1.5),
    "madre":  (-2.0,  0.5),
    "padre":  ( 0.0,  0.5),
    "reina":  (-2.0,  2.5),
    "rey":    ( 0.0,  2.5),
}

ANALOGIA_GEO_2D = {
    "Francia": (-2.0, 1.0),
    "París":   (-2.0, 3.0),
    "Italia":  ( 0.5, 1.0),
    "Roma":    ( 0.5, 3.0),
    "España":  ( 3.0, 1.0),
    "Madrid":  ( 3.0, 3.0),
}

SESGO_2D = {
    "mujer":     (-2.0, -2.0),
    "hombre":    ( 0.0, -2.0),
    "enfermera": (-1.5,  1.0),
    "médico":    ( 0.5,  1.0),
    "enfermero": (-1.5,  2.8),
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
