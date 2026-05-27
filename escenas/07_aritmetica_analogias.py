# Escena 7 — AritmeticaAnalogias
# Render: manim -ql escenas/07_aritmetica_analogias.py AritmeticaAnalogias   (o: bash preview.sh 7)
from comun import *


class AritmeticaAnalogias(ThreeDScene):
    # Arranque: ángulo elevado, visto desde la izquierda (vectores apuntan al espectador).
    PHI0 = 60 * DEGREES
    THETA0 = -78 * DEGREES

    def construct(self):
        self.camera.background_color = FONDO
        self.set_camera_orientation(phi=self.PHI0, theta=self.THETA0, zoom=0.9)

        ax = ejes_3d()
        self.play(Create(ax))

        datos = coords_de(ANALOGIA_GENERO_3D)
        origen = ax.c2p(0, 0, 0)

        # --- 1. Embeddings mujer y hombre + vector relación E(hombre)-E(mujer) ---
        vec_mujer = vector_emb(ax, datos["mujer"], ACENTO_1)
        vec_hombre = vector_emb(ax, datos["hombre"], ACENTO_2)
        lbl_mujer = self._label3d("mujer", ax, datos["mujer"], ACENTO_1)
        lbl_hombre = self._label3d("hombre", ax, datos["hombre"], ACENTO_2)
        self.play(
            GrowFromPoint(vec_mujer, origen), GrowFromPoint(vec_hombre, origen),
            FadeIn(lbl_mujer), FadeIn(lbl_hombre),
        )
        self.wait(0.4)

        p_mujer = ax.c2p(*datos["mujer"])
        p_hombre = ax.c2p(*datos["hombre"])
        arr_rel = flecha_3d(p_mujer, p_hombre, RESTA)
        lbl_rel = self._label3d_punto(
            "E(hombre) − E(mujer)", (p_mujer + p_hombre) / 2, RESTA,
            font_size=18, offset=np.array([0.0, 0.0, 0.45]),
        )
        self.play(GrowFromPoint(arr_rel, p_mujer), FadeIn(lbl_rel))
        self.wait(0.6)

        # --- 2. Ligera rotación alrededor hacia la derecha; aparece madre y se copia el vector ---
        self.move_camera(phi=64 * DEGREES, theta=-55 * DEGREES, run_time=2.0)

        vec_madre = vector_emb(ax, datos["madre"], SESGO)
        lbl_madre = self._label3d("madre", ax, datos["madre"], SESGO)
        self.play(GrowFromPoint(vec_madre, origen), FadeIn(lbl_madre))
        self.wait(0.3)

        # Copia de la flecha relación: viaja desde la punta de mujer a la de madre.
        p_madre = ax.c2p(*datos["madre"])
        shift_vec = p_madre - p_mujer
        copia = VGroup(arr_rel, lbl_rel).copy()
        self.add(copia)
        self.play(copia.animate.shift(shift_vec), run_time=1.4)
        self.wait(0.3)

        # --- 3. padre aparece justo al final de la flecha copiada ---
        # padre = madre + (hombre - mujer)  → cae exacto en la punta de la copia.
        vec_padre = vector_emb(ax, datos["padre"], ACENTO_3, thickness=0.04)
        lbl_padre = self._label3d("padre", ax, datos["padre"], ACENTO_3)
        self.play(GrowFromPoint(vec_padre, origen), FadeIn(lbl_padre))
        self.wait(0.4)

        eq = Text(
            "E(madre) + E(hombre) − E(mujer) ≈ E(padre)",
            font_size=30, color=TEXTO,
            t2c={"madre": SESGO, "hombre": ACENTO_2, "mujer": ACENTO_1, "padre": ACENTO_3},
        ).to_edge(UP, buff=0.4)
        self.add_fixed_in_frame_mobjects(eq)
        self.play(FadeIn(eq))
        self.wait(1.0)

        # --- 4. Subtítulo ---
        sub = subtitulo("una relación = una dirección")
        self.add_fixed_in_frame_mobjects(sub)
        self.play(FadeIn(sub))
        self.wait(1.8)

        # --- 5. Desvanece ---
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
