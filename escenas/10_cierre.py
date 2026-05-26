# Escena 10 — Cierre
# Render: manim -ql escenas/10_cierre.py Cierre   (o: bash preview.sh 10)
from comun import *


class Cierre(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        titulo = Text("Cuatro ideas para llevarte", font_size=38, color=ACENTO_1)
        titulo.to_edge(UP, buff=0.7)
        self.play(Write(titulo))

        ideas = [
            ("1. Significado = posición",               ACENTO_2),
            ("2. Similitud = cercanía / ángulo",        ACENTO_1),
            ("3. Relaciones = direcciones constantes",  ACENTO_3),
            ("4. No son neutrales: heredan sesgos",     SESGO),
        ]

        filas = VGroup()
        for txt, color in ideas:
            fila = Text(txt, font_size=30, color=color)
            filas.add(fila)
        filas.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        filas.next_to(titulo, DOWN, buff=0.6)

        for fila in filas:
            self.play(FadeIn(fila, shift=RIGHT * 0.3), run_time=0.6)

        cierre_txt = Text(
            "La próxima vez que un buscador te entienda\nauque uses otras palabras: pura geometría del significado.",
            font_size=22, color=TEXTO_SEC, line_spacing=1.3,
        )
        cierre_txt.next_to(filas, DOWN, buff=0.6)
        self.play(Write(cierre_txt))
        self.wait(2.0)
        self.play(*[FadeOut(m) for m in self.mobjects])
