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
        self.wait(5.0)   # 3 dimensiones se mantiene hasta t=7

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
                run_time=1.0,
            )
            self.wait(0.6)

        self.wait(0.8)   # crecimiento de dimensiones termina en t=15.8
        self.play(*[FadeOut(m) for m in self.mobjects])

        # 4 - Izquierda: dos puntos que se acercan. Derecha: dos vectores
        #     con un ángulo que se anima. Todo aparece a la vez; primero se
        #     animan los puntos, luego los vectores y el ángulo.
        p_a = Dot(LEFT * 5.0 + UP * 1.3, color=ACENTO_1, radius=0.12)
        p_b = Dot(LEFT * 1.8 + DOWN * 1.3, color=ACENTO_2, radius=0.12)

        orig = RIGHT * 2.4 + DOWN * 0.8
        base_ang = 15 * DEGREES
        ang_ini = 70 * DEGREES
        long = 2.6
        v1 = flecha_2d(orig, orig + long * np.array([np.cos(base_ang), np.sin(base_ang), 0]), ACENTO_1)
        v2 = flecha_2d(orig, orig + long * np.array([np.cos(base_ang + ang_ini), np.sin(base_ang + ang_ini), 0]), ACENTO_2)

        # puntos y vectores aparecen a la vez (el arco se dibuja después)
        self.play(FadeIn(p_a, p_b, v1, v2))
        self.wait(2.2)   # los puntos se acercan en t=20

        # primero los puntos se acercan
        centro = (p_a.get_center() + p_b.get_center()) / 2
        self.play(
            p_a.animate.move_to(centro + LEFT * 0.35),
            p_b.animate.move_to(centro + RIGHT * 0.35),
            run_time=1.2,
        )
        self.wait(0.3)   # el ángulo aparece en t=21.5

        # luego se dibuja el ángulo y los vectores se animan
        arco = Angle(v1, v2, radius=0.9, color=ACENTO_3)
        self.play(Create(arco), run_time=0.9)
        arco.add_updater(lambda m: m.become(Angle(v1, v2, radius=0.9, color=ACENTO_3)))
        self.play(Rotate(v2, angle=-50 * DEGREES, about_point=orig), run_time=1.2)
        self.wait(0.6)

        arco.clear_updaters()
        # 5 - desaparece todo
        self.play(*[FadeOut(m) for m in self.mobjects])
