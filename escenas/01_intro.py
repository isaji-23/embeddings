# Escena 1 — Intro
# Render: manim -ql escenas/01_intro.py Intro   (o: bash preview.sh 1)
from comun import *


class Intro(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        self.wait(1.5)

        lineas = VGroup(
            Text("¿Cómo sabe una máquina", font_size=42, color=TEXTO),
            Text("que «coche» y «automóvil»", font_size=42, color=TEXTO),
            Text("significan lo mismo?", font_size=42, color=TEXTO),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)

        self.play(LaggedStart(
            *[Write(ln) for ln in lineas],
            lag_ratio=0.6,
            run_time=2.2,
        ))
        self.wait(1.8)

        # Suben para dejar espacio a las cajas
        self.play(lineas.animate.move_to(UP * 2.2))

        t_coche = Text("coche", font_size=36, color=TEXTO)
        t_auto  = Text("automóvil", font_size=36, color=TEXTO)
        t_coche.move_to(LEFT * 2.5 + DOWN * 0.5)
        t_auto.move_to(RIGHT * 2.5 + DOWN * 0.5)

        rec_c = SurroundingRectangle(t_coche, corner_radius=0.15, color=ACENTO_1, fill_opacity=0.08, buff=0.2)
        rec_a = SurroundingRectangle(t_auto,  corner_radius=0.15, color=ACENTO_1, fill_opacity=0.08, buff=0.2)

        linea = DashedLine(rec_c.get_right(), rec_a.get_left(), color=ACENTO_1, dash_length=0.12)

        self.play(LaggedStart(
            AnimationGroup(Create(rec_c), Write(t_coche)),
            AnimationGroup(Create(rec_a), Write(t_auto)),
            lag_ratio=0.4,
        ))
        self.wait(9)
        self.play(Create(linea))
        self.play(Indicate(VGroup(t_coche, rec_c, linea, t_auto, rec_a), scale_factor=1.05))
        self.wait(3)

        palabra_clave = Text("Embeddings.", font_size=64, color=ACENTO_2, weight=BOLD)
        palabra_clave.move_to(ORIGIN)

        self.play(
            FadeOut(VGroup(t_coche, rec_c, linea, t_auto, rec_a)),
            FadeOut(lineas),
        )
        self.wait(0.6)
        self.play(Write(palabra_clave))
        self.wait(3)
        self.play(*[FadeOut(m) for m in self.mobjects])
        self.wait(1.5)
