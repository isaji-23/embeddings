# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Proyecto

Vídeos animados con **Manim Community** para una charla sobre **embeddings y búsqueda vectorial**. Cada escena es una clase `Scene` (o `ThreeDScene`) en su propio archivo numerado dentro de `escenas/` (`01_intro.py`, `02_problema_busqueda.py`, …). Todas comparten `escenas/comun.py` (paleta, datos APPROX, modo REAL y funciones auxiliares) vía `from comun import *`. El contenido es didáctico y en español.

## Comandos

Render con la CLI de **Manim Community v0.20.1**. El venv vive en la carpeta **padre** (`../venv`), compartido entre varios proyectos de vídeo. Activar antes de renderizar — los scripts llaman a `manim` sin ruta, así que debe estar en el `PATH`:

```bash
source ../venv/bin/activate     # desde charla_embeddings/
```

```bash
# Preview rápido de UNA escena (renderiza y abre player en Windows vía WSL)
bash preview.sh <escena|num>          # 480p15 por defecto
bash preview.sh Intro -qm             # 720p30
bash preview.sh 1 --code              # abre el mp4 en VS Code
bash preview.sh Intro --no-open       # solo renderiza, no abre

# Render de TODAS las escenas; recoge la salida numerada en media/final/<res>/
# (01_Intro.mp4, 02_ProblemaBusqueda.mp4, …)
bash render_all.sh                    # 1080p60 (alta)
bash render_all.sh -ql                # 480p15 (rápido)
bash render_all.sh -qk                # 4K

# Render manual de una escena suelta (cada escena es su propio archivo)
manim -ql --disable_caching escenas/01_intro.py Intro
```

Banderas de calidad Manim: `-ql` 480p15 · `-qm` 720p30 · `-qh` 1080p60 · `-qk` 2160p60.
Manim crea un `.mp4` por escena en `media/videos/<nombre_archivo>/<resolución>/<Clase>.mp4`; `render_all.sh` los copia ya numerados a `media/final/<resolución>/`.

## Convención clave: orden y nombres de escenas

`preview.sh` y `render_all.sh` contienen un array `SCENES=(...)` donde cada entrada es `"NN_archivo.py:ClasePython"`. Debe coincidir con los archivos reales de `escenas/` y sus clases. El orden del array define:
- la numeración del vídeo final (`render_all.sh` exporta `NN_Clase.mp4`),
- el atajo por número de `preview.sh` (`bash preview.sh 3`).

Al **añadir, renombrar o reordenar** una escena: crear/renombrar el archivo en `escenas/` y actualizar el array `SCENES` en **ambos** scripts. Si no, `render_all.sh` falla o numera mal.

## Entorno WSL

`preview.sh` abre el resultado en Windows: usa `wslview` si existe, si no `explorer.exe` con `wslpath -w`. El render corre en WSL, la reproducción en el host Windows.

## Renders

**El usuario siempre ejecuta los renders.** No lanzar comandos `manim`, `preview.sh` ni `render_all.sh` salvo que el usuario lo pida explícitamente. Proporcionar el comando exacto para que lo copie y ejecute él.

## Flujo de trabajo Git

Commits **cortos, al grano y frecuentes** (preferencia del autor). Un commit por cambio lógico cerrado (una escena nueva, un ajuste de timing, un fix de script). Mensajes breves en imperativo.

**No añadir líneas `Co-Authored-By: Claude` ni `🤖 Generated with…` a los commits.**
