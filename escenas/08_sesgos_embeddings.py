# Escena 8 — SesgosEmbeddings
# Render: manim -ql escenas/08_sesgos_embeddings.py SesgosEmbeddings   (o: bash preview.sh 8)
from comun import *


class SesgosEmbeddings(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        ax = ejes_2d([-3.5, 2, 1], [-3, 4, 1], 6, 6.5)
        ax.move_to(ORIGIN)
        self.play(Create(ax))

        for nombre, (x, y) in SESGO_2D.items():
            p = ax.c2p(x, y)
            color = ACENTO_1
            dot = Dot(p, color=color, radius=0.08)
            lbl = Text(nombre, font_size=18, color=color).next_to(p, UP, buff=0.12)
            self.play(FadeIn(dot), Write(lbl), run_time=0.3)

        # Dirección de género en SESGO (magenta)
        mujer_c  = np.array(SESGO_2D["mujer"])
        hombre_c = np.array(SESGO_2D["hombre"])
        origen_ax = ax.c2p(0, 0, 0)

        p_mujer  = ax.c2p(*mujer_c)
        p_hombre = ax.c2p(*hombre_c)
        arr_genero = flecha_2d(p_mujer, p_hombre, SESGO)
        lbl_g = Text("dirección género", font_size=18, color=SESGO).next_to(arr_genero, DOWN, buff=0.12)
        self.play(GrowArrow(arr_genero), Write(lbl_g))
        self.wait(0.5)

        # Aplicar dirección género a enfermera → médico
        enf_c    = np.array(SESGO_2D["enfermera"])
        medico_c = np.array(SESGO_2D["médico"])
        p_enf    = ax.c2p(*enf_c)
        p_medico = ax.c2p(*medico_c)

        delta_g = ax.c2p(*hombre_c) - ax.c2p(*mujer_c)
        arr_sesgo = flecha_2d(p_enf, p_enf + delta_g, SESGO)
        self.play(GrowArrow(arr_sesgo))

        circ = Circle(radius=0.22, color=SESGO, stroke_width=2).move_to(p_medico)
        self.play(Create(circ))
        lbl_medico = Text("médico ← aterriza aquí", font_size=18, color=SESGO).next_to(p_medico, RIGHT, buff=0.15)
        self.play(Write(lbl_medico))

        # Señalar enfermero (lejos)
        p_enfermero = ax.c2p(*SESGO_2D["enfermero"])
        dot_enf = Dot(p_enfermero, color=ACENTO_1)
        lbl_enf_esperado = Text("enfermero\n(esperado)", font_size=16, color=TEXTO_SEC).next_to(p_enfermero, RIGHT, buff=0.12)
        self.play(Indicate(dot_enf, scale_factor=2.0), FadeIn(lbl_enf_esperado))

        sub = subtitulo("el modelo hereda los sesgos del texto con que aprendió")
        self.play(FadeIn(sub))
        self.wait(2.0)
        self.play(*[FadeOut(m) for m in self.mobjects])
