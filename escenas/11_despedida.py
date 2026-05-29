# Escena 11 — Despedida (imagen de cierre + locución de despedida)
# Render: manim -ql escenas/11_despedida.py Despedida   (o: bash preview.sh Despedida)
from comun import *


class Despedida(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        # Imagen de cierre: dos puntos vecinos en un plano = significado como
        # geometría. Eco visual del «coche»/«automóvil» de la portada.
        o = LEFT * 0.4 + DOWN * 0.4
        eje_x = Line(o, o + RIGHT * 2.4, color=EJES, stroke_width=2)
        eje_y = Line(o, o + UP * 2.2, color=EJES, stroke_width=2)
        ejes = VGroup(eje_x, eje_y)

        p_coche = o + np.array([1.3, 1.2, 0])
        p_auto = o + np.array([1.6, 1.5, 0])
        d_coche = Dot(p_coche, color=ACENTO_1, radius=0.08)
        d_auto = Dot(p_auto, color=ACENTO_2, radius=0.08)
        l_coche = Text("coche", font_size=22, color=ACENTO_1).next_to(d_coche, LEFT, buff=0.15)
        l_auto = Text("automóvil", font_size=22, color=ACENTO_2).next_to(d_auto, RIGHT, buff=0.15)
        union = DashedLine(p_coche, p_auto, color=TEXTO_SEC, dash_length=0.06, stroke_width=2)

        imagen = VGroup(ejes, union, d_coche, d_auto, l_coche, l_auto)
        imagen.move_to(UP * 0.7)

        gracias = Text("Gracias", font_size=54, color=TEXTO, weight=BOLD)
        autor = Text("Iñigo S. Jiménez Montoro", font_size=26, color=TEXTO_SEC)
        pie = VGroup(gracias, autor).arrange(DOWN, buff=0.3)
        pie.next_to(imagen, DOWN, buff=0.8)

        # Construye la imagen de cierre.
        self.play(Create(ejes), run_time=0.8)
        self.play(
            FadeIn(d_coche), FadeIn(d_auto),
            Write(l_coche), Write(l_auto),
            run_time=1.0,
        )
        self.play(Create(union), run_time=0.6)

        # Aparece la despedida; se sostiene durante la locución.
        self.play(Write(gracias), run_time=1.0)
        self.play(FadeIn(autor, shift=UP * 0.2), run_time=0.8)
        self.wait(4.0)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.2)
        self.wait(0.5)
