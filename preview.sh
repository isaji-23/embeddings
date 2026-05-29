#!/usr/bin/env bash
# Preview rápido de UNA escena en WSL. Renderiza + abre player Windows.
#
# Uso:
#   bash preview.sh Intro               # 480p15, abre en Windows
#   bash preview.sh 1                   # atajo por número
#   bash preview.sh Intro -qm           # 720p30
#   bash preview.sh Intro -ql --code    # abre en VS Code en vez de Windows
#   bash preview.sh Intro --gpu         # OpenGL renderer (más rápido con RTX)
set -e

# Cada escena vive en su propio archivo: "NN_archivo.py:ClasePython"
# El orden de este array define la numeración. Mantener en sync con render_all.sh
# y con los archivos de escenas/.
SCENES=(
  "00_portada.py:Portada"                          # 1
  "01_intro.py:Intro"                              # 2
  "02_problema_busqueda.py:ProblemaBusqueda"       # 3
  "03_que_es_embedding.py:QueEsEmbedding"          # 4
  "04_palabras_a_numeros.py:PalabrasANumeros"      # 5
  "05_espacio_vectorial_3d.py:EspacioVectorial3D"  # 6
  "06_dimensiones_reales.py:DimensionesReales"     # 7
  "07_aritmetica_analogias.py:AritmeticaAnalogias" # 8
  "08_sesgos_embeddings.py:SesgosEmbeddings"       # 9
  "10_cierre.py:Cierre"                            # 10
  "11_despedida.py:Despedida"                      # 11
)

DIR_ESCENAS="escenas"

usage() {
  echo "Uso: bash preview.sh <escena|num> [-ql|-qm|-qh|-qk] [--code|--explorer|--no-open]"
  echo ""
  echo "Escenas:"
  for i in "${!SCENES[@]}"; do
    echo "  $((i+1))  ${SCENES[$i]##*:}"
  done
  echo ""
  echo "Opciones:"
  echo "  -ql/-qm/-qh/-qk   calidad (def: -ql)"
  echo "  --gpu             OpenGL renderer (más rápido con GPU Nvidia)"
  echo "  --code            abrir mp4 en VS Code"
  echo "  --explorer        abrir mp4 con player Windows (def)"
  echo "  --no-open         no abrir, solo renderizar"
  exit 1
}

[ -z "$1" ] && usage

ARG="$1"; shift || true
QUALITY="-ql"
OPENER="explorer"
RENDERER=""

while [ $# -gt 0 ]; do
  case "$1" in
    -ql|-qm|-qh|-qk) QUALITY="$1" ;;
    --gpu)           RENDERER="--renderer=opengl" ;;
    --code)          OPENER="code" ;;
    --explorer)      OPENER="explorer" ;;
    --no-open)       OPENER="none" ;;
    *) echo "Flag desconocido: $1"; usage ;;
  esac
  shift
done

# Resolver número o nombre de clase → entrada "archivo:clase"
ENTRY=""
if [[ "$ARG" =~ ^[0-9]+$ ]]; then
  idx=$((ARG-1))
  if [ "$idx" -lt 0 ] || [ "$idx" -ge "${#SCENES[@]}" ]; then
    echo "Número fuera de rango (1-${#SCENES[@]})"
    exit 1
  fi
  ENTRY="${SCENES[$idx]}"
else
  for e in "${SCENES[@]}"; do
    if [ "${e##*:}" = "$ARG" ]; then ENTRY="$e"; break; fi
  done
  if [ -z "$ENTRY" ]; then
    echo "Escena desconocida: $ARG"
    usage
  fi
fi

FILE="${ENTRY%%:*}"       # 01_intro.py
SCENE="${ENTRY##*:}"      # Intro
STEM="${FILE%.py}"        # 01_intro

# Mapeo calidad → carpeta resolución
case "$QUALITY" in
  -ql) RES_DIR="480p15" ;;
  -qm) RES_DIR="720p30" ;;
  -qh) RES_DIR="1080p60" ;;
  -qk) RES_DIR="2160p60" ;;
esac

cd "$(dirname "$0")"

echo "==> Render: $SCENE  ($QUALITY${RENDERER:+ opengl})  [${DIR_ESCENAS}/${FILE}]"
manim $QUALITY $RENDERER "${DIR_ESCENAS}/${FILE}" "$SCENE"

MP4="media/videos/${STEM}/${RES_DIR}/${SCENE}.mp4"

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
