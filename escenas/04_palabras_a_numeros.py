# Escena 4 — PalabrasANumeros
# Render: manim -ql escenas/04_palabras_a_numeros.py PalabrasANumeros   (o: bash preview.sh 4)
from comun import *


class PalabrasANumeros(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        frase1 = Text("El ___ ladra por la noche", font_size=32, color=TEXTO).shift(UP * 1.5)
        frase2 = Text("El ___ vigila la casa", font_size=32, color=TEXTO).shift(UP * 0.5)

        ctx1 = Text("ladra / noche", font_size=20, color=ACENTO_1).next_to(frase1, RIGHT, buff=0.3)
        ctx2 = Text("vigila / casa", font_size=20, color=ACENTO_1).next_to(frase2, RIGHT, buff=0.3)

        self.play(Write(frase1))
        self.play(Write(frase2))
        self.play(FadeIn(ctx1), FadeIn(ctx2))

        p_perro   = Dot(LEFT * 2.5 + DOWN * 1.5, color=ACENTO_1, radius=0.1)
        p_guardian = Dot(RIGHT * 2.0 + DOWN * 1.5, color=ACENTO_1, radius=0.1)
        lbl_p = Text("perro",    font_size=22, color=ACENTO_1).next_to(p_perro,    UP, buff=0.15)
        lbl_g = Text("guardián", font_size=22, color=ACENTO_1).next_to(p_guardian, UP, buff=0.15)

        self.play(FadeIn(p_perro), FadeIn(p_guardian), FadeIn(lbl_p), FadeIn(lbl_g))

        target_p = Dot(LEFT * 0.3 + DOWN * 1.5, color=ACENTO_1, radius=0.1)
        target_g = Dot(RIGHT * 0.3 + DOWN * 1.5, color=ACENTO_1, radius=0.1)

        self.play(
            p_perro.animate.move_to(target_p.get_center()),
            lbl_p.animate.next_to(target_p.get_center(), UP, buff=0.15),
            p_guardian.animate.move_to(target_g.get_center()),
            lbl_g.animate.next_to(target_g.get_center(), UP, buff=0.15),
            run_time=1.2,
        )

        linea_c = Line(target_p.get_center(), target_g.get_center(), color=ACENTO_1, stroke_width=2)
        self.play(Create(linea_c))

        rotulo = Text("una palabra se define por su compañía", font_size=24, color=TEXTO_SEC)
        rotulo.shift(DOWN * 2.8)
        self.play(Write(rotulo))
        self.wait(1.2)
        self.play(*[FadeOut(m) for m in self.mobjects])
