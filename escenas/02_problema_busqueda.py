# Escena 2 — ProblemaBusqueda
# Render: manim -ql escenas/02_problema_busqueda.py ProblemaBusqueda   (o: bash preview.sh 2)
from comun import *


class ProblemaBusqueda(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        # ── Caja de búsqueda: se escribe la query letra a letra con cursor ──
        box = RoundedRectangle(
            corner_radius=0.14, width=6.0, height=1.2,
            color=EJES, stroke_width=2,
            fill_color="#161B22", fill_opacity=1,
        ).move_to(ORIGIN)
        self.play(FadeIn(box, scale=0.95), run_time=0.5)

        full = Text("felino doméstico", font_size=38, color=RESTA)
        full.move_to(box.get_left(), aligned_edge=LEFT).shift(RIGHT * 0.4)
        for g in full:
            g.set_opacity(0)

        cursor = Rectangle(
            width=0.05, height=0.5,
            color=TEXTO, fill_color=TEXTO, fill_opacity=1, stroke_width=0,
        )
        cursor.move_to(full.get_left()).set_y(box.get_y())

        n = len(full)  # nº de glifos reales (el espacio no es glifo)
        self.add(full, cursor)

        # tipeo letra a letra; cursor sigue el borde derecho real del texto visible
        idx = ValueTracker(0)

        def type_updater(_):
            k = max(0, min(n, int(idx.get_value() + 1e-6)))
            for gi, gly in enumerate(full):
                gly.set_opacity(1 if gi < k else 0)
            x = VGroup(*full[:k]).get_right()[0] + 0.06 if k > 0 else full.get_left()[0]
            cursor.move_to([x, box.get_y(), 0])

        full.add_updater(type_updater)
        self.play(idx.animate.set_value(n), run_time=2.0, rate_func=linear)
        full.remove_updater(type_updater)

        # el cursor desaparece antes de mover la caja a la esquina sup-izq
        self.play(FadeOut(cursor), run_time=0.3)
        caja = VGroup(box, full)
        self.play(caja.animate.scale(0.55).to_corner(UL, buff=0.6), run_time=0.8)
        self.wait(0.5)

        # [BEAT] aparece la etiqueta «Documentos» y la lista de docs
        docs_lbl = Text("Documentos en la base de datos:", font_size=24, color=TEXTO_SEC)
        docs_lbl.next_to(caja, DOWN, buff=0.7).align_to(caja, LEFT)
        self.play(Write(docs_lbl))

        docs_txts = ["gato negro", "perro labrador", "tigre salvaje"]
        doc_boxes = VGroup()
        for d in docs_txts:
            txt = Text(d, font_size=28, color=TEXTO)
            rect = SurroundingRectangle(txt, corner_radius=0.15, color=ACENTO_1, fill_opacity=0.08, buff=0.2)
            doc_boxes.add(VGroup(rect, txt))
        doc_boxes.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        doc_boxes.next_to(docs_lbl, DOWN, buff=0.4).align_to(docs_lbl, LEFT)

        for caja_doc in doc_boxes:
            self.play(FadeIn(caja_doc, shift=RIGHT * 0.2), run_time=0.4)
        self.wait(2.5)

        # [BEAT] cada doc se centra antes de tacharse; el gato es el relevante
        # búsqueda carácter a carácter: resaltar cada letra del campo de búsqueda;
        # opcionalmente barre EN PARALELO otro texto (p.ej. el doc relevante)
        def barrido(lag, run_time=2.0, extra=None):
            campo = LaggedStart(
                *[Indicate(g, color=ACENTO_3, scale_factor=1.5) for g in full],
                lag_ratio=lag,
            )
            if extra is not None:
                doc = LaggedStart(
                    *[Indicate(g, color=ACENTO_3, scale_factor=1.5) for g in extra],
                    lag_ratio=lag,
                )
                self.play(campo, doc, run_time=run_time)   # a la vez, misma duración
            else:
                self.play(campo, run_time=run_time)

        # doc relevante (gato): nota 6 s + ventana de 8 s (barrido→tachado→vuelta)
        def tachar_relevante(caja_doc):
            rect = caja_doc[0]
            orig = caja_doc.get_center()
            self.play(caja_doc.animate.move_to(ORIGIN).scale(1.3))
            nota = Text("← justo lo que buscas", font_size=24, color=ACENTO_2)
            nota.next_to(caja_doc, RIGHT, buff=0.3)
            self.play(rect.animate.set_color(ACENTO_2), FadeIn(nota, shift=LEFT * 0.2))
            self.wait(6.0)    # muestra «justo lo que buscas» ~6 s antes del barrido
            # ── 8 s desde aquí: barrido (campo + gato a la vez) → tachado → vuelta ──
            barrido(lag=0.4, run_time=5.3, extra=caja_doc[1])
            self.wait(0.5)
            strike = Line(rect.get_left(), rect.get_right(), color=RESTA, stroke_width=5)
            strike.set_y(caja_doc.get_center()[1])
            self.play(rect.animate.set_color(RESTA), Create(strike), FadeOut(nota), run_time=0.6)
            self.wait(0.6)
            self.play(VGroup(caja_doc, strike).animate.scale(1 / 1.3).move_to(orig), run_time=1.0)

        # docs no relevantes (perro, tigre): ciclo rápido, ~1.75 s cada uno
        def tachar(caja_doc):
            rect = caja_doc[0]
            orig = caja_doc.get_center()
            self.play(caja_doc.animate.move_to(ORIGIN).scale(1.3), run_time=0.4)
            barrido(lag=0.08, run_time=0.4)
            strike = Line(rect.get_left(), rect.get_right(), color=RESTA, stroke_width=5)
            strike.set_y(caja_doc.get_center()[1])
            self.play(rect.animate.set_color(RESTA), Create(strike), run_time=0.4)
            self.wait(0.15)
            self.play(VGroup(caja_doc, strike).animate.scale(1 / 1.3).move_to(orig), run_time=0.4)

        tachar_relevante(doc_boxes[0])
        # ── 6 s: perro + tigre + «0 coincidencias» ──
        for caja_doc in doc_boxes[1:]:
            tachar(caja_doc)

        # [BEAT] aparece «0 coincidencias»
        cero = Text("0 coincidencias", font_size=32, color=RESTA)
        cero.next_to(doc_boxes, DOWN, buff=0.6)
        self.play(Write(cero), run_time=0.6)
        self.wait(1.9)

        # [BEAT] desaparece todo y aparece la moraleja en el centro — ~7 s
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
        moraleja = VGroup(
            Text("Comparamos caracteres", font_size=34, color=RESTA),
            Text("cuando queremos comparar significado.", font_size=34, color=ACENTO_2),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(Write(moraleja), run_time=1.5)
        self.wait(3.0)
        self.play(FadeOut(moraleja), run_time=1.5)
