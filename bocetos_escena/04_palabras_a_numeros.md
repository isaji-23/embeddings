# Boceto — Escena 4: PalabrasANumeros

Idea central: enseñar el **mecanismo real**. El modelo no entiende; *cuenta*.
Recorre montañas de texto con una **ventana de contexto** y lleva la cuenta de
qué palabras aparecen cerca de cada palabra. Esas cuentas son los primeros
"números" de una palabra. Dos palabras con cuentas parecidas → vectores
parecidos → posiciones cercanas.

(Mecanismo real: matriz de co-ocurrencia / conteo en ventana. Es la base de
GloVe; word2vec lo aproxima prediciendo el contexto.)

---

## Textos de ejemplo (corpus que el modelo "lee")

Palabras objetivo: **perro** y **guardián**. Palabras de contexto que se
cuentan: vigila, noche, casa, avisa, entrada, protege, atento.

Los textos están escritos para que **cada co-ocurrencia de la tabla sea
trazable**: contando, por oración, qué palabra de contexto aparece junto a cada
objetivo, salen exactamente las cuentas de la sección 3. No son números
inventados; se pueden verificar leyendo.

### Texto 1 (perro)
> "Cada noche el perro vigila la entrada de la casa. Si oye un ruido extraño, el
> perro avisa y protege. Permanece atento hasta el amanecer."

Aporta a **perro**: noche, vigila, entrada, casa, avisa, protege, atento (×1 cada una).

### Texto 2 (guardián)
> "Cada noche el guardián vigila la casa. Ante cualquier ruido, el guardián
> avisa de inmediato, protege la zona y cuida la entrada. Se mantiene atento
> durante horas."

Aporta a **guardián**: noche, vigila, casa, avisa, protege, entrada, atento (×1 cada una).

### Texto 3 (mezcla, suma una segunda pasada)
> "De noche, el perro vigila la casa y avisa; junto a la entrada nadie pasa. El
> guardián también vigila la casa de noche y avisa ante el ruido."

Aporta a **perro**: noche, vigila, casa, avisa, entrada (×1).
Aporta a **guardián**: noche, vigila, casa, avisa (×1).

---

## Animación

### 1 — Scroll del corpus
- Los tres textos aparecen apilados en una columna alta (más alta que el frame), cada texto con una separación del siguiente.
- La cámara/columna hace **scroll vertical** lento, como si el modelo leyera. Una vez se hayan mostrado varias palabras objetivo la animación se acelera
- Texto en TEXTO, fondo FONDO.

### 2 — Conteo
- Un **recuadro** (ACENTO_2) del ancho de ~5 palabras se desliza sobre el texto
  mientras hace scroll.
- Al centrar una palabra objetivo (perro / guardián), esta se ilumina
  (ACENTO_1) y las vecinas dentro de la ventana parpadean.

### 3 — Contadores
- A un lado, una **tabla de conteo vertical**: las palabras de contexto van en
  **filas** y las palabras objetivo (perro / guardián) en **columnas**. El
  contador crece hacia abajo, alineado con el scroll del texto.

  ```
            perro  guardián
  vigila      2       2
  noche       2       2
  casa        2       2
  avisa       2       2
  entrada     2       1
  protege     1       1
  atento      1       1
  ```

- Cada vez que la ventana captura una co-ocurrencia, el número correspondiente
  **sube** (animación de incremento, contador "tick").
- Tras recorrer los tres textos, las dos filas quedan con cuentas casi idénticas
  (solo difieren en `entrada`: 2 vs 1).

### 4 — De cuentas a vector
- Cada fila de la tabla se "comprime" en un vector corto:
  - perro    → [2, 2, 2, 2, 2, 1, 1]
  - guardián → [2, 2, 2, 2, 1, 1, 1]
- Se resalta que **los dos vectores son casi iguales** (difieren en una sola
  componente).

### 5 — Al mapa
- Los dos vectores se convierten en dos puntos ("perro", "guardián").
- Como las cuentas son parecidas → los puntos caen **cerca** y se unen con una
  línea corta (reaprovecha la animación de puntos+línea anterior).
- Esto debe mostrarse en unos ejes 2d

### 6 — Rótulo y cierre
- Rótulo: "el modelo no entiende; cuenta con quién apareces".
- Sub-rótulo opcional: "misma compañía → misma posición".
- Se desvanece todo.

---

## Notas de implementación

- El scroll puede ser `self.play(grupo_texto.animate.shift(UP * h), run_time=…)`
  o mover la cámara (`MovingCameraScene`).
- La ventana es un `Rectangle` que sigue un `ValueTracker` sobre el eje Y.
- Los contadores: `DecimalNumber`/`Integer` con `add_updater` o
  `ChangeDecimalToValue`.
- Las cuentas salen de contar co-ocurrencias en los 3 textos (ventana =
  oración). Son verificables, no inventadas; respetar la tabla de la sección 3.
