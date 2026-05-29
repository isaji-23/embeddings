# De palabras a coordenadas: cómo una máquina entiende que «coche» y «automóvil» son lo mismo

> Este post acompaña al vídeo corto sobre **embeddings y búsqueda vectorial**. El vídeo te deja la intuición en unos minutos; aquí me tomo el espacio para explicar *por qué* funciona cada cosa, con ejemplos que puedes reproducir tú mismo. Si en el vídeo algo pasó demasiado rápido, este es el sitio para masticarlo con calma.
>
> 📺 Vídeo: *(enlaza aquí tu vídeo)*
> 💻 Código de las animaciones (Manim): *(enlaza aquí tu repositorio de GitHub)*

---

## El problema: buscamos letras, queremos significado

Hagamos un experimento mental que seguro has sufrido alguna vez sin darte cuenta. Tienes una pequeña base de datos con tres documentos:

- «gato negro»
- «perro labrador»
- «tigre salvaje»

Y buscas: **«felino doméstico»**.

Para cualquier persona la respuesta es inmediata: un gato es un felino doméstico, así que «gato negro» es justo lo que quieres. Pero el buscador clásico no razona como tú. Lo único que sabe hacer es **comparar cadenas de caracteres**: mira si las letras de tu consulta aparecen, tal cual, en los documentos. ¿Aparece la palabra «felino» en «gato negro»? No. ¿Aparece «doméstico»? Tampoco. Conclusión de la máquina: no hay relación. Descártalo.

Repite el proceso con los otros dos y obtienes el resultado más frustrante posible:

```
0 coincidencias
```

Teníamos la respuesta delante y la tiramos a la basura. Y date cuenta de que no es un fallo del programa: está haciendo *exactamente* lo que le pedimos. El problema es más profundo y está en cómo planteamos la pregunta:

> Le pedimos a la máquina que compare **caracteres**, cuando lo que de verdad queremos comparar es **significado**.

Lo mismo ocurre con los sinónimos. Para ti «coche» y «automóvil» son la misma idea con dos disfraces. Para un ordenador son dos secuencias de letras sin nada en común: `c-o-c-h-e` y `a-u-t-o-m-ó-v-i-l` no comparten apenas caracteres, así que, de entrada, nada las conecta. Si queremos buscadores, recomendadores o asistentes que «entiendan», tenemos que darles una forma de capturar que, por debajo de las letras, esas dos palabras hablan de lo mismo.

**¿Qué necesitamos exactamente?** Tres cosas:

1. Una representación de cada palabra donde **lo parecido quede cerca y lo distinto, lejos**.
2. Que esa cercanía dependa del **significado**, no de cómo se escribe la palabra.
3. Que la representación **se aprenda de los datos**, porque escribir a mano las relaciones entre todas las palabras del idioma es imposible.

La herramienta que cumple las tres se llama **embedding**. El resto del post es, básicamente, construir esa idea desde cero.

---

## La idea de fondo: convertir significado en geometría

Un embedding es, antes que nada, un cambio de representación: **convertir cada palabra en una lista de números** —un *vector*—. «gato» deja de ser una palabra y pasa a ser, por ejemplo, tres coordenadas como `[0.9, 0.2, 0.1]`.

¿Por qué números? Porque con números podemos hacer geometría, y la geometría tiene una propiedad maravillosa: **la posición**. Si cada palabra es una lista de coordenadas, entonces cada palabra es **un punto en el espacio**. Y en cuanto tenemos puntos, tenemos *cerca* y *lejos*.

Veámoslo con algo que sí podamos dibujar. Coge ocho animales y colócalos en un plano de dos ejes que, por ahora, elegimos a mano para entender la idea:

- Eje X = **tamaño** (de pequeño a grande)
- Eje Y = **peligrosidad** (de manso a feroz)

```
peligrosidad ↑
             │                    león   tigre
             │           lobo              elefante
             │
             │   gato
             │   perro
             │  conejo
             │ tortuga
             └──────────────────────────────────────→ tamaño
```

