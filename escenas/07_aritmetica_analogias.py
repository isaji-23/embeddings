# Escena 7 — AritmeticaAnalogias
# Render: manim -ql escenas/07_aritmetica_analogias.py AritmeticaAnalogias   (o: bash preview.sh 7)
from comun import *

CORAL = "#FF8A65"  # componente que se RESTA (coral, distinto del rojo de la relación)


class AritmeticaAnalogias(ThreeDScene):
    # Arranque: ángulo elevado, visto desde la izquierda (vectores apuntan al espectador).
    PHI0 = 60 * DEGREES
    THETA0 = -78 * DEGREES

    def construct(self):
        self.camera.background_color = FONDO
        self.set_camera_orientation(phi=self.PHI0, theta=self.THETA0, zoom=0.9)

        ax = ejes_3d()
        self.play(Create(ax), run_time=1.5)                 # t=1.5

        # ================================================================
        # BLOQUE GÉNERO :  madre + hombre − mujer ≈ padre
        # Timing objetivo: 7s todo presente · 10s +hombre · 12s −mujer
        #                  16s padre + ecuación · 33s transición a geo
        # ================================================================
        dg = coords_de(ANALOGIA_GENERO_3D)
        origen = ax.c2p(0, 0, 0)

        # --- 1. mujer, hombre y madre aparecen juntos ---
        vec_mujer = vector_emb(ax, dg["mujer"], ACENTO_1)
        vec_hombre = vector_emb(ax, dg["hombre"], ACENTO_2)
        vec_madre = vector_emb(ax, dg["madre"], SESGO)
        lbl_mujer = self._label3d("mujer", ax, dg["mujer"], ACENTO_1)
        lbl_hombre = self._label3d("hombre", ax, dg["hombre"], ACENTO_2)
        lbl_madre = self._label3d("madre", ax, dg["madre"], SESGO)
        self.play(
            GrowFromPoint(vec_mujer, origen), GrowFromPoint(vec_hombre, origen),
            GrowFromPoint(vec_madre, origen),
            FadeIn(lbl_mujer), FadeIn(lbl_hombre), FadeIn(lbl_madre),
            run_time=2.0,
        )                                                    # t=3.5

        # --- 2. flecha relación que une hombre y mujer ---
        p_mujer = ax.c2p(*dg["mujer"])
        p_hombre = ax.c2p(*dg["hombre"])
        arr_rel = flecha_3d(p_mujer, p_hombre, RESTA)
        lbl_rel = self._label3d_punto(
            "E(hombre) − E(mujer)", (p_mujer + p_hombre) / 2, RESTA,
            font_size=18, offset=np.array([0.0, 0.0, 0.45]),
        )
        self.play(GrowFromPoint(arr_rel, p_mujer), FadeIn(lbl_rel), run_time=1.5)  # t=5.0
        self.wait(2.0)                                       # t=7.0  ← todo presente

        # --- 3. LA OPERACIÓN — cadena desde la punta de «madre» ---
        # Puntos: madre  →(+hombre)→  intermedio  →(−mujer)→  padre
        p_madre = ax.c2p(*dg["madre"])
        c_int = dg["madre"] + dg["hombre"]          # madre + hombre
        p_int = ax.c2p(*c_int)
        p_padre = ax.c2p(*dg["padre"])              # = madre + hombre − mujer

        arr_add = self._comp(ax, dg["madre"], c_int, ACENTO_2)
        lbl_add = self._label3d_punto(
            "+ hombre", (p_madre + p_int) / 2, ACENTO_2,
            font_size=18, offset=np.array([0.0, 0.0, 0.35]),
        )
        arr_sub = self._comp(ax, c_int, dg["padre"], CORAL)
        lbl_sub = self._label3d_punto(
            "− mujer", (p_int + p_padre) / 2, CORAL,
            font_size=18, offset=np.array([0.0, 0.0, 0.35]),
        )
        self.wait(1.0)                                       # t=8.0
        self.play(GrowFromPoint(arr_add, p_madre), FadeIn(lbl_add), run_time=2.0)  # t=10.0  ← +hombre
        self.play(GrowFromPoint(arr_sub, p_int), FadeIn(lbl_sub), run_time=2.0)    # t=12.0  ← −mujer

        # Copia de la flecha relación: viaja de la punta de mujer a la de madre,
        # mostrando que +hombre −mujer = esa misma dirección (cae en «padre»).
        shift_vec = p_madre - p_mujer
        copia = VGroup(arr_rel.copy(), lbl_rel.copy())
        self.add(copia)
        self.play(copia.animate.shift(shift_vec), run_time=1.5)                    # t=13.5

        # La cadena cumplió su función: se desvanece.
        self.play(FadeOut(arr_add), FadeOut(lbl_add), FadeOut(arr_sub), FadeOut(lbl_sub), run_time=0.8)  # t=14.3

        # --- 4. padre + ecuación en la parte superior ---
        vec_padre = vector_emb(ax, dg["padre"], ACENTO_3, thickness=0.04)
        lbl_padre = self._label3d("padre", ax, dg["padre"], ACENTO_3)
        self.play(GrowFromPoint(vec_padre, origen), FadeIn(lbl_padre), run_time=1.2)  # t=15.5

        eq = Text(
            "E(madre) + E(hombre) − E(mujer) ≈ E(padre)",
            font_size=30, color=TEXTO,
            t2c={"madre": SESGO, "hombre": ACENTO_2, "mujer": ACENTO_1, "padre": ACENTO_3},
        ).to_edge(UP, buff=0.4)
        self.add_fixed_in_frame_mobjects(eq)
        self.play(FadeIn(eq), run_time=0.5)                  # t=16.0  ← padre + ecuación
        self.play(Indicate(lbl_padre, color=ACENTO_3), run_time=1.0)  # t=17.0

        # --- 5. Subtítulo y sostén del resultado ---
        sub = subtitulo("una relación = una dirección")
        self.add_fixed_in_frame_mobjects(sub)
        self.play(FadeIn(sub), run_time=1.0)                 # t=18.0
        self.wait(11.0)                                      # t=29.0

        # --- 6. Se desvanece el bloque género (se conservan los ejes) ---
        genero_mobs = VGroup(
            vec_mujer, vec_hombre, lbl_mujer, lbl_hombre,
            arr_rel, lbl_rel, vec_madre, lbl_madre, copia,
            vec_padre, lbl_padre,
        )
        self.play(FadeOut(genero_mobs), FadeOut(eq), FadeOut(sub), run_time=1.5)   # t=30.5

        # ================================================================
        # BLOQUE GEOGRÁFICO :  París + Italia − Francia ≈ Roma
        # Timing: 33s transición · 36s París listo · 36→38s operación
        #         39s Roma + ecuación · 43s desvanece todo
        # ================================================================
        self.move_camera(phi=62 * DEGREES, theta=-100 * DEGREES, run_time=2.5)     # t=33.0  ← transición
        dge = coords_de(ANALOGIA_GEO_3D)

        # --- 7. Francia e Italia + relación E(Italia)−E(Francia) ---
        vec_fra = vector_emb(ax, dge["Francia"], ACENTO_1)
        vec_ita = vector_emb(ax, dge["Italia"], ACENTO_2)
        lbl_fra = self._label3d("Francia", ax, dge["Francia"], ACENTO_1)
        lbl_ita = self._label3d("Italia", ax, dge["Italia"], ACENTO_2)
        self.play(
            GrowFromPoint(vec_fra, origen), GrowFromPoint(vec_ita, origen),
            FadeIn(lbl_fra), FadeIn(lbl_ita), run_time=1.2,
        )                                                    # t=34.2

        p_fra = ax.c2p(*dge["Francia"])
        p_ita = ax.c2p(*dge["Italia"])
        arr_rel2 = flecha_3d(p_fra, p_ita, RESTA)
        lbl_rel2 = self._label3d_punto(
            "E(Italia) − E(Francia)", (p_fra + p_ita) / 2, RESTA,
            font_size=18, offset=np.array([0.0, 0.0, 0.45]),
        )
        self.play(GrowFromPoint(arr_rel2, p_fra), FadeIn(lbl_rel2), run_time=1.0)  # t=35.2

        # --- 8. París + cadena +Italia −Francia ---
        vec_par = vector_emb(ax, dge["París"], SESGO)
        lbl_par = self._label3d("París", ax, dge["París"], SESGO)
        self.play(GrowFromPoint(vec_par, origen), FadeIn(lbl_par), run_time=0.8)   # t=36.0  ← París listo

        p_par = ax.c2p(*dge["París"])
        c_int2 = dge["París"] + dge["Italia"]       # París + Italia
        p_int2 = ax.c2p(*c_int2)
        p_roma = ax.c2p(*dge["Roma"])               # = París + Italia − Francia

        arr_add2 = self._comp(ax, dge["París"], c_int2, ACENTO_2)
        lbl_add2 = self._label3d_punto(
            "+ Italia", (p_par + p_int2) / 2, ACENTO_2,
            font_size=18, offset=np.array([0.0, 0.0, 0.35]),
        )
        arr_sub2 = self._comp(ax, c_int2, dge["Roma"], CORAL)
        lbl_sub2 = self._label3d_punto(
            "− Francia", (p_int2 + p_roma) / 2, CORAL,
            font_size=18, offset=np.array([0.0, 0.0, 0.35]),
        )
        self.play(GrowFromPoint(arr_add2, p_par), FadeIn(lbl_add2), run_time=1.0)  # t=37.0  ← +Italia
        self.play(GrowFromPoint(arr_sub2, p_int2), FadeIn(lbl_sub2), run_time=1.0) # t=38.0  ← −Francia

        # --- 9. Roma + ecuación; la cadena se desvanece a la vez ---
        vec_roma = vector_emb(ax, dge["Roma"], ACENTO_3, thickness=0.04)
        lbl_roma = self._label3d("Roma", ax, dge["Roma"], ACENTO_3)
        eq2 = Text(
            "E(París) + E(Italia) − E(Francia) ≈ E(Roma)",
            font_size=30, color=TEXTO,
            t2c={"París": SESGO, "Italia": ACENTO_2, "Francia": ACENTO_1, "Roma": ACENTO_3},
        ).to_edge(UP, buff=0.4)
        self.add_fixed_in_frame_mobjects(eq2)
        self.play(
            FadeOut(arr_add2), FadeOut(lbl_add2), FadeOut(arr_sub2), FadeOut(lbl_sub2),
            GrowFromPoint(vec_roma, origen), FadeIn(lbl_roma), FadeIn(eq2),
            run_time=1.0,
        )                                                    # t=39.0  ← Roma + ecuación
        self.play(Indicate(lbl_roma, color=ACENTO_3), run_time=0.8)  # t=39.8

        sub2 = subtitulo("la dirección «capital de» también es constante")
        self.add_fixed_in_frame_mobjects(sub2)
        self.play(FadeIn(sub2), run_time=0.7)                # t=40.5
        self.wait(1.5)                                       # t=42.0

        # --- 10. Desvanece todo ---
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)  # t=43.0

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

    def _comp(self, ax, c_desde, c_hasta, color, thickness=0.035):
        # Flecha de componente de la cadena (un sumando/resta), de punto a punto.
        return flecha_3d(ax.c2p(*c_desde), ax.c2p(*c_hasta), color, thickness=thickness)
