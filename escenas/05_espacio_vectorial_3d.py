# Escena 5 — EspacioVectorial3D
# Render: manim -ql escenas/05_espacio_vectorial_3d.py EspacioVectorial3D   (o: bash preview.sh 5)
from comun import *


class EspacioVectorial3D(ThreeDScene):
    def construct(self):
        self.camera.background_color = FONDO

        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES, zoom=0.9)

        ax = ejes_3d()
        self.play(Create(ax))

        animales = ["perro", "gato", "lobo"]
        frutas = ["manzana", "plátano", "uva"]

        flechas = {}
        etiquetas = []
        for nombre, coords in ESPACIO_3D.items():
            color = ACENTO_2 if nombre in animales else ACENTO_3
            orig = ax.c2p(0, 0, 0)
            punta = ax.c2p(*coords)
            arr = flecha_3d(orig, punta, color)
            lbl = Text(nombre, font_size=20, color=color)
            lbl.move_to(punta + np.array([0.15, 0.15, 0.15]))
            flechas[nombre] = arr
            etiquetas.append(lbl)
            self.add_fixed_orientation_mobjects(lbl)
            self.play(Create(arr), run_time=0.5)
            self.add(lbl)

        hud = Text(
            "Visualización en 3D — los reales viven en ~768D",
            font_size=18,
            color=TEXTO_SEC,
        )
        hud.to_corner(UL)
        self.add_fixed_in_frame_mobjects(hud)
        self.add(hud)

        self.begin_ambient_camera_rotation(rate=0.10)
        self.wait(3)

        # Arco intra-cluster (perro–gato, ángulo pequeño)
        orig_np = np.array(ax.c2p(0, 0, 0))
        p_perro = np.array(ax.c2p(*ESPACIO_3D["perro"]))
        p_gato = np.array(ax.c2p(*ESPACIO_3D["gato"]))
        p_manzana = np.array(ax.c2p(*ESPACIO_3D["manzana"]))

        def vec_unit(a, b):
            v = b - a
            n = np.linalg.norm(v)
            return v / n if n > 1e-8 else v

        u_perro = vec_unit(orig_np, p_perro)
        u_gato = vec_unit(orig_np, p_gato)
        u_manzana = vec_unit(orig_np, p_manzana)

        angle_small = np.arccos(np.clip(np.dot(u_perro, u_gato), -1, 1))
        angle_large = np.arccos(np.clip(np.dot(u_perro, u_manzana), -1, 1))

        lbl_small = Text(
            f"ángulo ≈ {np.degrees(angle_small):.0f}° → muy similar",
            font_size=18,
            color=ACENTO_1,
        )
        lbl_small.to_corner(DR)
        self.add_fixed_in_frame_mobjects(lbl_small)
        self.play(FadeIn(lbl_small))
        self.wait(1.5)

        lbl_large = Text(
            f"ángulo ≈ {np.degrees(angle_large):.0f}° → muy distinto",
            font_size=18,
            color=RESTA,
        )
        lbl_large.next_to(lbl_small, UP, buff=0.2)
        self.add_fixed_in_frame_mobjects(lbl_large)
        self.play(FadeIn(lbl_large))
        self.wait(1.5)

        self.stop_ambient_camera_rotation()
        self.wait(1)
        self.play(
            *[FadeOut(m) for m in self.mobjects if m not in [hud, lbl_small, lbl_large]]
        )
        self.play(FadeOut(hud), FadeOut(lbl_small), FadeOut(lbl_large))
