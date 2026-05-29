# Escena 5 — EspacioVectorial3D
# Render: manim -ql escenas/05_espacio_vectorial_3d.py EspacioVectorial3D   (o: bash preview.sh 5)
from comun import *


class EspacioVectorial3D(ThreeDScene):
    def construct(self):
        self.camera.background_color = FONDO

        ax = ejes_3d()
        coords = coords_de(ESPACIO_3D)

        animales = ["perro", "gato"]
        frutas = ["manzana", "uva"]

        # Azimut de cada cluster (centroide en xy) → hacia dónde mira la cámara.
        def azimut(nombres):
            c = np.mean([coords[n][:2] for n in nombres], axis=0)
            return np.arctan2(c[1], c[0])

        theta_animales = azimut(animales)
        theta_frutas = azimut(frutas)

        # Offset lateral: la cámara no se queda de frente al cluster, sino un
        # poco de lado, para ver la dirección de los vectores.
        OFFSET_LADO = 40 * DEGREES

        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES, zoom=0.7)
        self.wait(0.5)
        self.play(Create(ax))
        self.move_camera(phi=40 * DEGREES, theta=20 * DEGREES, zoom=0.85, run_time=2)

        # HUD fijo: aparece tras el primer movimiento de cámara.
        hud = Text("Visualización 3D - los reales viven en ~768D",
                   font_size=18, color=TEXTO_SEC).to_corner(UL, buff=0.2)
        self.add_fixed_in_frame_mobjects(hud)
        self.play(Write(hud))
        self.wait(1.5)

        # --- Dibujar un grupo: flecha desde origen + etiqueta billboard ---
        vectores = {}

        origen = ax.c2p(0, 0, 0)

        def dibujar_grupo(nombres, color):
            for nombre in nombres:
                c = coords[nombre]
                arr = vector_emb(ax, c, color)
                lbl = Text(nombre, font_size=20, color=color)
                # Billboard: siempre mira a la cámara (no se ve al revés).
                lbl.move_to(ax.c2p(*c) + offset_radial(ax, c, dist=0.55))
                self.add_fixed_orientation_mobjects(lbl)
                vectores[nombre] = VGroup(arr, lbl)
                self.play(GrowFromPoint(arr, origen), FadeIn(lbl), run_time=0.8)

        # 2 - Animales (verde), cámara mirándolos de lado.
        dibujar_grupo(animales, ACENTO_2)
        self.wait(1.8)

        # 3 - La cámara gira hacia las frutas y se dibujan (ámbar).
        self.move_camera(phi=25 * DEGREES, theta=20 * DEGREES, zoom=0.85, run_time=2)
        dibujar_grupo(frutas, ACENTO_3)
        # Frutas aparecidas → empezar a borrar uva: 5 s.
        self.wait(5)

        # 5 - Quedan solo perro, gato y manzana.
        conservar = {"perro", "gato", "manzana"}
        self.play(*[FadeOut(vectores[n]) for n in vectores if n not in conservar])
        # Borrar uva (seg 18) → empieza move_camera al ángulo perro-gato (seg 23).
        self.wait(4.0)

        # Cámara orientada a la normal del plano de dos vectores (verlos de frente).
        def vista_normal(ca, cb):
            o = np.array(ax.c2p(0, 0, 0))
            a = np.array(ax.c2p(*ca)) - o
            b = np.array(ax.c2p(*cb)) - o
            n = np.cross(a, b)
            nn = np.linalg.norm(n)
            if nn < 1e-8:
                return 65 * DEGREES, theta_animales
            n = n / nn
            if n[2] < 0:
                n = -n
            return np.arccos(np.clip(n[2], -1, 1)), np.arctan2(n[1], n[0])

        # 6 - Ángulo perro–gato (pequeño → muy similar).
        arco_pg, g_pg = arco_angulo_3d(ax, coords["perro"], coords["gato"],
                                       ACENTO_1, radio=1.0)
        phi_v, theta_v = vista_normal(coords["perro"], coords["gato"])
        self.move_camera(phi=phi_v, theta=theta_v + OFFSET_LADO,
                         frame_center=arco_pg.get_center(), zoom=1.8, run_time=1)
        self.play(Create(arco_pg))
        rotulo_pg = Text(f"ángulo ≈ {g_pg:.0f}° → muy similar",
                         font_size=22, color=ACENTO_1).to_edge(DOWN, buff=0.6)
        self.add_fixed_in_frame_mobjects(rotulo_pg)
        self.play(FadeIn(rotulo_pg))
        self.wait(1.0)

        # 7 - Ángulo perro–manzana (grande → muy distinto).
        self.play(FadeOut(arco_pg), FadeOut(rotulo_pg))
        arco_pm, g_pm = arco_angulo_3d(ax, coords["perro"], coords["manzana"],
                                       RESTA, radio=1.0)
        phi_v, theta_v = vista_normal(coords["perro"], coords["manzana"])
        self.move_camera(phi=phi_v, theta=theta_v + OFFSET_LADO,
                         frame_center=arco_pm.get_center(), zoom=1.2, run_time=2)
        self.play(Create(arco_pm))
        rotulo_pm = Text(f"ángulo ≈ {g_pm:.0f}° → muy distinto",
                         font_size=22, color=RESTA).to_edge(DOWN, buff=0.6)
        self.add_fixed_in_frame_mobjects(rotulo_pm)
        self.play(FadeIn(rotulo_pm))
        self.wait(1.5)

        # 8 - Cierre: texto + fórmula del coseno.
        self.play(*[FadeOut(m) for m in self.mobjects])
        titulo = Text("Esto es la similitud del coseno", font_size=30, color=TEXTO)
        formula = MathTex(r"\cos\theta = \frac{a\cdot b}{\|a\|\,\|b\|}",
                          color=ACENTO_1)
        cierre = VGroup(titulo, formula).arrange(DOWN, buff=0.6).move_to(ORIGIN)
        self.add_fixed_in_frame_mobjects(cierre)
        self.play(FadeIn(titulo), Write(formula))
        self.wait(4.5)
        self.play(FadeOut(cierre))
        self.wait(0.5)