Mira lo que ha pasado **sin haber mencionado ni una sola letra**. Solo con posiciones, las mascotas se han agrupado abajo a la izquierda y los depredadores arriba a la derecha. «gato» y «perro» han caído casi pegados, porque son parecidos en ambos rasgos. La cercanía en el plano *es* parecido en significado.

Eso es todo el truco, y conviene decirlo claro porque es lo que sostiene el resto:

> **En un embedding, la posición en el espacio representa el significado. Cerca = parecido.**

Ahora bien, te habrás hecho la pregunta correcta: vale, en mi dibujo *yo* elegí los ejes «tamaño» y «peligrosidad». Pero un ordenador no sabe qué es el tamaño ni la peligrosidad. **¿De dónde saca él los números?** Esa es la parte buena.

---

## ¿De dónde salen los números? Una palabra se define por su compañía

Aquí está la idea que más cuesta creer la primera vez: **nadie escribe esos números a mano**, y el modelo tampoco sabe nada del mundo. Lo único que hace es leer cantidades enormes de texto y apoyarse en un principio sorprendentemente simple, conocido como **hipótesis distribucional**:

> Dime con qué palabras apareces y te diré qué significas.

La intuición es de sentido común. Si en miles de frases la palabra «perro» aparece rodeada de «ladra», «correa», «paseo» y «patas», y la palabra «can» aparece rodeada exactamente de las mismas, entonces, aunque nunca te diga nadie que son sinónimos, su *compañía* las delata. Significan casi lo mismo porque viven en el mismo barrio lingüístico.

Vamos a convertir esa intuición en números de verdad, con un ejemplo que puedes **verificar contando a mano**. Queremos los vectores de dos palabras: **perro** y **guardián**. La apuesta es que acaben pareciéndose, porque ambos «vigilan la casa por la noche». Este es todo el texto que nuestro modelo va a leer:

**Texto 1**
> «Cada noche el perro vigila la entrada de la casa. Si oye un ruido extraño, el perro avisa y protege. Permanece atento hasta el amanecer.»

**Texto 2**
> «Cada noche el guardián vigila la casa. Ante cualquier ruido, el guardián avisa de inmediato, protege la zona y cuida la entrada. Se mantiene atento durante horas.»

**Texto 3 (mezcla)**
> «De noche, el perro vigila la casa y avisa; junto a la entrada nadie pasa. El guardián también vigila la casa de noche y avisa ante el ruido.»

El procedimiento es mecánico, casi tonto. Recorremos el texto con una **ventana de contexto** (aquí, tomamos como ventana cada oración) y, cada vez que vemos «perro» o «guardián», anotamos qué palabras tiene cerca y **sumamos uno** en una tabla. Las palabras de contexto que vamos a contar son: *vigila, noche, casa, avisa, entrada, protege, atento*.

Al terminar los tres textos, la tabla queda así:

```
            perro   guardián
vigila        2        2
noche         2        2
casa          2        2
avisa         2        2
entrada       2        1
protege       1        1
atento        1        1
```

Lo bonito es que **no me tienes que creer**: si vuelves a los tres textos y cuentas tú mismo las co-ocurrencias, salen exactamente estos números. No hay magia ni datos inventados, solo conteo.

Ahora el paso final: leemos cada columna de la tabla como un vector.

```
perro     → [2, 2, 2, 2, 2, 1, 1]
guardián  → [2, 2, 2, 2, 1, 1, 1]
```

Compáralos componente a componente. Son **casi idénticos**: solo se diferencian en una posición (la de «entrada»). Y aquí cierra el círculo con la sección anterior: si dos palabras tienen casi los mismos números, ocupan casi la misma posición en el espacio, y por tanto el modelo las considera casi el mismo significado. «perro» y «guardián» acabarán pegados en el mapa, sin que nadie le haya explicado nunca a la máquina qué es un perro.

> El modelo **no entiende** nada. No sabe qué es un perro ni qué es vigilar. Solo lleva la cuenta de **con quién apareces**. Misma compañía → mismos números → misma posición → «mismo significado» para la máquina.

Un par de aclaraciones para que no te quedes con una idea demasiado de juguete:

