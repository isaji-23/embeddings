# Escena 10 — Cierre
# Render: manim -ql escenas/10_cierre.py Cierre   (o: bash preview.sh 10)
from comun import *


def _icono_posicion(color):
    # Un cuadrante (ejes en L) + punto = posición.
    o = LEFT * 0.3 + DOWN * 0.3
    eje_x = Line(o, o + RIGHT * 0.7, color=color, stroke_width=2)
    eje_y = Line(o, o + UP * 0.7, color=color, stroke_width=2)
    dot = Dot(o + np.array([0.42, 0.45, 0]), color=color, radius=0.07)
    return VGroup(eje_x, eje_y, dot)


def _icono_angulo(color):
    # Dos vectores desde el mismo origen + arco del ángulo.
    o = LEFT * 0.25 + DOWN * 0.2
    p1 = o + np.array([0.55, 0.08, 0])
    p2 = o + np.array([0.42, 0.42, 0])
    v1 = flecha_2d(o, p1, color, stroke_width=3)
    v2 = flecha_2d(o, p2, color, stroke_width=3)
    a1 = np.arctan2(p1[1] - o[1], p1[0] - o[0])
    a2 = np.arctan2(p2[1] - o[1], p2[0] - o[0])
    arco = Arc(radius=0.22, start_angle=a1, angle=a2 - a1,
               arc_center=o, color=color, stroke_width=3)
    return VGroup(v1, v2, arco)


def _icono_direcciones(color):
    # Dos flechas paralelas, igual longitud y dirección.
    a1 = flecha_2d([-0.3, 0.16, 0], [0.3, 0.16, 0], color, stroke_width=3)
    a2 = flecha_2d([-0.3, -0.16, 0], [0.3, -0.16, 0], color, stroke_width=3)
    return VGroup(a1, a2)


def _icono_sesgo(color):
    # Balanza torcida: pivote triangular + viga inclinada + platos desnivelados.
    pivote = Triangle(color=color, fill_color=color, fill_opacity=0.3,
                      stroke_width=2).scale(0.12)
    pivote.move_to([0, -0.18, 0])
    viga = Line([-0.32, 0.16, 0], [0.32, -0.04, 0], color=color, stroke_width=3)
    p_izq = Dot([-0.32, 0.16, 0], color=color, radius=0.06)
    p_der = Dot([0.32, -0.04, 0], color=color, radius=0.06)
    return VGroup(pivote, viga, p_izq, p_der)


class Cierre(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        titulo = Text("Cuatro ideas para llevarte", font_size=38, color=ACENTO_1)
        titulo.to_edge(UP, buff=0.7)
        self.play(Write(titulo), run_time=1.0)

        ideas = [
            ("Significado = posición",              ACENTO_2, _icono_posicion),
            ("Similitud = cercanía / ángulo",       ACENTO_1, _icono_angulo),
            ("Relaciones = direcciones constantes", ACENTO_3, _icono_direcciones),
            ("No son neutrales: heredan sesgos",    SESGO,    _icono_sesgo),
        ]

        filas = VGroup()
        for i, (txt, color, hacer_icono) in enumerate(ideas, start=1):
            icono = hacer_icono(color)
            icono.scale_to_fit_height(0.55)
            etq = Text(f"{i}. {txt}", font_size=30, color=color)
            fila = VGroup(icono, etq).arrange(RIGHT, buff=0.35)
            filas.add(fila)

        filas.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        filas.next_to(titulo, DOWN, buff=0.7)

        # Apariciones sincronizadas con la locución (segundos absolutos).
        apariciones = [2.0, 7.0, 12.0, 19.5]
        RT_FILA = 0.7
        fin_previo = 1.0  # acaba el Write del título
        for t, fila in zip(apariciones, filas):
            self.wait(t - fin_previo)
            icono, etq = fila
            self.play(
                FadeIn(etq, shift=RIGHT * 0.3),
                Create(icono),
                run_time=RT_FILA,
            )
            fin_previo = t + RT_FILA

        # t=27: transición a la frase final.
        self.wait(27.0 - fin_previo)
        self.play(FadeOut(titulo), FadeOut(filas), run_time=0.8)

        cierre_txt = Text(
            "Y ahora ya sabes que cada embedding\nconvierte el significado en geometría.",
            font_size=30, color=TEXTO, line_spacing=1.3,
        )
        cierre_txt.move_to(ORIGIN)
        self.play(Write(cierre_txt), run_time=1.5)  # 27.8 → 29.3

        # Se mantiene hasta t=32.5, luego se desvanece hasta t=34.
        self.wait(32.5 - 29.3)
        self.play(FadeOut(cierre_txt), run_time=1.5)
