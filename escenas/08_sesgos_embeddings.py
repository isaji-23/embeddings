# Escena 8 — SesgosEmbeddings
# Render: manim -ql escenas/08_sesgos_embeddings.py SesgosEmbeddings   (o: bash preview.sh 8)
from comun import *


class SesgosEmbeddings(ThreeDScene):
    def construct(self):
        self.camera.background_color = FONDO
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES, zoom=0.85)

        ax = ejes_3d()
        self.play(Create(ax))

        datos = SESGO_3D

        # Embeddings como vectores desde el origen, etiqueta separada en la punta.
        # mujer/hombre tenues (solo definen la dirección género); los oficios resaltan.
        colores = {
            "mujer": TEXTO_SEC, "hombre": TEXTO_SEC,
            "enfermera": ACENTO_1, "médico": ACENTO_2, "enfermero": ACENTO_3,
        }
        for nombre, col in colores.items():
            vec = vector_emb(ax, datos[nombre], col)
            lbl = etiqueta_3d(self, nombre, ax.c2p(*datos[nombre]), col,
                              offset=offset_radial(ax, datos[nombre]))
            self.play(Create(vec), FadeIn(lbl), run_time=0.3)

        mujer_c  = np.array(datos["mujer"])
        hombre_c = np.array(datos["hombre"])

        # Dirección de género (magenta) entre mujer y hombre.
        arr_genero = flecha_3d(ax.c2p(*mujer_c), ax.c2p(*hombre_c), SESGO)
        lbl_g = etiqueta_3d(self, "dirección género",
                            (ax.c2p(*mujer_c) + ax.c2p(*hombre_c)) / 2, SESGO, font_size=18)
        self.play(Create(arr_genero), FadeIn(lbl_g))
        self.wait(0.5)

        # Aplicar la dirección género a «enfermera» → aterriza en «médico» (el sesgo).
        enf_c    = np.array(datos["enfermera"])
        delta_g  = ax.c2p(*hombre_c) - ax.c2p(*mujer_c)
        p_enf    = ax.c2p(*enf_c)
        arr_sesgo = flecha_3d(p_enf, p_enf + delta_g, SESGO)
        self.play(Create(arr_sesgo))

        lbl_medico = etiqueta_3d(self, "médico ← aterriza aquí",
                                 ax.c2p(*datos["médico"]), SESGO, font_size=18)
        self.play(Indicate(Dot3D(ax.c2p(*datos["médico"]), color=SESGO), scale_factor=2.0),
                  FadeIn(lbl_medico))

        # Señalar «enfermero» (lo esperado, apartado de la línea de sesgo).
        p_enfermero = ax.c2p(*datos["enfermero"])
        lbl_esperado = etiqueta_3d(self, "enfermero (esperado)", p_enfermero, TEXTO_SEC, font_size=16)
        self.play(Indicate(Dot3D(p_enfermero, color=ACENTO_3), scale_factor=2.0),
                  FadeIn(lbl_esperado))

        sub = subtitulo("el modelo hereda los sesgos del texto con que aprendió")
        self.add_fixed_in_frame_mobjects(sub)
        self.play(FadeIn(sub))
        self.wait(2.0)
        self.play(*[FadeOut(m) for m in self.mobjects])
