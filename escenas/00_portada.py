# Escena 0 — Portada (título + autor)
# Render: manim -ql escenas/00_portada.py Portada   (o: bash preview.sh Portada)
from comun import *


class Portada(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        # Título principal + subtítulo largo.
        titulo = Text("De palabras a coordenadas",
                      font_size=52, color=TEXTO, weight=BOLD)

        subtitulo = VGroup(
            Text("cómo una máquina entiende", font_size=30, color=ACENTO_1),
            Text("que «coche» y «automóvil»", font_size=30, color=ACENTO_1),
            Text("son lo mismo", font_size=30, color=ACENTO_1),
        ).arrange(DOWN, buff=0.18)

        bloque = VGroup(titulo, subtitulo).arrange(DOWN, buff=0.55).move_to(UP * 0.6)

        # Línea separadora y autor.
        linea = Line(LEFT * 2.6, RIGHT * 2.6, color=TEXTO_SEC, stroke_width=1.5)
        autor = Text("Iñigo S. Jiménez Montoro", font_size=28, color=TEXTO)
        pie = VGroup(linea, autor).arrange(DOWN, buff=0.3)
        pie.next_to(bloque, DOWN, buff=0.9)

        self.wait(0.6)
        self.play(Write(titulo), run_time=1.6)
        self.play(LaggedStart(
            *[FadeIn(ln, shift=UP * 0.2) for ln in subtitulo],
            lag_ratio=0.4, run_time=1.6,
        ))
        self.wait(0.4)
        self.play(Create(linea), FadeIn(autor, shift=UP * 0.2), run_time=1.0)
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
        self.wait(0.5)
