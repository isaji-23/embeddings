# Escena 9 — PipelineBuscador
# Render: manim -ql escenas/09_pipeline_buscador.py PipelineBuscador   (o: bash preview.sh 9)
from comun import *


class PipelineBuscador(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        titulo = Text("Buscador semántico, de punta a punta", font_size=30, color=ACENTO_1)
        titulo.to_edge(UP, buff=0.5)
        self.play(Write(titulo))

        # Construir cajas en fila (dos filas de 3)
        cajas = [caja_etiquetada(txt, col) for txt, col in PIPELINE_PASOS]
        fila1 = VGroup(*cajas[:3]).arrange(RIGHT, buff=0.45)
        fila2 = VGroup(*cajas[3:]).arrange(RIGHT, buff=0.45)
        fila1.next_to(titulo, DOWN, buff=0.7)
        fila2.next_to(fila1, DOWN, buff=0.6)

        flechas_pipe = []
        for i in range(2):
            flechas_pipe.append(Arrow(cajas[i].get_right(), cajas[i+1].get_left(), buff=0.08, color=TEXTO_SEC, stroke_width=2))
        # Flecha de fila1 a fila2 (de caja 2 a caja 3)
        flechas_pipe.append(Arrow(cajas[2].get_bottom(), cajas[3].get_top(), buff=0.08, color=TEXTO_SEC, stroke_width=2))
        for i in range(3, 5):
            flechas_pipe.append(Arrow(cajas[i].get_right(), cajas[i+1].get_left(), buff=0.08, color=TEXTO_SEC, stroke_width=2))

        for c in cajas:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=0.35)
        for f in flechas_pipe:
            self.play(GrowArrow(f), run_time=0.25)

        consulta = Text(CONSULTA_DEMO, font_size=22, color=TEXTO)
        consulta.next_to(fila2, DOWN, buff=0.55)
        self.play(Write(consulta))

        # Pulso que recorre cajas
        pulso = Dot(radius=0.12, color=ACENTO_1)
        pulso.move_to(cajas[0].get_center())
        self.add(pulso)
        for i, c in enumerate(cajas):
            self.play(Flash(c, color=ACENTO_1, flash_radius=0.5), run_time=0.3)
            if i < len(cajas) - 1:
                self.play(pulso.animate.move_to(cajas[i+1].get_center()), run_time=0.25)

        doc_ganador = Text(DOC_GANADOR, font_size=24, color=ACENTO_2, weight=BOLD)
        doc_ganador.next_to(consulta, DOWN, buff=0.4)
        self.play(FadeIn(doc_ganador))

        nota = Text("sin compartir ninguna palabra", font_size=18, color=TEXTO_SEC)
        nota.next_to(doc_ganador, DOWN, buff=0.2)
        self.play(FadeIn(nota))
        self.wait(2.0)
        self.play(*[FadeOut(m) for m in self.mobjects])
