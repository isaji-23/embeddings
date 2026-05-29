#!/usr/bin/env bash
# Renderiza un frame PNG estático para ajustar cámara 3D. Muy rápido (-s = solo último frame).
#
# Uso:
#   bash cam_preview.sh                        # defaults: φ=65 θ=-45 zoom=0.85 dataset=3d
#   bash cam_preview.sh 65 -45 0.85            # φ  θ  zoom
#   bash cam_preview.sh 65 -45 0.85 genero     # + dataset: 3d | genero | geo | sesgo
set -e

cd "$(dirname "$0")"

PHI=${1:-65}
THETA=${2:--45}
ZOOM=${3:-0.85}
DATASET=${4:-3d}

echo "==> CamPreview  φ=${PHI}°  θ=${THETA}°  zoom=${ZOOM}  [${DATASET}]"

PHI="$PHI" THETA="$THETA" ZOOM="$ZOOM" DATASET="$DATASET" \
  manim -ql -s escenas/camera_preview.py CamPreview

# Manim añade sufijo de versión al PNG; buscamos el más reciente.
PNG=$(ls -t media/images/camera_preview/CamPreview*.png 2>/dev/null | head -1)

if [ -z "$PNG" ]; then
  echo "Error: PNG no encontrado en media/images/camera_preview/"
  exit 1
fi

ABS_PNG="$(realpath "$PNG")"
echo "==> Frame: $ABS_PNG"

if command -v wslview >/dev/null 2>&1; then
  wslview "$ABS_PNG"
else
  WIN_PATH="$(wslpath -w "$ABS_PNG")"
  explorer.exe "$WIN_PATH" || true
fi
