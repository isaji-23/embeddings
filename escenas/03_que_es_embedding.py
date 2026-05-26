# Escena 3 — QueEsEmbedding
# Render: manim -ql escenas/03_que_es_embedding.py QueEsEmbedding   (o: bash preview.sh 3)
from comun import *


class QueEsEmbedding(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        ax = ejes_2d([0, 6, 1], [0, 5, 1], 7, 5.5)
        ax.move_to(ORIGIN)
        lbl_x = Text("tamaño", font_size=20, color=TEXTO_SEC).next_to(ax.x_axis, DOWN, buff=0.15)
        lbl_y = Text("peligrosidad", font_size=20, color=TEXTO_SEC).next_to(ax.y_axis, LEFT, buff=0.1).rotate(PI/2)

        self.play(Create(ax), Write(lbl_x), Write(lbl_y))

        mascotas = ["ratón", "conejo", "gato", "perro"]
        depred   = ["lobo", "tigre", "león", "elefante"]

        puntos_grupo = []
        for nombre, (x, y) in ANIMALES_2D.items():
            color = ACENTO_2 if nombre in mascotas else ACENTO_3
            p = ax.c2p(x, y)
            dot = Dot(p, color=color, radius=0.08)
            lbl = Text(nombre, font_size=18, color=color).next_to(p, UP, buff=0.15)
            puntos_grupo.append((dot, lbl, color))

        for dot, lbl, _ in puntos_grupo:
            self.play(FadeIn(dot, scale=0.5), Write(lbl), run_time=0.35)

        # Círculos de cluster
        pts_m = [ax.c2p(*ANIMALES_2D[n]) for n in mascotas]
        pts_d = [ax.c2p(*ANIMALES_2D[n]) for n in depred]
        center_m = np.mean(pts_m, axis=0)
        center_d = np.mean(pts_d, axis=0)

        circ_m = Circle(radius=1.1, color=ACENTO_2, fill_opacity=0.08, stroke_width=1.5).move_to(center_m)
        circ_d = Circle(radius=1.3, color=ACENTO_3, fill_opacity=0.08, stroke_width=1.5).move_to(center_d)

        self.play(FadeIn(circ_m), FadeIn(circ_d))

        gato_p  = ax.c2p(*ANIMALES_2D["gato"])
        perro_p = ax.c2p(*ANIMALES_2D["perro"])
        self.play(Indicate(Dot(gato_p), scale_factor=2.0), Indicate(Dot(perro_p), scale_factor=2.0))

        sub = subtitulo("posición = significado")
        self.play(FadeIn(sub))
        self.wait(1.5)
        self.play(*[FadeOut(m) for m in self.mobjects])
