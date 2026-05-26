# Escena 6 — DimensionesReales
# Render: manim -ql escenas/06_dimensiones_reales.py DimensionesReales   (o: bash preview.sh 6)
from comun import *


class DimensionesReales(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        # Vector inicial de 3 componentes
        def vec_text(componentes, puntos_suspension=False):
            vals = ", ".join(f"{v:.2f}" for v in componentes)
            sufijo = ", ..." if puntos_suspension else ""
            return Text(f"[{vals}{sufijo}]", font_size=28, color=ACENTO_1)

        vec_mob = vec_text(VEC_DEMO)
        vec_mob.move_to(UP * 0.5)
        self.play(FadeIn(vec_mob))

        contador_txt = Text("3 dimensiones", font_size=24, color=ACENTO_1)
        contador_txt.next_to(vec_mob, DOWN, buff=0.4)
        self.play(FadeIn(contador_txt))
        self.wait(0.5)

        # Crecer por hitos
        extra_pool = [0.31, -0.77, 0.12, 0.55, -0.09, 0.44, -0.23, 0.67,
                      0.18, -0.51, 0.39, 0.82, -0.15, 0.27, -0.63, 0.08,
                      0.74, -0.38, 0.91, -0.02, 0.56, -0.84, 0.33, 0.19,
                      -0.72, 0.47, -0.29, 0.65, 0.11, -0.43, 0.88, -0.57,
                      0.24, -0.96, 0.13, 0.70, -0.35, 0.49, 0.00, -0.68,
                      0.37, -0.15, 0.82, 0.03, -0.91, 0.60, -0.22, 0.78,
                      0.45, -0.07, 0.54, -0.33, 0.21, -0.85, 0.16, 0.93,
                      -0.48, 0.26, -0.59, 0.42, 0.08, -0.74, 0.67, -0.11,
                      0.38, -0.50, 0.79, -0.04, 0.52, 0.17, -0.89, 0.61,
                      -0.27, 0.34, 0.95, -0.62, 0.09, -0.46, 0.71, 0.23,
                      -0.98, 0.40, -0.19, 0.58, 0.02, -0.76, 0.83, -0.36,
                      0.14, -0.53, 0.99, 0.28, -0.41, 0.66, -0.08, 0.53,
                      0.80, -0.25, 0.44, -0.87, 0.32, 0.06, -0.64, 0.75,
                      -0.18, 0.50, -0.32, 0.97, 0.07, -0.55, 0.69, -0.13]

        all_vals = list(VEC_DEMO) + extra_pool

        prev_hito = 3
        for hito in DIMS_HITO[1:]:
            nuevos = all_vals[:hito]
            nuevo_mob = vec_text(nuevos[:4], puntos_suspension=(hito > 4))
            nuevo_mob.move_to(UP * 0.5)
            nuevo_count = Text(f"{hito} dimensiones", font_size=24, color=ACENTO_1)
            nuevo_count.next_to(nuevo_mob, DOWN, buff=0.4)
            self.play(
                Transform(vec_mob, nuevo_mob),
                Transform(contador_txt, nuevo_count),
                run_time=0.5,
            )
            self.wait(0.2)

        rotulo = Text(
            "Aquí dibujamos 3D para verlo.\nLos embeddings reales: cientos o miles.",
            font_size=24, color=TEXTO_SEC, line_spacing=1.4,
        )
        rotulo.next_to(contador_txt, DOWN, buff=0.7)
        self.play(Write(rotulo))
        self.wait(1.5)
        self.play(*[FadeOut(m) for m in self.mobjects])
