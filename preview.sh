#!/usr/bin/env bash
# Preview rápido de UNA escena en WSL. Renderiza + abre player Windows.
#
# Uso:
#   bash preview.sh Hook                # 480p15, abre en Windows
#   bash preview.sh 1                   # atajo por número
#   bash preview.sh Hook -qm            # 720p30
#   bash preview.sh Hook -ql --code     # abre en VS Code en vez de Windows
set -e

SCENES=(
  "Hook"                  # 1
  "ProblemaLiteral"       # 2
  "TextoAVector"          # 3
  "EspacioSemantico3D"    # 4
  "BusquedaSemantica3D"   # 5
  "PipelineRAG"           # 6
  "Outro"                 # 7
)

usage() {
  echo "Uso: bash preview.sh <escena|num> [-ql|-qm|-qh|-qk] [--code|--explorer]"
  echo ""
  echo "Escenas:"
  for i in "${!SCENES[@]}"; do
    echo "  $((i+1))  ${SCENES[$i]}"
  done
  echo ""
  echo "Opciones:"
  echo "  -ql/-qm/-qh/-qk   calidad (def: -ql)"
  echo "  --code            abrir mp4 en VS Code"
  echo "  --explorer        abrir mp4 con player Windows (def)"
  echo "  --no-open         no abrir, solo renderizar"
  exit 1
}

[ -z "$1" ] && usage

ARG="$1"; shift || true
QUALITY="-ql"
OPENER="explorer"

while [ $# -gt 0 ]; do
  case "$1" in
    -ql|-qm|-qh|-qk) QUALITY="$1" ;;
    --code)          OPENER="code" ;;
    --explorer)      OPENER="explorer" ;;
    --no-open)       OPENER="none" ;;
    *) echo "Flag desconocido: $1"; usage ;;
  esac
  shift
done

# Resolver número → nombre
if [[ "$ARG" =~ ^[0-9]+$ ]]; then
  idx=$((ARG-1))
  if [ "$idx" -lt 0 ] || [ "$idx" -ge "${#SCENES[@]}" ]; then
    echo "Número fuera de rango (1-${#SCENES[@]})"
    exit 1
  fi
  SCENE="${SCENES[$idx]}"
else
  SCENE="$ARG"
fi

# Mapeo calidad → carpeta resolución
case "$QUALITY" in
  -ql) RES_DIR="480p15" ;;
  -qm) RES_DIR="720p30" ;;
  -qh) RES_DIR="1080p60" ;;
  -qk) RES_DIR="2160p60" ;;
esac

cd "$(dirname "$0")"

echo "==> Render: $SCENE  ($QUALITY)"
manim $QUALITY --disable_caching escenas.py "$SCENE"

MP4="media/videos/escenas/${RES_DIR}/${SCENE}.mp4"

if [ ! -f "$MP4" ]; then
  echo "Error: no encontrado $MP4"
  exit 1
fi

ABS_MP4="$(realpath "$MP4")"

case "$OPENER" in
  explorer)
    if command -v wslview >/dev/null 2>&1; then
      echo "==> Abriendo con wslview..."
      wslview "$ABS_MP4"
    else
      WIN_PATH="$(wslpath -w "$ABS_MP4")"
      echo "==> Abriendo en Windows: $WIN_PATH"
      explorer.exe "$WIN_PATH" || true
    fi
    ;;
  code)
    echo "==> Abriendo en VS Code..."
    code "$ABS_MP4"
    ;;
  none)
    echo "==> Render listo: $ABS_MP4"
    ;;
esac
