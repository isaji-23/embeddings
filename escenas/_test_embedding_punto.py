# Escena de prueba — embedding -> punto -> mover, SIN convergencia fea.
# Causa del "punto desde el centro": Transform empareja los 19 submobjects
# del Text con 19 copias del target colocadas en el centro del target, así
# que los glifos CONVERGEN a ese punto. Fix: encoger el Text como un todo y
# revelar el Dot en el mismo sitio (sin morph glifo-a-glifo).
# Render: manim -ql escenas/_test_embedding_punto.py TestPuntoEmbedding
from comun import *


class TestPuntoEmbedding(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        emb = Text("[0.62, -0.14, 0.88]", font_size=28, color=ACENTO_2)
        emb2 = Text("[0.14, -0.18, 0.20]", font_size=28, color=ACENTO_2)
        square = Square(side_length=1.0, color=ACENTO_2, fill_opacity=1.0)
        circle = Circle(radius=0.5, color=ACENTO_2, fill_opacity=1.0)
        dot = Dot(color=ACENTO_2, radius=0.1)
        emb.move_to(LEFT * 3.5 + UP * 1.5)
        square.move_to(RIGHT * 3.5 + UP * 1.5)
        self.add(emb)
        # centro = emb.get_center()
        # dot = Dot(centro, color=ACENTO_2, radius=0.1)
        self.wait(1.0)

        self.play(
            ReplacementTransform(square, dot),
            run_time=1.0,
        )
        self.wait(0.5)

        # 2. mueve el punto a su posición
        # self.play(dot.animate.move_to(RIGHT * 3.5 + DOWN * 1.5), run_time=1.4)
        # self.wait(1.0)
