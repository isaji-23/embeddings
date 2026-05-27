# Escena 3 — QueEsEmbedding
# Render: manim -ql escenas/03_que_es_embedding.py QueEsEmbedding   (o: bash preview.sh 3)
from comun import *


class QueEsEmbedding(Scene):
    def construct(self):
        self.camera.background_color = FONDO
        np.random.seed(3)

        mascotas = ["tortuga", "conejo", "gato", "perro"]
        depred   = ["lobo", "tigre", "león", "elefante"]

        colores = {**{n: ACENTO_2 for n in mascotas}, **{n: ACENTO_3 for n in depred}}

        def emb_text(color, font_size=30):
            vals = np.random.uniform(-0.99, 0.99, 3)
            cuerpo = ", ".join(f"{v:.2f}" for v in vals)
            return Text(f"[{cuerpo}]", font_size=font_size, color=color)

        # ── Parte A: palabras en cajas, dos columnas, centro libre ──
        col_izq = VGroup(*[caja_etiquetada(n, ACENTO_2, w=2.0, h=0.7) for n in mascotas]).arrange(DOWN, buff=0.3)
        col_der = VGroup(*[caja_etiquetada(n, ACENTO_3, w=2.0, h=0.7) for n in depred]).arrange(DOWN, buff=0.3)
        col_izq.move_to(LEFT * 4.4)
        col_der.move_to(RIGHT * 4.4)

        cajas = {**dict(zip(mascotas, col_izq)), **dict(zip(depred, col_der))}

        self.play(LaggedStart(
            *[FadeIn(c, shift=RIGHT * 0.2) for c in col_izq],
            *[FadeIn(c, shift=LEFT * 0.2) for c in col_der],
            lag_ratio=0.15, run_time=1.8,
        ))
        self.wait(0.5)

        # ── La caja viaja al centro, se transforma en embedding (color del
        #    grupo) y vuelve a su sitio ya como embedding ──
        def a_embedding(nombre, rt_ida=0.7, rt_trans=0.6, rt_vuelta=0.7, espera=0.0):
            caja = cajas[nombre]
            destino = caja.get_center()
            self.play(caja.animate.move_to(ORIGIN).scale(1.3), run_time=rt_ida)
            nums = emb_text(colores[nombre]).move_to(ORIGIN)
            self.play(ReplacementTransform(caja, nums), run_time=rt_trans)
            if espera:
                self.wait(espera)
            self.play(nums.animate.move_to(destino).scale(16 / 30), run_time=rt_vuelta)
            cajas[nombre] = nums

        # primera, lenta y explicativa
        a_embedding("gato", espera=0.7)
        self.wait(0.3)

        # el resto, a velocidad alta
        for nombre in [n for n in cajas if n != "gato"]:
            a_embedding(nombre, rt_ida=0.22, rt_trans=0.18, rt_vuelta=0.22)
        self.wait(0.4)

        # ── Parte B ──
        # 1. cada embedding se encoge entero en su sitio y aparece su punto
        #    (evita la convergencia glifo-a-glifo de ReplacementTransform)
        dots = {}
        anims = []
        for nombre in ANIMALES_2D:
            color = colores[nombre]
            emb = cajas[nombre]
            dot = Dot(emb.get_center(), color=color, radius=0.08)
            dots[nombre] = dot
            anims.append(AnimationGroup(
                emb.animate.scale(0.01).set_opacity(0),
                FadeIn(dot, scale=0.4),
            ))
        self.play(LaggedStart(*anims, lag_ratio=0.12, run_time=2.0))
        self.remove(*cajas.values())
        self.wait(0.3)

        # 2. aparecen los ejes al fondo
        ax = ejes_2d([0, 6, 1], [0, 5, 1], 7, 5.5)
        ax.move_to(ORIGIN)
        lbl_x = Text("tamaño", font_size=20, color=TEXTO_SEC).next_to(ax.x_axis, DOWN, buff=0.15)
        lbl_y = Text("peligrosidad", font_size=20, color=TEXTO_SEC).next_to(ax.y_axis, LEFT, buff=0.1).rotate(PI / 2)
        self.play(Create(ax), Write(lbl_x), Write(lbl_y))

        # 3. cada punto se mueve a su posición en los ejes y aparece su etiqueta
        moves = []
        for nombre, (x, y) in ANIMALES_2D.items():
            color = colores[nombre]
            p = ax.c2p(x, y)
            lbl = Text(nombre, font_size=18, color=color).next_to(p, UP, buff=0.15)
            moves.append(AnimationGroup(
                dots[nombre].animate.move_to(p),
                FadeIn(lbl, shift=UP * 0.1),
            ))
        self.play(LaggedStart(*moves, lag_ratio=0.12, run_time=3.0))

        # ── Dos elipses tenues envolviendo cada cluster ──
        def elipse(nombres, color):
            pts = np.array([ax.c2p(*ANIMALES_2D[n]) for n in nombres])
            centro = pts.mean(axis=0)
            w = (pts[:, 0].max() - pts[:, 0].min()) + 1.3
            h = (pts[:, 1].max() - pts[:, 1].min()) + 1.3
            return Ellipse(width=w, height=h, color=color, fill_opacity=0.08, stroke_width=1.5).move_to(centro)

        elip_m = elipse(mascotas, ACENTO_2)
        elip_d = elipse(depred, ACENTO_3)
        self.play(FadeIn(elip_m), FadeIn(elip_d))

        # ── gato y perro muy juntos = muy similares ──
        gato_p  = ax.c2p(*ANIMALES_2D["gato"])
        perro_p = ax.c2p(*ANIMALES_2D["perro"])
        self.wait(0.6)
        self.play(
            Indicate(Dot(gato_p), scale_factor=2.5),
            Indicate(Dot(perro_p), scale_factor=2.5),
            run_time=1.5,
        )
        self.wait(2.0)

        # ── uncreate de todo y moraleja en el centro ──
        self.play(*[FadeOut(m) for m in self.mobjects])
        moraleja = Text("posición = significado", font_size=40, color=TEXTO).move_to(ORIGIN)
        self.play(Write(moraleja))
        self.wait(1.5)
        self.play(FadeOut(moraleja))
