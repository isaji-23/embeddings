# Escena 8 — SesgosEmbeddings
# Render: manim -ql escenas/08_sesgos_embeddings.py SesgosEmbeddings   (o: bash preview.sh 8)
from comun import *


class SesgosEmbeddings(ThreeDScene):
    # Arranque: ángulo elevado, visto desde la izquierda (vectores apuntan al espectador).
    PHI0 = 62 * DEGREES
    THETA0 = -70 * DEGREES

    def construct(self):
        self.camera.background_color = FONDO
        self.set_camera_orientation(phi=self.PHI0, theta=self.THETA0, zoom=0.9)

        ax = ejes_3d()
        self.play(Create(ax), run_time=1.5)

        datos = coords_de(SESGO_3D)
        origen = ax.c2p(0, 0, 0)

        # --- 1. Dirección de género: mujer y hombre tenues + flecha magenta ---
        vec_mujer = vector_emb(ax, datos["mujer"], TEXTO_SEC)
        vec_hombre = vector_emb(ax, datos["hombre"], TEXTO_SEC)
        lbl_mujer = self._label3d("mujer", ax, datos["mujer"], TEXTO_SEC)
        lbl_hombre = self._label3d("hombre", ax, datos["hombre"], TEXTO_SEC)
        self.play(
            GrowFromPoint(vec_mujer, origen), GrowFromPoint(vec_hombre, origen),
            FadeIn(lbl_mujer), FadeIn(lbl_hombre),
            run_time=1.0,
        )

        p_mujer = ax.c2p(*datos["mujer"])
        p_hombre = ax.c2p(*datos["hombre"])
        arr_genero = flecha_3d(p_mujer, p_hombre, SESGO)
        lbl_g = self._label3d_punto(
            "dirección género", (p_mujer + p_hombre) / 2, SESGO,
            font_size=18, offset=np.array([0.0, 0.0, 0.4]),
        )
        self.play(GrowFromPoint(arr_genero, p_mujer), FadeIn(lbl_g), run_time=1.0)

        # --- 2. Reencuadre sobre «enfermera» ---
        self.move_camera(phi=64 * DEGREES, theta=-50 * DEGREES, run_time=1.5)

        vec_enf = vector_emb(ax, datos["enfermera"], ACENTO_1)
        lbl_enf = self._label3d("enfermera", ax, datos["enfermera"], ACENTO_1)
        self.play(GrowFromPoint(vec_enf, origen), FadeIn(lbl_enf), run_time=1.5)
        # Mujer, hombre y enfermera presentes en el segundo ~8.5.
        self.wait(2.0)

        # --- 3. La misma dirección género desde «enfermera» aterriza en «médico» ---
        delta_g = p_hombre - p_mujer
        p_enf = ax.c2p(*datos["enfermera"])
        p_medico = ax.c2p(*datos["médico"])
        arr_sesgo = flecha_3d(p_enf, p_enf + delta_g, SESGO)
        lbl_sesgo = self._label3d_punto(
            "+ dirección género", p_enf + delta_g / 2, SESGO,
            font_size=16, offset=np.array([0.0, 0.0, 0.35]),
        )
        self.play(GrowFromPoint(arr_sesgo, p_enf), FadeIn(lbl_sesgo), run_time=2.0)

        lbl_medico = self._label3d_punto(
            "médico ← aterriza aquí", p_medico, SESGO,
            font_size=18, offset=np.array([0.0, 0.0, 0.4]),
        )
        self.play(
            Indicate(Dot3D(p_medico, color=SESGO), scale_factor=2.2),
            FadeIn(lbl_medico),
            run_time=1.0,
        )

        # --- 4. «enfermero», lo esperado, apartado de la línea de sesgo ---
        # Flecha enfermera→médico ya presente en el segundo ~13.
        self.move_camera(phi=66 * DEGREES, theta=-38 * DEGREES, run_time=1.5)

        p_enfermero = ax.c2p(*datos["enfermero"])
        lbl_esperado = self._label3d_punto(
            "enfermero (esperado)", p_enfermero, ACENTO_3,
            font_size=16, offset=np.array([0.0, 0.0, 0.4]),
        )
        # «enfermero» aparece en el segundo ~14 (1 s después de la flecha).
        self.play(
            Indicate(Dot3D(p_enfermero, color=ACENTO_3), scale_factor=2.2),
            FadeIn(lbl_esperado),
            run_time=1.0,
        )

        # --- 5. Ecuación fija + subtítulo de cierre ---
        eq = Text(
            "E(enfermera) + dirección género → E(médico)",
            font_size=28, color=TEXTO,
            t2c={"enfermera": ACENTO_1, "género": SESGO, "médico": SESGO},
        ).to_edge(UP, buff=0.4)
        self.add_fixed_in_frame_mobjects(eq)
        self.play(FadeIn(eq), run_time=1.0)

        sub = subtitulo("el modelo hereda los sesgos del texto con que aprendió")
        self.add_fixed_in_frame_mobjects(sub)
        self.play(FadeIn(sub), run_time=1.0)
        # Todo se mantiene hasta el segundo 27.
        self.wait(11.0)

        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------
    # Etiquetas que VIVEN en el espacio 3D (no billboard hacia el usuario).
    # Se orientan al plano vertical que mira al azimut inicial de la cámara.
    # ------------------------------------------------------------------
    def _orientar(self, m):
        m.rotate(90 * DEGREES, axis=RIGHT)               # tumba el texto en vertical
        m.rotate(self.THETA0 + 90 * DEGREES, axis=OUT)   # lo gira a mirar a la cámara
        return m

    def _label3d(self, texto, ax, coords, color, font_size=22):
        punto = ax.c2p(*coords)
        lbl = Text(texto, font_size=font_size, color=color)
        self._orientar(lbl)
        lbl.move_to(punto + offset_radial(ax, coords))
        return lbl

    def _label3d_punto(self, texto, punto, color, font_size=20, offset=np.zeros(3)):
        lbl = Text(texto, font_size=font_size, color=color)
        self._orientar(lbl)
        lbl.move_to(punto + offset)
        return lbl
