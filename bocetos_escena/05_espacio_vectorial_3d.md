1 - Cámara en perspectiva 3D (phi≈65°). Aparecen los ejes 3D (Create).
    La cámara empieza orientada hacia el grupo de animales.

2 - Se dibujan los vectores animales uno a uno (flechas desde el origen),
    en verde: perro, gato, lobo. Cada uno con su etiqueta empotrada en el
    espacio 3D (rota con los ejes), colocada más allá de la punta de la
    flecha para que no se solapen entre ellas.

3 - Al empezar a dibujarse el grupo de frutas (ámbar: manzana, plátano, uva),
    la cámara gira (move_camera) hasta encuadrar ese grupo, dibujándolos uno
    a uno con sus etiquetas igual que los animales.

4 - HUD fijo arriba-izquierda: "Visualización en 3D — los reales viven en ~768D".
    Breve pausa con ambos clusters a la vista.

5 - Se desvanecen todos los vectores y etiquetas menos perro, gato y manzana.

6 - Se dibuja el arco del ángulo perro–gato (en el plano de ambos vectores).
    La cámara se centra y acerca, viéndolo de frente. Rótulo:
    "ángulo ≈ N° → muy similar" (ángulo pequeño).

7 - La cámara se aleja y se reorienta hacia el par perro–manzana; se dibuja su
    arco de ángulo y se centra sobre él. Rótulo:
    "ángulo ≈ M° → muy distinto" (ángulo grande).

8 - Se desvanece todo. Aparece el cierre: texto "Esto es la similitud del
    coseno" + la fórmula cos θ = (a·b) / (‖a‖·‖b‖). Pausa y fade final.


Cámara animales: 40 20 0.85
Cámara frutas: 25 20 0.85