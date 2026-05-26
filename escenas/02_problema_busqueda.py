# Escena 2 — ProblemaBusqueda
# Render: manim -ql escenas/02_problema_busqueda.py ProblemaBusqueda   (o: bash preview.sh 2)
from comun import *


class ProblemaBusqueda(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        query_lbl = Text("Query:", font_size=28, color=TEXTO).to_edge(UP, buff=0.8).to_edge(LEFT, buff=1)
        query_txt = Text("\"felino doméstico\"", font_size=28, color=RESTA).next_to(query_lbl, RIGHT, buff=0.2)
        self.play(FadeIn(VGroup(query_lbl, query_txt)))

        docs_lbl = Text("Documentos en la base de datos:", font_size=24, color=TEXTO_SEC)
        docs_lbl.next_to(query_lbl, DOWN, buff=0.7).align_to(query_lbl, LEFT)
        self.play(Write(docs_lbl))

        docs_txts = ["gato negro", "perro labrador", "tigre salvaje"]
        docs = VGroup(*[Text(d, font_size=28, color=TEXTO) for d in docs_txts])
        docs.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        docs.next_to(docs_lbl, DOWN, buff=0.4).align_to(docs_lbl, LEFT)

        for d in docs:
            self.play(FadeIn(d, shift=RIGHT * 0.2), run_time=0.4)

        for d in docs:
            cross = Cross(d, stroke_color=RESTA, stroke_width=4)
            self.play(Create(cross), run_time=0.4)

        cero = Text("0 coincidencias", font_size=32, color=RESTA)
        cero.next_to(docs, DOWN, buff=0.6)
        self.play(Write(cero))
        self.wait(1.0)

        moraleja = Text("Necesitamos significado, no caracteres.", font_size=30, color=ACENTO_2)
        moraleja.next_to(cero, DOWN, buff=0.5)
        self.play(FadeOut(cero), Write(moraleja))
        self.wait(1.2)
        self.play(*[FadeOut(m) for m in self.mobjects])