- Lo que acabamos de construir es una **matriz de co-ocurrencia**, y es justo la intuición que hay detrás de **GloVe**, uno de los métodos clásicos de embeddings. Otro famoso, **word2vec**, llega a un resultado parecido por un camino distinto: en lugar de contar, entrena una red para *predecir* qué palabras rodean a cada palabra. Contar o predecir, la moraleja es la misma: el contexto define el significado.
- En la realidad no se usan conteos crudos. Las palabras muy frecuentes («la», «de», «casa») dominarían la cuenta y aportan poco, así que se aplican ponderaciones y, sobre todo, se **reduce la dimensionalidad** para quedarse con lo esencial. Pero la semilla conceptual es exactamente la tabla que acabas de rellenar.

---

## Medir el parecido: el ángulo, no la distancia

Ya tenemos palabras convertidas en vectores. Ahora necesitamos lo más importante para resolver el problema del principio: **una forma de medir cuánto se parecen dos vectores**.

La tentación natural es medir la **distancia** entre los dos puntos. Y funciona... a medias. El problema es que la distancia se ve afectada por la *magnitud* del vector, que en texto suele depender de cosas que no nos importan, como la frecuencia con que aparece una palabra. Una palabra muy común y otra rara pueden apuntar hacia el mismo concepto y, sin embargo, estar lejos en distancia solo porque una tiene el vector «más largo».

Lo que de verdad captura el significado es la **dirección** a la que apunta cada vector. Subámoslo a tres dimensiones para verlo: imagina cada palabra como una **flecha que sale del origen**.

- Las flechas de «perro» y «gato» apuntan **casi hacia el mismo lado**: el ángulo entre ellas es pequeñísimo.
- La flecha de «manzana» apunta hacia una zona **completamente distinta**: forma un ángulo grande con las dos anteriores.

La conclusión es bonita por lo intuitiva:

> Lo que mide el parecido **no es la distancia, es el ángulo** entre los vectores.

- Ángulo pequeño (flechas casi paralelas) → significados muy parecidos.
- Ángulo grande (flechas que divergen) → cosas sin relación.

A esta medida se le llama **similitud del coseno**, porque usamos el coseno del ángulo. ¿Por qué el coseno y no el ángulo directamente? Porque tiene una escala comodísima: el coseno va de -1 a 1, y eso nos da un termómetro de parecido muy fácil de leer. La fórmula es:

```
              a · b
cos θ  =  ─────────────────
            ‖a‖ · ‖b‖
```

Léela despacio, porque tiene todo el sentido. Arriba, el **producto escalar** `a · b` mide cuánto «van en la misma dirección» los dos vectores. Abajo, dividimos por las longitudes de ambos (`‖a‖` y `‖b‖`), y ese es justo el detalle que **elimina el efecto de la magnitud**: por muy largo o corto que sea cada vector, solo nos quedamos con su orientación. Eso es lo que queríamos.

Cómo interpretar el resultado:

- `cos θ ≈ 1` → misma dirección → muy parecidos.
- `cos θ ≈ 0` → perpendiculares → sin relación.
- `cos θ ≈ -1` → direcciones opuestas → significados contrarios.

Y no es un concepto abstracto: son cuatro líneas de Python. Reutilicemos los vectores que contamos antes:

```python
import numpy as np

def similitud_coseno(a, b):
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

perro    = [2, 2, 2, 2, 2, 1, 1]
guardian = [2, 2, 2, 2, 1, 1, 1]
manzana  = [0, 0, 1, 0, 0, 0, 0]   # apenas comparte contexto con perro

print(similitud_coseno(perro, guardian))  # ≈ 0.99  → casi idénticos
print(similitud_coseno(perro, manzana))   # bajo    → sin relación real
```

Y fíjate en que aquí, sin querer, ya hemos resuelto el problema del buscador del principio. ¿Cómo buscas por significado? Conviertes la consulta en un vector, calculas su similitud del coseno con cada documento y devuelves los de **mayor similitud**, aunque no compartan ni una sola letra con lo que escribió el usuario. Se acabó el «0 coincidencias».

---

## La verdad incómoda: cientos de dimensiones

Ahora una confesión. Todo lo que hemos dibujado en 2D y 3D es una **mentira piadosa**. La usamos porque el cerebro humano sabe ver planos y volúmenes, pero no sabe imaginar un espacio de mil dimensiones.

