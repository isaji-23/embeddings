# Vista estática 3D para ajustar cámara. Renderiza un frame PNG, sin animaciones.
# Uso directo:
#   PHI=65 THETA=-45 ZOOM=0.85 manim -ql -s escenas/camera_preview.py CamPreview
# Uso cómodo:
#   bash cam_preview.sh [phi] [theta] [zoom] [dataset]
#
# DATASET: 3d (def) | genero | geo | sesgo
import os
from comun import *

_DATASETS = {
    "3d": (
        {k: v for k, v in ESPACIO_3D.items() if k in {"perro", "gato", "manzana", "uva"}},
        {"perro": ACENTO_2, "gato": ACENTO_2, "manzana": ACENTO_3, "uva": ACENTO_3},
    ),
    "genero": (ANALOGIA_GENERO_3D, {}),
    "geo":    (ANALOGIA_GEO_3D,    {}),
    "sesgo":  (SESGO_3D,           {}),
}


class CamPreview(ThreeDScene):
    def construct(self):
        self.camera.background_color = FONDO

        phi   = float(os.environ.get("PHI",     "65"))  * DEGREES
        theta = float(os.environ.get("THETA",  "-45"))  * DEGREES
        zoom  = float(os.environ.get("ZOOM",   "0.85"))
        dset  = os.environ.get("DATASET", "3d")

        datos, colores = _DATASETS.get(dset, _DATASETS["3d"])
        coords = coords_de(datos)

        self.set_camera_orientation(phi=phi, theta=theta, zoom=zoom)

        ax = ThreeDAxes(
            x_range=[-4, 4, 1], y_range=[-4, 4, 1], z_range=[-3, 3, 1],
            x_axis_config={"color": RED,   "stroke_width": 3},
            y_axis_config={"color": GREEN, "stroke_width": 3},
            z_axis_config={"color": BLUE,  "stroke_width": 3},
        )
        self.add(ax)

        for label, direction, color in [
            ("X", ax.x_axis.get_end(), RED),
            ("Y", ax.y_axis.get_end(), GREEN),
            ("Z", ax.z_axis.get_end(), BLUE),
        ]:
            lbl = Text(label, font_size=18, color=color)
            lbl.move_to(direction + offset_radial(ax, direction - ax.get_origin(), dist=0.35))
            self.add_fixed_orientation_mobjects(lbl)

        for nombre, c in coords.items():
            color = colores.get(nombre, ACENTO_1)
            arr = vector_emb(ax, c, color)
            lbl = Text(nombre, font_size=20, color=color)
            lbl.move_to(ax.c2p(*c) + offset_radial(ax, c, dist=0.55))
            self.add_fixed_orientation_mobjects(lbl)
            self.add(arr)

        hud = Text(
            f"φ={phi/DEGREES:.0f}°  θ={theta/DEGREES:.0f}°  zoom={zoom}  [{dset}]",
            font_size=16, color=TEXTO_SEC,
        ).to_corner(UL)
        self.add_fixed_in_frame_mobjects(hud)
