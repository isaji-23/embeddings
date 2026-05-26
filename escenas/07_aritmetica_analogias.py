# Escena 7 — AritmeticaAnalogias
# Render: manim -ql escenas/07_aritmetica_analogias.py AritmeticaAnalogias   (o: bash preview.sh 7)
from comun import *


class AritmeticaAnalogias(Scene):
    def construct(self):
        self.camera.background_color = FONDO
        self._bloque_genero()
        self._bloque_geo()

    def _plot_puntos(self, ax, datos, color=ACENTO_1):
        grupo = VGroup()
        for nombre, (x, y) in datos.items():
            p = ax.c2p(x, y)
            dot = Dot(p, color=color, radius=0.08)
            lbl = Text(nombre, font_size=18, color=color).next_to(p, UP, buff=0.12)
            grupo.add(dot, lbl)
        return grupo

    def _bloque_genero(self):
        ax = ejes_2d([-3.5, 1.5, 1], [-2.5, 3.5, 1], 6, 6)
        ax.move_to(ORIGIN)
        self.play(Create(ax))

        datos = coords_de(ANALOGIA_GENERO_2D)
        puntos = self._plot_puntos(ax, ANALOGIA_GENERO_2D)
        self.play(FadeIn(puntos))
        self.wait(0.5)

        # Cadena vectorial: madre − mujer + hombre
        madre_p  = ax.c2p(*ANALOGIA_GENERO_2D["madre"])
        mujer_p  = ax.c2p(*ANALOGIA_GENERO_2D["mujer"])
        hombre_p = ax.c2p(*ANALOGIA_GENERO_2D["hombre"])
        padre_p  = ax.c2p(*ANALOGIA_GENERO_2D["padre"])

        # −mujer: desde madre en dirección opuesta a mujer (es decir, +masculino)
        delta_mujer  = madre_p - mujer_p      # esto sería +mujer desde origen; -mujer = negarlo
        # Queremos mostrar: partimos de madre, le restamos mujer
        # Vector resta: desde madre en dirección (madre - mujer) = (0, 2.0) en lógica, pero aquí en coords pantalla
        # mujer - madre = (-2,-1.5) - (-2,0.5) = (0,-2) → resta(-mujer) nos mueve (0,+2)
        # Verificar: madre + (hombre - mujer) = (-2,0.5) + (2,0) = (0,0.5) = padre ✓

        v_menos_mujer = ax.c2p(0, 2, 0) - ax.c2p(0, 0, 0)   # dirección +y en pantalla (resta −mujer = +2 en y)
        v_mas_hombre  = ax.c2p(2, 0, 0) - ax.c2p(0, 0, 0)    # dirección +x en pantalla

        # Pero en nuestro sistema: madre − mujer + hombre
        # madre = (-2, 0.5), mujer = (-2,-1.5) → madre - mujer = (0, 2.0)
        # luego + hombre = (0,-1.5) → total = (0, 0.5) = padre
        # En coords pantalla: desde madre_p, añadir la diferencia
        p1 = madre_p
        p2 = p1 + (ax.c2p(-2+0, 0.5+2, 0) - ax.c2p(-2, 0.5, 0))   # = ax.c2p(-2,2.5) - ax.c2p(-2,0.5) → (0,2) en pantalla
        p3 = p2 + (ax.c2p(0+2, 0.5, 0) - ax.c2p(0, 0.5, 0))        # = +2 en x pantalla

        # Simplificar: calcular directamente
        origen_ax = ax.c2p(0, 0, 0)
        madre_c  = np.array(ANALOGIA_GENERO_2D["madre"])
        mujer_c  = np.array(ANALOGIA_GENERO_2D["mujer"])
        hombre_c = np.array(ANALOGIA_GENERO_2D["hombre"])

        p_start = ax.c2p(*madre_c)
        delta_resta = ax.c2p(*(madre_c - mujer_c)) - origen_ax   # vector -mujer en pantalla
        delta_suma  = ax.c2p(*hombre_c) - origen_ax               # vector hombre en pantalla
        p_mid = p_start + delta_resta
        p_end = p_mid + delta_suma

        arr_resta = flecha_2d(p_start, p_mid, RESTA)
        arr_suma  = flecha_2d(p_mid,   p_end, ACENTO_2)

        lbl_resta = Text("−mujer", font_size=18, color=RESTA).next_to(arr_resta, LEFT, buff=0.1)
        lbl_suma  = Text("+hombre", font_size=18, color=ACENTO_2).next_to(arr_suma, DOWN, buff=0.1)

        self.play(GrowArrow(arr_resta), Write(lbl_resta))
        self.play(GrowArrow(arr_suma),  Write(lbl_suma))

        circ_res = DashedVMobject(
            Circle(radius=0.2, color=ACENTO_1, stroke_width=2).move_to(p_end),
            num_dashes=12,
        )
        self.play(Create(circ_res))
        lbl_res = Text("≈ padre", font_size=20, color=ACENTO_2).next_to(p_end, RIGHT, buff=0.15)
        self.play(Indicate(puntos[6]), Write(lbl_res))   # padre es el 4to punto (índice 6 = dot)
        self.wait(1.5)

        # Flechas paralelas de género
        flechas_par = VGroup()
        for fem, masc in [("mujer","hombre"), ("madre","padre"), ("reina","rey")]:
            pf = ax.c2p(*ANALOGIA_GENERO_2D[fem])
            pm = ax.c2p(*ANALOGIA_GENERO_2D[masc])
            flechas_par.add(flecha_2d(pf, pm, ACENTO_1, stroke_width=2))
        self.play(*[GrowArrow(f) for f in flechas_par], run_time=0.8)

        sub = subtitulo("una relación = una dirección")
        self.play(FadeIn(sub))
        self.wait(1.5)
        self.play(*[FadeOut(m) for m in self.mobjects])

    def _bloque_geo(self):
        ax = ejes_2d([-3, 4.5, 1], [-0.5, 4.5, 1], 7, 5)
        ax.move_to(ORIGIN)
        self.play(Create(ax))

        puntos = self._plot_puntos(ax, ANALOGIA_GEO_2D)
        self.play(FadeIn(puntos))
        self.wait(0.5)

        # París − Francia + Italia ≈ Roma
        origen_ax = ax.c2p(0, 0, 0)
        paris_c   = np.array(ANALOGIA_GEO_2D["París"])
        francia_c = np.array(ANALOGIA_GEO_2D["Francia"])
        italia_c  = np.array(ANALOGIA_GEO_2D["Italia"])

        p_start     = ax.c2p(*paris_c)
        delta_resta = ax.c2p(*(paris_c - francia_c)) - origen_ax
        delta_suma  = ax.c2p(*italia_c) - origen_ax
        p_mid = p_start + delta_resta
        p_end = p_mid + delta_suma

        arr_resta = flecha_2d(p_start, p_mid, RESTA)
        arr_suma  = flecha_2d(p_mid,   p_end, ACENTO_2)
        lbl_resta = Text("−Francia", font_size=18, color=RESTA).next_to(arr_resta, LEFT, buff=0.1)
        lbl_suma  = Text("+Italia",  font_size=18, color=ACENTO_2).next_to(arr_suma, DOWN, buff=0.1)

        self.play(GrowArrow(arr_resta), Write(lbl_resta))
        self.play(GrowArrow(arr_suma),  Write(lbl_suma))

        circ_res = Circle(radius=0.2, color=ACENTO_1, stroke_width=2).move_to(p_end)
        self.play(Create(circ_res))
        lbl_res = Text("≈ Roma", font_size=20, color=ACENTO_2).next_to(p_end, RIGHT, buff=0.15)
        self.play(Write(lbl_res))
        self.wait(1.5)

        # Flechas país→capital
        flechas_cap = VGroup()
        for pais, cap in [("Francia","París"), ("Italia","Roma"), ("España","Madrid")]:
            pp = ax.c2p(*ANALOGIA_GEO_2D[pais])
            pc = ax.c2p(*ANALOGIA_GEO_2D[cap])
            flechas_cap.add(flecha_2d(pp, pc, ACENTO_1, stroke_width=2))
        self.play(*[GrowArrow(f) for f in flechas_cap], run_time=0.8)

        sub = subtitulo("la dirección \"capital de\" es constante")
        self.play(FadeIn(sub))
        self.wait(1.5)
        self.play(*[FadeOut(m) for m in self.mobjects])
