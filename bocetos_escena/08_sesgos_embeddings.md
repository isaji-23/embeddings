Escena en 3D (ThreeDScene). Cámara DINÁMICA: reencuadra con move_camera en cada
beat (como escena 07). Etiquetas en-espacio (orientadas al azimut inicial), no
billboard. Vectores crecen desde el origen (GrowFromPoint).

Arranque: PHI0≈62°, THETA0≈-70° (vectores apuntan al espectador), zoom 0.9. Ejes 3D.

1 - Dirección de género (recordatorio del bloque anterior):
mujer y hombre como vectores TENUES (TEXTO_SEC) que crecen desde el origen +
etiquetas en-espacio. Flecha magenta (SESGO) mujer → hombre = "dirección género".
[voz: "heredó nuestros sesgos"]

2 - move_camera (≈phi 64°, theta -50°) para reencuadrar sobre «enfermera».
Aparece el vector enfermera (ACENTO_1) creciendo desde el origen + etiqueta.
[voz: "apliquémosla a enfermera; lo justo sería enfermero"]

3 - Flecha de sesgo (magenta, SESGO) que crece desde la punta de «enfermera» con
la MISMA dirección de género (delta = hombre − mujer). Como enfermera + G = médico,
ATERRIZA sobre «médico»: Indicate(Dot3D médico) + etiqueta "médico ← aterriza aquí".
[voz: "el espacio te empuja a médico"]

4 - move_camera ligero para encuadrar «enfermero», apartado de la línea de sesgo:
Indicate(Dot3D enfermero, ACENTO_3) + etiqueta "enfermero (esperado)".

5 - Ecuación fija arriba (add_fixed_in_frame_mobjects):
"E(enfermera) + dirección género → E(médico)".
Subtítulo: "el modelo hereda los sesgos del texto con que aprendió".

6 - Fundido de todo.
