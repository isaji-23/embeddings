"""
Vídeo: Embeddings y Búsqueda Semántica
Manim CE 0.20.1
Render todas: manim -pql escenas.py Hook ProblemaLiteral TextoAVector EspacioSemantico3D BusquedaSemantica3D PipelineRAG Outro
"""

from manim import *
import numpy as np


# ---------- Paleta ---------- #
C_BG = "#0d1117"
C_FG = "#e6edf3"
C_ACC = "#58a6ff"
C_OK = "#3fb950"
C_WARN = "#f78166"
C_HI = "#d2a8ff"


config.background_color = C_BG


# =========================================================
# Escena 1 — Hook
# =========================================================
class Hook(Scene):
    def construct(self):
        q = Text("¿Cómo sabe una máquina", font_size=42, color=C_FG)
        q2 = Text("que «coche» y «automóvil»", font_size=42, color=C_FG)
        q3 = Text("significan lo mismo?", font_size=42, color=C_FG)
        group = VGroup(q, q2, q3).arrange(DOWN, buff=0.35).move_to(ORIGIN)

        for line in group:
            self.play(FadeIn(line, shift=UP * 0.3), run_time=0.6)
        self.wait(1.2)

        w1 = Text("coche", font_size=56, color=C_ACC)
        w2 = Text("automóvil", font_size=56, color=C_ACC)
        box1 = SurroundingRectangle(
            w1, color=C_ACC, buff=0.35, corner_radius=0.15,
            stroke_width=3, fill_opacity=0.08, fill_color=C_ACC,
        )
        box2 = SurroundingRectangle(
            w2, color=C_ACC, buff=0.35, corner_radius=0.15,
            stroke_width=3, fill_opacity=0.08, fill_color=C_ACC,
        )
        card1 = VGroup(box1, w1)
        card2 = VGroup(box2, w2)
        pair = VGroup(card1, card2).arrange(RIGHT, buff=2.5).move_to(ORIGIN)

        self.play(FadeOut(group))
        self.play(
            LaggedStart(
                AnimationGroup(Create(box1), Write(w1), lag_ratio=0.2),
                AnimationGroup(Create(box2), Write(w2), lag_ratio=0.2),
                lag_ratio=0.3,
            )
        )

        link = DashedLine(box1.get_right(), box2.get_left(), color=C_HI, stroke_width=4)
        self.play(Create(link))
        self.play(Indicate(link, color=C_HI, scale_factor=1.0))
        self.wait(0.5)

        answer = Text("Embeddings.", font_size=64, color=C_OK, weight=BOLD)
        self.play(
            FadeOut(pair), FadeOut(link),
            FadeIn(answer, scale=1.2),
        )
        self.wait(1.5)
        self.play(FadeOut(answer))


