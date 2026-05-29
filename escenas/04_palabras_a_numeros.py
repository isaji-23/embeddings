# Escena 4 — PalabrasANumeros
# Render: manim -ql escenas/04_palabras_a_numeros.py PalabrasANumeros   (o: bash preview.sh 4)
# Mecanismo real: ventana de contexto recorre el corpus contando co-ocurrencias.
# Cuentas parecidas → vectores parecidos → puntos cercanos. (Base de GloVe.)
from comun import *

_PUNT = ",.;:()\"'¡!¿?"


def _norm(palabra):
    return palabra.lower().strip(_PUNT)


class PalabrasANumeros(Scene):
    def construct(self):
        self.camera.background_color = FONDO

        targets = {"perro", "guardián"}
        cols = ["vigila", "noche", "casa", "avisa", "entrada", "protege", "atento"]

        # ── Corpus: cada línea pertenece a UN objetivo activo. Toda vecina de la
        #    línea suma a ese objetivo (conteo guionizado → tabla = boceto). ─────
        corpus = [
            ("Cada noche el perro vigila la entrada de la casa.",   "perro"),
            ("Si oye un ruido extraño, el perro avisa y protege.",  "perro"),
            ("Permanece atento hasta el amanecer.",                 "perro"),
            ("Cada noche el guardián vigila la casa.",              "guardián"),
            ("Ante cualquier ruido, el guardián avisa de inmediato,", "guardián"),
            ("protege la zona y cuida la entrada.",                 "guardián"),
            ("Se mantiene atento durante horas.",                   "guardián"),
            ("De noche, el perro vigila la casa y avisa;",          "perro"),
            ("junto a la entrada nadie pasa.",                      "perro"),
            ("El guardián también vigila la casa de noche",         "guardián"),
            ("y avisa ante el ruido.",                              "guardián"),
        ]

        # Cada palabra es su propio Text (sin slicing de glifos). El evento apunta
        # al mobject de la palabra → el resaltado nunca cae en el sitio erróneo.
        FS = 26
        # Profundidad del descendente del font (bottom de 'l' vs 'g' en un mismo
        # Text). Sirve para alinear todas las palabras por su LÍNEA BASE.
        _ref = Text("lg", font_size=FS)
        _desc = _ref[0].get_bottom()[1] - _ref[1].get_bottom()[1]
        _DESC = set("gjpqy,;()")   # caracteres que descienden bajo la línea base

        lineas = VGroup()
        eventos_por_linea = []   # por línea: lista de (mob, tipo, objetivo, vecina)
        for texto, objetivo in corpus:
            palabras = VGroup()
            eventos = []
            for tok in texto.split(" "):
                w = Text(tok, font_size=FS, color=TEXTO)
                palabras.add(w)
                n = _norm(tok)
                if n in targets:
                    eventos.append((w, "target", n, None))
                elif n in cols:
                    eventos.append((w, "count", objetivo, n))
            palabras.arrange(RIGHT, buff=0.16)
            # Alinear por línea base: bottom a 0 si no tiene descendente, a -_desc si sí.
            for w, tok in zip(palabras, texto.split(" ")):
                objetivo_bottom = -_desc if any(c in _DESC for c in tok) else 0.0
                w.shift(UP * (objetivo_bottom - w.get_bottom()[1]))
            lineas.add(palabras)
            eventos_por_linea.append(eventos)

        lineas.arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        if lineas.width > 6.8:
            lineas.scale(6.8 / lineas.width)
        lineas.to_edge(LEFT, buff=0.5)

        # ── Ventana de lectura: cubre toda la línea, tamaño FIJO, quieta en y=0.
        #    Las líneas hacen scroll por debajo. ──────────────────────────────
        ventana = Rectangle(
            width=lineas.width + 0.35, height=lineas[0].height + 0.3,
            color=ACENTO_2, stroke_width=2,
            fill_color=ACENTO_2, fill_opacity=0.08,
        ).move_to([lineas.get_x(), 0, 0])

        # primera línea arranca en la banda (y=0)
        lineas.shift(UP * (0 - lineas[0].get_y()))

        # ── Tabla de conteo VERTICAL (vecinas en filas, objetivos en columnas) ─
        x_lbl, x_perro, x_guard = 0.0, 2.4, 3.8
        y_top, row_h = 1.9, 0.5

        h_perro = Text("perro", font_size=20, color=ACENTO_1).move_to([x_perro, y_top, 0])
        h_guard = Text("guardián", font_size=20, color=ACENTO_1).move_to([x_guard, y_top, 0])

        celdas = {"perro": [], "guardián": []}
        etiquetas_fila = VGroup()
        grupo_celdas = VGroup()
        for i, c in enumerate(cols):
            y = y_top - 0.55 - i * row_h
            lbl = Text(c, font_size=18, color=ACENTO_3).move_to([x_lbl, y, 0], aligned_edge=LEFT)
            etiquetas_fila.add(lbl)
            cp = Integer(0, font_size=20, color=TEXTO).move_to([x_perro, y, 0])
            cg = Integer(0, font_size=20, color=TEXTO).move_to([x_guard, y, 0])
            celdas["perro"].append(cp)
            celdas["guardián"].append(cg)
            grupo_celdas.add(cp, cg)

        tabla = VGroup(h_perro, h_guard, etiquetas_fila, grupo_celdas)
        tabla.to_edge(RIGHT, buff=0.6).set_y(0)
        titulo_tabla = Text("conteo de co-ocurrencias", font_size=18, color=TEXTO_SEC)
        titulo_tabla.next_to(tabla, UP, buff=0.35)

        # ── Arranque + pregunta gancho (10,5 s) ─────────────────────────────
        self.wait(0.5)
        pregunta = Text("¿De dónde salen esos números?", font_size=34, color=ACENTO_1)
        self.play(FadeIn(pregunta), run_time=0.8)
        self.wait(8.9)
        self.play(FadeOut(pregunta), run_time=0.8)   # 0.8+8.9+0.8 = 10.5

        # ── Aparecen columna de textos y tabla de cuentas ───────────────────
        self.play(FadeIn(titulo_tabla), FadeIn(tabla))
        self.play(FadeIn(lineas, shift=UP * 0.2), Create(ventana))

        # ── Recorrido: 1ª línea = 9 s; el resto, 7 s EN TOTAL (repartidos por
        #    igual). Cada presupuesto se divide entre scroll y eventos.
        _resto = len(lineas) - 1
        DUR_LINEA = [9.0] + [7.0 / _resto] * _resto
        for li, linea in enumerate(lineas):
            budget = DUR_LINEA[li]
            n = len(eventos_por_linea[li])

            dy = 0 - linea.get_y()
            if abs(dy) > 1e-3:
                scroll_t = min(0.9, budget * 0.12)
                self.play(lineas.animate.shift(UP * dy), run_time=scroll_t)
                budget -= scroll_t

            slot = budget / n            # tiempo por evento
            anim_t = min(slot, 0.7)      # indicar rápido; el resto, lectura
            for mob, tipo, objetivo, vecina in eventos_por_linea[li]:
                color = ACENTO_1 if tipo == "target" else ACENTO_3
                anims = [Indicate(mob, color=color, scale_factor=1.4)]
                if tipo == "count":
                    celda = celdas[objetivo][cols.index(vecina)]
                    anims.append(ChangeDecimalToValue(celda, celda.get_value() + 1))
                self.play(*anims, run_time=anim_t)
                mob.set_color(color)   # queda acentuada tras el indicate
                if slot - anim_t > 1e-3:
                    self.wait(slot - anim_t)

        # Verificación: la tabla debe rematar en el boceto.
        esperado = {"perro": [2, 2, 2, 2, 2, 1, 1], "guardián": [2, 2, 2, 2, 1, 1, 1]}
        for obj in ("perro", "guardián"):
            got = [int(c.get_value()) for c in celdas[obj]]
            assert got == esperado[obj], f"{obj}: {got} != {esperado[obj]}"

        # ── Limpieza breve antes de pasar a vectores ────────────────────────
        self.play(FadeOut(lineas), FadeOut(ventana), run_time=0.5)
        # Quitar andamiaje de la tabla; quedan cabeceras y celdas.
        self.play(FadeOut(titulo_tabla), FadeOut(etiquetas_fila), run_time=0.4)

        # Layout horizontal objetivo: cada columna → fila de celdas, apiladas y centradas.
        filas_obj = {}
        for obj in ("perro", "guardián"):
            filas_obj[obj] = VGroup(
                *[c.copy() for c in celdas[obj]]
            ).arrange(RIGHT, buff=0.45)
        filas_obj["perro"].move_to([0, 0.6, 0])
        filas_obj["guardián"].next_to(filas_obj["perro"], DOWN, buff=0.7)
        filas_obj["guardián"].match_x(filas_obj["perro"])

        # ── Mover a vectores → frase → desvanecer (7,5 s en total) ──────────
        # Animar reacomodo: celdas a su sitio + cabecera como etiqueta izquierda.
        anims = []
        for obj, header in (("perro", h_perro), ("guardián", h_guard)):
            for celda, destino in zip(celdas[obj], filas_obj[obj]):
                anims.append(celda.animate.move_to(destino.get_center()))
            anims.append(header.animate.next_to(filas_obj[obj], LEFT, buff=0.4))
        self.play(*anims, run_time=1.3)

        # Corchetes que flanquean cada fila para leerla como vector.
        brackets = VGroup()
        for obj in ("perro", "guardián"):
            fila_viva = VGroup(*celdas[obj])
            lb = Text("[", font_size=30, color=ACENTO_1).next_to(fila_viva, LEFT, buff=0.18)
            rb = Text("]", font_size=30, color=ACENTO_1).next_to(fila_viva, RIGHT, buff=0.18)
            brackets.add(lb, rb)
        self.play(FadeIn(brackets), run_time=0.5)

        frase = Text("casi los mismos números → casi la misma posición",
                     font_size=22, color=TEXTO_SEC)
        frase.next_to(filas_obj["guardián"], DOWN, buff=0.6)
        self.play(Write(frase), run_time=1.2)
        self.wait(3.3)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.2)  # 1.3+0.5+1.2+3.3+1.2 = 7.5

        # ── Al mapa (ejes 2D): puntos + línea, todo desaparece (3 s) ────────
        ax = ejes_2d(x_range=[0, 6, 1], y_range=[0, 5, 1], x_len=8, y_len=5.5)
        ax.move_to(ORIGIN)
        self.play(Create(ax.x_axis), Create(ax.y_axis), run_time=0.6)

        p_perro = punto_etiquetado("perro", ax.c2p(2.8, 3.0), ACENTO_1)
        p_guard = punto_etiquetado("guardián", ax.c2p(3.3, 2.5), ACENTO_1,
                                   desplazamiento=DOWN * 0.3)
        self.play(FadeIn(p_perro), FadeIn(p_guard), run_time=0.5)

        linea_c = Line(p_perro[0].get_center(), p_guard[0].get_center(),
                       color=ACENTO_1, stroke_width=2)
        self.play(Create(linea_c), run_time=0.6)
        self.wait(0.5)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)  # 0.6+0.5+0.6+0.5+0.8 = 3.0

        # ── Dos frases finales: aparecen, se mantienen, desaparecen (9 s) ───
        rotulo = Text("El modelo no entiende, solo cuenta con quién aparece",
                      font_size=24, color=TEXTO_SEC)
        sub = Text("Misma compañía, misma posición", font_size=20, color=TEXTO_SEC)
        sub.next_to(rotulo, UP, buff=0.35)
        VGroup(rotulo, sub).move_to(ORIGIN)
        self.play(Write(rotulo), run_time=1.2)
        self.play(FadeIn(sub), run_time=0.8)
        self.wait(5.8)
        self.play(FadeOut(rotulo), FadeOut(sub), run_time=1.2)  # 1.2+0.8+5.8+1.2 = 9.0

        self.wait(0.5)   # cola final
