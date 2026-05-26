# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Proyecto

Vídeos animados con **Manim Community** para una charla sobre **embeddings y búsqueda vectorial**. Cada escena es una clase `Scene` (o `ThreeDScene`) en `escenas.py`. El contenido es didáctico y en español.

## Comandos

Render con la CLI de **Manim Community v0.20.1**. El venv vive en la carpeta **padre** (`../venv`), compartido entre varios proyectos de vídeo. Activar antes de renderizar — los scripts llaman a `manim` sin ruta, así que debe estar en el `PATH`:

```bash
source ../venv/bin/activate     # desde charla_embeddings/
```

```bash
# Preview rápido de UNA escena (renderiza y abre player en Windows vía WSL)
bash preview.sh <escena|num>          # 480p15 por defecto
bash preview.sh Hook -qm              # 720p30
bash preview.sh 1 --code              # abre el mp4 en VS Code
bash preview.sh Hook --no-open        # solo renderiza, no abre

# Render de TODAS las escenas, con salida numerada 1_Hook.mp4, 2_...
bash render_all.sh                    # 1080p60 (alta)
bash render_all.sh -ql                # 480p15 (rápido)
bash render_all.sh -qk                # 4K

# Render manual de una escena suelta
manim -ql --disable_caching escenas.py NombreDeLaEscena
```

Banderas de calidad Manim: `-ql` 480p15 · `-qm` 720p30 · `-qh` 1080p60 · `-qk` 2160p60.
Los `.mp4` salen en `media/videos/escenas/<resolución>/`.

## Convención clave: orden y nombres de escenas

`preview.sh` y `render_all.sh` contienen un array `SCENES=(...)` que **debe coincidir** con los nombres de clase en `escenas.py`. El orden del array define:
- la numeración del vídeo final (`render_all.sh` exporta `N_NombreEscena.mp4`),
- el atajo por número de `preview.sh` (`bash preview.sh 3`).

Al **añadir, renombrar o reordenar** una escena, actualizar el array `SCENES` en **ambos** scripts. Si no, `render_all.sh` falla o numera mal.

## Entorno WSL

`preview.sh` abre el resultado en Windows: usa `wslview` si existe, si no `explorer.exe` con `wslpath -w`. El render corre en WSL, la reproducción en el host Windows.

## Flujo de trabajo Git

Commits **cortos, al grano y frecuentes** (preferencia del autor). Un commit por cambio lógico cerrado (una escena nueva, un ajuste de timing, un fix de script). Mensajes breves en imperativo.