# =========================================================
# Escena 2 — Problema búsqueda literal
# =========================================================
class ProblemaLiteral(Scene):
    def construct(self):
        query_lbl = Text("Query:", font_size=28, color=C_FG)
        query = Text("\"felino doméstico\"", font_size=36, color=C_WARN)
        qrow = VGroup(query_lbl, query).arrange(RIGHT, buff=0.4).to_edge(UP, buff=1)
        self.play(FadeIn(qrow))
        self.wait(0.5)

        docs_lbl = Text("Documentos en BD:", font_size=24, color=C_FG)
        docs_lbl.next_to(qrow, DOWN, buff=0.8).to_edge(LEFT, buff=1)
        self.play(Write(docs_lbl))

        docs_text = ["gato negro", "perro labrador", "tigre salvaje"]
        doc_mobs = VGroup(*[
            Text(f"• {d}", font_size=30, color=C_FG) for d in docs_text
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        doc_mobs.next_to(docs_lbl, DOWN, buff=0.4).align_to(docs_lbl, LEFT)

        for d in doc_mobs:
            self.play(FadeIn(d, shift=RIGHT * 0.2), run_time=0.4)

        self.wait(0.5)

        # Búsqueda literal de "felino" o "doméstico"
        for d in doc_mobs:
            cross = Cross(d, color=C_WARN, stroke_width=4).scale(0.6)
            self.play(Create(cross), run_time=0.4)

        result = Text("0 coincidencias", font_size=36, color=C_WARN)
        result.to_edge(DOWN, buff=1.2)
        self.play(Write(result))
        self.wait(1.2)

        moral = Text(
            "Necesitamos significado, no caracteres.",
            font_size=32, color=C_OK,
        )
        self.play(FadeOut(result))
        self.play(Write(moral))
        self.wait(1.5)
        self.play(*[FadeOut(m) for m in self.mobjects])


# =========================================================
# Escena 3 — Texto → Vector
# =========================================================
class TextoAVector(Scene):
    def construct(self):
        # Modelo caja
        model = RoundedRectangle(
            width=4, height=1.6, corner_radius=0.15,
            color=C_ACC, fill_opacity=0.15, fill_color=C_ACC,
        )
        mlbl = Text("Modelo de\nEmbedding", font_size=22, color=C_FG, line_spacing=0.8)
        mlbl.move_to(model.get_center())
        model_group = VGroup(model, mlbl).move_to(ORIGIN)
        self.play(Create(model), Write(mlbl))

        phrases = [
            "El gato duerme",
            "Mi felino descansa",
            "El motor ruge",
        ]
        colors = [C_OK, C_OK, C_WARN]

        for i, (txt, col) in enumerate(zip(phrases, colors)):
            phrase = Text(f"\"{txt}\"", font_size=26, color=col)
            phrase.next_to(model, LEFT, buff=1.5)

            # vector ejemplo (5 dims visibles)
            vals = np.round(np.random.uniform(-1, 1, 5), 2)
            vec_str = [[f"{v:+.2f}" for v in vals]]
            vec = Matrix(vec_str, h_buff=1.0, bracket_h_buff=0.15)
            vec.scale(0.55).set_color(col)
            vec.next_to(model, RIGHT, buff=1.5)

            arrow_in = Arrow(
                phrase.get_right(), model.get_left(),
                buff=0.15, color=C_FG, stroke_width=3,
            )
            arrow_out = Arrow(
                model.get_right(), vec.get_left(),
                buff=0.15, color=C_FG, stroke_width=3,
            )

            self.play(FadeIn(phrase, shift=RIGHT * 0.3), run_time=0.5)
            self.play(GrowArrow(arrow_in), run_time=0.4)
            self.play(GrowArrow(arrow_out), FadeIn(vec, shift=RIGHT * 0.3), run_time=0.5)
            self.wait(0.6)

            if i < len(phrases) - 1:
                self.play(
                    FadeOut(phrase), FadeOut(vec),
                    FadeOut(arrow_in), FadeOut(arrow_out),
                    run_time=0.4,
                )
            else:
                last_vec = vec
                last_phrase = phrase
                last_ain = arrow_in
                last_aout = arrow_out

        # Anotación dimensión
        dim_lbl = Text("Vector ∈ ℝⁿ   (n = 384, 768, 1536…)",
                       font_size=24, color=C_HI)
        dim_lbl.to_edge(DOWN, buff=1)
        self.play(Write(dim_lbl))
        self.wait(2)

        self.play(*[FadeOut(m) for m in self.mobjects])


# =========================================================
# Escena 4 — Espacio semántico 3D
# =========================================================
class EspacioSemantico3D(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES, zoom=0.9)

        axes = ThreeDAxes(
            x_range=[-4, 4, 1], y_range=[-4, 4, 1], z_range=[-3, 3, 1],
            x_length=8, y_length=8, z_length=6,
            axis_config={"color": GRAY_B, "stroke_width": 2},
        )
        x_lbl = axes.get_x_axis_label(MathTex("d_1").scale(0.7))
        y_lbl = axes.get_y_axis_label(MathTex("d_2").scale(0.7))
        z_lbl = axes.get_z_axis_label(MathTex("d_3").scale(0.7))

        self.play(Create(axes), run_time=1.5)
        self.play(Write(x_lbl), Write(y_lbl), Write(z_lbl))

        # Clusters: tecnología / naturaleza / comida
        clusters = {
            "tech": {
                "color": C_ACC,
                "points": [
                    ("IA",      (2.5,  2.2,  1.5)),
                    ("Robot",   (2.8,  1.7,  1.2)),
                    ("Algoritmo", (2.2, 2.5, 1.8)),
                ],
            },
            "nat": {
                "color": C_OK,
                "points": [
                    ("Árbol",   (-2.5, -1.8,  1.0)),
                    ("Bosque",  (-2.8, -2.2,  0.7)),
                    ("Río",     (-2.0, -2.5,  1.3)),
                ],
            },
            "food": {
                "color": C_WARN,
                "points": [
                    ("Pizza",   (1.5, -2.5, -1.5)),
                    ("Pasta",   (2.0, -2.2, -1.2)),
                    ("Pan",     (1.2, -2.8, -1.8)),
                ],
            },
        }

        all_dots = []
        all_labels = []

        # Animación rotación cámara fondo
        self.begin_ambient_camera_rotation(rate=0.12)

        for key, c in clusters.items():
            for name, (x, y, z) in c["points"]:
                p = axes.c2p(x, y, z)
                dot = Dot3D(point=p, color=c["color"], radius=0.1)
                lbl = Text(name, font_size=20, color=c["color"])
                lbl.move_to(p)
                # mantener etiqueta orientada cámara
                self.add_fixed_orientation_mobjects(lbl)
                lbl.shift(UP * 0.3)

                self.play(FadeIn(dot, scale=0.5), Write(lbl), run_time=0.4)
                all_dots.append(dot)
                all_labels.append(lbl)

        self.wait(1)

        # Envolver clusters con esferas translúcidas
        cluster_centers_radii = []
        for key, c in clusters.items():
            pts = np.array([axes.c2p(x, y, z) for _, (x, y, z) in c["points"]])
            center = pts.mean(axis=0)
            radius = np.max(np.linalg.norm(pts - center, axis=1)) + 0.4
            sphere = Sphere(radius=radius, resolution=(20, 20))
            sphere.move_to(center)
            sphere.set_color(c["color"])
            sphere.set_opacity(0.12)
            cluster_centers_radii.append(sphere)

        self.play(*[FadeIn(s) for s in cluster_centers_radii], run_time=1.5)
        self.wait(3)

        # Nota proyección
        self.stop_ambient_camera_rotation()
        note = Text(
            "Visualización en 3D — los embeddings reales viven en ~768D",
            font_size=22, color=C_HI,
        )
        note.to_corner(DL)
        self.add_fixed_in_frame_mobjects(note)
        self.play(Write(note))
        self.wait(2.5)

        self.play(
            *[FadeOut(s) for s in cluster_centers_radii],
            *[FadeOut(d) for d in all_dots],
            *[FadeOut(l) for l in all_labels],
            FadeOut(axes), FadeOut(x_lbl), FadeOut(y_lbl), FadeOut(z_lbl),
            FadeOut(note),
        )


# =========================================================
# Escena 5 — Búsqueda semántica 3D (coseno)
# =========================================================
class BusquedaSemantica3D(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-50 * DEGREES, zoom=0.95)

        axes = ThreeDAxes(
            x_range=[0, 4, 1], y_range=[0, 4, 1], z_range=[0, 4, 1],
            x_length=6, y_length=6, z_length=5,
            axis_config={"color": GRAY_B, "stroke_width": 2},
        )
        self.play(Create(axes), run_time=1.2)

        origin = axes.c2p(0, 0, 0)

        docs = [
            ("Doc A: Machine Learning",  (3.0, 2.5, 2.2), C_ACC),
            ("Doc B: Cocina italiana",   (1.0, 3.5, 0.8), C_WARN),
            ("Doc C: Deep Learning",     (2.8, 2.2, 2.6), C_ACC),
            ("Doc D: Jardinería",        (0.8, 1.2, 3.5), C_OK),
        ]

        doc_arrows = []
        doc_labels = []
        for name, pt, col in docs:
            target = axes.c2p(*pt)
            arr = Arrow3D(start=origin, end=target, color=col, thickness=0.02)
            lbl = Text(name, font_size=18, color=col)
            lbl.move_to(target)
            self.add_fixed_orientation_mobjects(lbl)
            lbl.shift(UP * 0.3)
            self.play(Create(arr), Write(lbl), run_time=0.5)
            doc_arrows.append((arr, np.array(pt)))
            doc_labels.append(lbl)

        self.wait(0.5)

        # Query
        q_pt = (2.6, 2.4, 2.4)
        q_target = axes.c2p(*q_pt)
        q_arrow = Arrow3D(start=origin, end=q_target, color=C_HI, thickness=0.03)
        q_lbl = Text("Query: 'redes neuronales'", font_size=20, color=C_HI, weight=BOLD)
        q_lbl.move_to(q_target)
        self.add_fixed_orientation_mobjects(q_lbl)
        q_lbl.shift(UP * 0.4)

        self.play(Create(q_arrow), Write(q_lbl), run_time=0.8)
        self.wait(0.5)

        # Fórmula coseno en HUD
        formula = MathTex(
            r"\cos(\theta) = \frac{\vec{q}\cdot\vec{d}}{\|\vec{q}\|\,\|\vec{d}\|}",
            color=C_FG,
        ).scale(0.7)
        formula.to_corner(UL)
        self.add_fixed_in_frame_mobjects(formula)
        self.play(Write(formula))

        # Calcular cos y rankear
        q_vec = np.array(q_pt)
        sims = []
        for (arr, pt) in doc_arrows:
            cos = np.dot(q_vec, pt) / (np.linalg.norm(q_vec) * np.linalg.norm(pt))
            sims.append(cos)

        # Resaltar mejor match
        best_idx = int(np.argmax(sims))
        # atenuar otros
        anims = []
        for i, (arr, _) in enumerate(doc_arrows):
            if i != best_idx:
                anims.append(arr.animate.set_opacity(0.25))
                anims.append(doc_labels[i].animate.set_opacity(0.3))
        self.play(*anims, run_time=1)

        winner_arrow = doc_arrows[best_idx][0]
        self.play(Indicate(winner_arrow, color=C_HI, scale_factor=1.05), run_time=1)

        # Ranking HUD
        rank_lines = []
        order = np.argsort(sims)[::-1]
        title = Text("Ranking por similitud:", font_size=22, color=C_FG)
        title.to_corner(UR).shift(DOWN * 0.1 + LEFT * 0.2)
        self.add_fixed_in_frame_mobjects(title)
        self.play(Write(title))

        for rank, idx in enumerate(order):
            name = docs[idx][0].split(":")[0]
            line = Text(
                f"{rank+1}. {name}   cos = {sims[idx]:.3f}",
                font_size=18,
                color=C_OK if rank == 0 else C_FG,
            )
            line.next_to(title, DOWN, buff=0.2 + rank * 0.35).align_to(title, LEFT)
            self.add_fixed_in_frame_mobjects(line)
            self.play(FadeIn(line, shift=LEFT * 0.2), run_time=0.4)
            rank_lines.append(line)

        self.wait(2.5)
        self.play(
            *[FadeOut(m) for m in self.mobjects],
        )


# =========================================================
# Escena 6 — Pipeline RAG
# =========================================================
class PipelineRAG(Scene):
    def construct(self):
        title = Text("Aplicación real: RAG", font_size=36, color=C_HI)
        title.to_edge(UP, buff=0.6)
        self.play(Write(title))

        # 5 cajas en cadena
        steps = [
            ("Pregunta",       C_FG),
            ("Embedding",      C_ACC),
            ("Vector DB",      C_HI),
            ("Top-K docs",     C_OK),
            ("LLM",            C_WARN),
        ]

        boxes = VGroup()
        for name, col in steps:
            box = RoundedRectangle(
                width=2.0, height=1.0, corner_radius=0.12,
                color=col, fill_opacity=0.15, fill_color=col,
            )
            lbl = Text(name, font_size=20, color=C_FG)
            lbl.move_to(box.get_center())
            boxes.add(VGroup(box, lbl))

        boxes.arrange(RIGHT, buff=0.5).move_to(ORIGIN)

        arrows = VGroup()
        for i in range(len(boxes) - 1):
            a = Arrow(
                boxes[i].get_right(), boxes[i + 1].get_left(),
                buff=0.1, color=C_FG, stroke_width=3,
            )
            arrows.add(a)

        # Animar paso a paso
        for i, b in enumerate(boxes):
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.45)
            if i < len(arrows):
                self.play(GrowArrow(arrows[i]), run_time=0.3)

        self.wait(0.8)

        # Ejemplo concreto debajo
        ex_q = Text("\"¿Política de vacaciones?\"", font_size=22, color=C_FG)
        ex_q.next_to(boxes, DOWN, buff=1.2).align_to(boxes[0], LEFT)
        self.play(Write(ex_q))

        # Pulso recorriendo pipeline
        pulse = Dot(color=C_HI, radius=0.15)
        pulse.move_to(ex_q.get_top())
        self.play(pulse.animate.move_to(boxes[0].get_bottom()), run_time=0.5)

        for i in range(len(boxes)):
            self.play(
                Flash(boxes[i][0], color=boxes[i][0].get_color(), flash_radius=0.6),
                run_time=0.4,
            )
            if i < len(boxes) - 1:
                self.play(
                    pulse.animate.move_to(boxes[i + 1].get_center()),
                    run_time=0.35,
                )

        ex_a = Text(
            "\"22 días al año, según el manual HR.\"",
            font_size=22, color=C_OK,
        )
        ex_a.next_to(boxes, DOWN, buff=1.2).align_to(boxes[-1], RIGHT)

        self.play(pulse.animate.move_to(ex_a.get_top()), run_time=0.4)
        self.play(FadeOut(pulse), Write(ex_a))
        self.wait(2.5)

        self.play(*[FadeOut(m) for m in self.mobjects])


# =========================================================
# Escena 7 — Outro
# =========================================================
class Outro(Scene):
    def construct(self):
        title = Text("Tres ideas que recordar", font_size=40, color=C_HI)
        title.to_edge(UP, buff=1)
        self.play(Write(title))

        ideas = [
            ("1.", "Texto → vector numérico",     C_ACC),
            ("2.", "Proximidad = significado",    C_OK),
            ("3.", "cos(θ) = búsqueda semántica", C_WARN),
        ]

        rows = VGroup()
        for num, txt, col in ideas:
            n = Text(num, font_size=36, color=col, weight=BOLD)
            t = Text(txt, font_size=32, color=C_FG)
            row = VGroup(n, t).arrange(RIGHT, buff=0.5)
            rows.add(row)

        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(ORIGIN)

        for row in rows:
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.7)

        self.wait(1.5)

        cta = Text(
            "Prueba: pip install sentence-transformers",
            font_size=26, color=C_HI,
        )
        cta.to_edge(DOWN, buff=1)
        self.play(Write(cta))
        self.wait(2.5)

        self.play(*[FadeOut(m) for m in self.mobjects])
