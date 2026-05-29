#!/usr/bin/env bash
# Render todas las escenas y recoge la salida numerada en media/final/:
#   01_Intro.mp4, 02_ProblemaBusqueda.mp4, ...
# Cada escena vive en su propio archivo dentro de escenas/.
# Uso:
#   bash render_all.sh           # alta calidad (1080p60)
#   bash render_all.sh -ql       # baja calidad rápida (480p15)
#   bash render_all.sh -qm       # media
#   bash render_all.sh -qk       # 4K
set -e

QUALITY="${1:--qh}"

# "NN_archivo.py:ClasePython" — el orden define la numeración del vídeo final.
# Mantener en sync con preview.sh y con los archivos de escenas/.
SCENES=(
  "00_portada.py:Portada"
  "01_intro.py:Intro"
  "02_problema_busqueda.py:ProblemaBusqueda"
  "03_que_es_embedding.py:QueEsEmbedding"
  "04_palabras_a_numeros.py:PalabrasANumeros"
  "05_espacio_vectorial_3d.py:EspacioVectorial3D"
  "06_dimensiones_reales.py:DimensionesReales"
  "07_aritmetica_analogias.py:AritmeticaAnalogias"
  "08_sesgos_embeddings.py:SesgosEmbeddings"
  "10_cierre.py:Cierre"
  "11_despedida.py:Despedida"
)

DIR_ESCENAS="escenas"

case "$QUALITY" in
  -ql) RES_DIR="480p15" ;;
  -qm) RES_DIR="720p30" ;;
  -qh) RES_DIR="1080p60" ;;
  -qk) RES_DIR="2160p60" ;;
  *)   echo "Calidad desconocida: $QUALITY (usa -ql|-qm|-qh|-qk)"; exit 1 ;;
esac

cd "$(dirname "$0")"

OUT_DIR="media/final/${RES_DIR}"
mkdir -p "$OUT_DIR"

for i in "${!SCENES[@]}"; do
  entry="${SCENES[$i]}"
  file="${entry%%:*}"      # 01_intro.py
  scene="${entry##*:}"     # Intro
  stem="${file%.py}"       # 01_intro
  num="${stem%%_*}"        # 01  (prefijo del archivo)
  echo "==> [$((i+1))/${#SCENES[@]}] $scene  [${DIR_ESCENAS}/${file}]"
  manim $QUALITY --disable_caching "${DIR_ESCENAS}/${file}" "$scene"

  src="media/videos/${stem}/${RES_DIR}/${scene}.mp4"
  dst="${OUT_DIR}/${num}_${scene}.mp4"
  if [ ! -f "$src" ]; then
    echo "Error: no encontrado $src"
    exit 1
  fi
  cp -f "$src" "$dst"
  echo "    →  ${dst}"
done

echo ""
echo "Hecho. MP4s numerados en: ${OUT_DIR}/"
ls -1 "${OUT_DIR}"/[0-9][0-9]_*.mp4 2>/dev/null || true