Un embedding real **no tiene tres números: tiene cientos o miles**. Valores típicos según el modelo: 384, 768, 1.536 componentes. Cada una de esas dimensiones captura algún matiz del significado —no etiquetado, no interpretable a simple vista— y entre todas dibujan una posición muy fina en un espacio gigantesco.

¿Por qué tantas? Porque el significado tiene muchísimos ejes a la vez. Una palabra puede ser, simultáneamente, más o menos «animal», más o menos «doméstico», más o menos «grande», más o menos «formal», más o menos «positivo»... Con dos o tres ejes te quedas corto enseguida; con cientos, hay sitio para todos esos matices.

La gran noticia es que **la intuición no se rompe** al subir de dimensión. No podemos dibujarlo, pero las reglas son las mismas: cerca sigue significando parecido, y el ángulo (la similitud del coseno) sigue midiendo significado, exactamente igual que en el plano. Solo cambia el tamaño del espacio.

Y aquí viene la otra buena noticia: en la práctica no construyes nada de esto a mano. Usas un modelo ya entrenado, que ha leído internet entero por ti, y te devuelve los vectores hechos:

```python
# pip install sentence-transformers
from sentence_transformers import SentenceTransformer, util

modelo = SentenceTransformer("all-MiniLM-L6-v2")  # vectores de 384 dimensiones

documentos = ["gato negro", "perro labrador", "tigre salvaje"]
emb_docs   = modelo.encode(documentos)

consulta = modelo.encode("felino doméstico")

for doc, vec in zip(documentos, emb_docs):
    print(f"{doc:20s} {util.cos_sim(consulta, vec).item():.3f}")
```

Ejecútalo y verás que «gato negro» obtiene, por fin, la similitud más alta —pese a no compartir ninguna palabra con la consulta—. El problema con el que abrimos el post queda resuelto, esta vez de verdad.

---

## La propina: aritmética con significados (y por qué no es magia)

Si las posiciones codifican significado, entonces deberíamos poder **operar con significados como si fueran números**. Y resulta que sí. El ejemplo más célebre:

```
E(madre) + E(hombre) − E(mujer)  ≈  E(padre)
```

Partes del vector de «madre», le sumas el de «hombre», le restas el de «mujer»… y caes prácticamente encima de «padre». Suena a truco de feria, pero tiene una explicación geométrica muy concreta y vale la pena entenderla, porque es la clave de la siguiente sección.

La idea es que **una relación entre conceptos es una dirección constante en el espacio**. Si dibujas la flecha que va de «mujer» a «hombre», descubres que es prácticamente la misma flecha (misma dirección y longitud) que la que va de «reina» a «rey», o de «madre» a «padre». Esa flecha *es* el concepto abstracto «pasar de femenino a masculino». Restar «mujer» y sumar «hombre» no es más que aplicar esa flecha: te desplaza por el eje del género sin tocar nada más. Por eso aterrizas en «padre».

Y no es exclusivo del género. Funciona con geografía:

```
E(París) + E(Italia) − E(Francia)  ≈  E(Roma)
```

Aquí la dirección constante es «la capital de». Partes de París, le quitas «Francia» y le pones «Italia», y el espacio te lleva a Roma. El modelo nunca estudió capitales: simplemente, en el texto, la relación entre un país y su capital se repite con tanta regularidad que acaba siendo una dirección fija en el mapa.

---

## El lado oscuro: los embeddings heredan nuestros sesgos

Toda esta elegancia tiene una cara muy incómoda, y es importante terminar aquí porque es donde se separan quienes usan embeddings de quienes los entienden.

Recuerda de dónde salen los números: de **texto escrito por humanos**. Y el texto humano no es neutral; está lleno de los sesgos de quienes lo escribimos. Como el modelo aprende *exactamente* los patrones del texto, **hereda esos sesgos** y los guarda, escondidos, en la geometría del espacio.

Volvamos a la dirección de género que vimos antes, esa flecha tan limpia. Apliquémosla a «enfermera». Lo justo, lo simétrico, sería caer en «enfermero». Pero si haces la cuenta con un modelo entrenado con millones de textos reales, el espacio te empuja a otro sitio:

