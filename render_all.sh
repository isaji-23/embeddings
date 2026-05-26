#!/usr/bin/env bash
# Render todas las escenas con salida numerada: 1_Hook.mp4, 2_ProblemaLiteral.mp4, ...
# Uso:
#   bash render_all.sh           # alta calidad (1080p60)
#   bash render_all.sh -ql       # baja calidad rápida (480p15)
#   bash render_all.sh -qm       # media
#   bash render_all.sh -qk       # 4K
set -e

QUALITY="${1:--qh}"

SCENES=(
  "Hook"
  "ProblemaLiteral"
  "TextoAVector"
  "EspacioSemantico3D"
  "BusquedaSemantica3D"
  "PipelineRAG"
  "Outro"
)

cd "$(dirname "$0")"

for i in "${!SCENES[@]}"; do
  num=$((i+1))
  scene="${SCENES[$i]}"
  out="${num}_${scene}"
  echo "==> [$num/${#SCENES[@]}] $scene  →  ${out}.mp4"
  manim $QUALITY --disable_caching -o "$out" escenas.py "$scene"
done

echo ""
echo "Hecho. MP4s en: media/videos/escenas/<calidad>/"
ls -1 media/videos/escenas/*/[0-9]_*.mp4 2>/dev/null || true