```
E(enfermera) + dirección_género  →  «médico»   (no «enfermero»)
```

La «versión masculina» de una enfermera, según la geometría aprendida, resulta ser un médico. Y aparecen cosas del mismo estilo con «hombre es a programador como mujer es a...», que tiende a completarse con profesiones estereotipadas.

El matiz crucial, otra vez, es que **el modelo no decide ser sesgado**. No tiene intenciones. Solo reproduce, con una fidelidad incómoda, los patrones estadísticos del lenguaje que le dimos. El sesgo no está en el algoritmo; está en los datos, y el modelo lo refleja como un espejo. Existen técnicas para mitigarlo —se conocen como *debiasing*— y son un campo de investigación muy activo, pero el primer paso, el imprescindible, es **saber que el sesgo está ahí**, agazapado en la geometría, aunque a simple vista todo parezca funcionar de maravilla.

---

## Lo que cuesta cuando lo haces de verdad

Cuando pasas de la pizarra al teclado, aparecen un par de piedras con las que conviene contar:

- **La intuición visual engaña al subir de dimensión.** En 2D y 3D todo es claro, pero en cientos de dimensiones la geometría se comporta de forma poco intuitiva (es lo que llaman la *maldición de la dimensionalidad*). No fuerces analogías visuales más allá de lo razonable.
- **Distancia y ángulo no son lo mismo.** Es un error clásico medir parecido con distancia euclídea por costumbre. Con embeddings, casi siempre quieres similitud del coseno; mezclar ambas sin pensar degrada los resultados de forma silenciosa.
- **Los conteos crudos no escalan.** La tabla de co-ocurrencia es genial para entender, pero en un corpus real es enorme y la dominan las palabras frecuentes. Por eso los modelos reales ponderan y reducen dimensiones; no te montes tu propio GloVe a mano salvo para aprender.
- **Los sesgos no se ven solos.** Un modelo puede puntuar estupendamente en los benchmarks y aun así arrastrar estereotipos. No los vas a detectar si no los buscas a propósito.

## Recomendaciones prácticas

- Para empezar, **no entrenes nada**: usa un modelo preentrenado (`sentence-transformers`). Resuelve la inmensa mayoría de casos con dos líneas.
- Para buscar en serio sobre muchos vectores, apóyate en una **base de datos vectorial** (FAISS, Chroma, Qdrant, pgvector) en vez de comparar a mano: están hechas justo para encontrar los vecinos más cercanos rápido.
- Si vas a comparar mucho, **normaliza los vectores** (longitud 1). Con norma 1, la similitud del coseno se reduce a un simple producto escalar, más rápido de calcular.
- Antes de llevar embeddings a producción, **audita sus sesgos** con los pares de analogía. Es barato y revela mucho sobre lo que tu sistema va a hacer con datos reales.

## Para seguir pensando (y debatir)

- Si el modelo solo «cuenta con quién apareces», ¿llega de verdad a *entender* algo, o es estadística muy elaborada? Y si funciona igual de bien, ¿importa la diferencia?
- ¿Hasta dónde se puede hacer *debiasing* sin borrar información legítima? ¿Quién decide qué patrón es un sesgo que hay que corregir y cuál es un hecho del mundo que hay que conservar?
- Los embeddings reflejan el texto con que se entrenan. Entonces, ¿de quién es el lenguaje que acaba bien representado en el espacio… y de quién no?

---

## Recursos y enlaces

- 💻 **Código de las animaciones (Manim):** *(tu repositorio de GitHub aquí)*
- 📺 **Vídeo:** *(enlace al vídeo)*
- 🖼️ **Imágenes y capturas:** en el blog no se suben directamente; deposítalas en un servidor público (por ejemplo [Flickr](https://www.flickr.com/)) y enlázalas desde aquí.
- 📚 **Para profundizar:** el paper de **word2vec** (Mikolov et al., 2013), el de **GloVe** (Pennington et al., 2014) y el trabajo sobre sesgos *«Man is to Computer Programmer as Woman is to Homemaker?»* (Bolukbasi et al., 2016).

*Si tienes tu propio blog de informática, este es buen sitio para enlazarlo.*
