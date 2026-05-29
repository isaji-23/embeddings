#!/usr/bin/env bash
# Render SELECTIVO en calidad final: elige qué escenas y a qué calidad.
# Salida numerada en media/final/<res>/ (misma numeración que render_all.sh).
#
# Se puede correr EN PARALELO con preview.sh siempre que NO repitas
# misma escena + misma calidad a la vez (escribirían el mismo .mp4).
# Previews suelen ir en -ql; los finales en -qh/-qk → carpetas distintas, sin choque.
#
# Uso:
#   bash render_sel.sh 3                 # escena 3, -qh
#   bash render_sel.sh 3-6               # escenas 3 a 6
#   bash render_sel.sh 1 4 7             # sueltas
#   bash render_sel.sh Intro 9-10        # por nombre + rango
#   bash render_sel.sh 3-6 -qk           # calidad 4K
#   bash render_sel.sh all -qh           # todas
set -e

# "NN_archivo.py:ClasePython" — orden define la numeración del vídeo final.
# Mantener en sync con preview.sh y render_all.sh.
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
QUALITY="-qh"

usage() {
  echo "Uso: bash render_sel.sh <sel...> [-ql|-qm|-qh|-qk]"
  echo ""
  echo "  sel: número (3), rango (3-6), nombre (Intro), o 'all'"
  echo "  calidad por defecto: -qh (1080p60)"
  echo ""
  echo "Escenas:"
  for i in "${!SCENES[@]}"; do
    echo "  $((i+1))  ${SCENES[$i]##*:}"
  done
  exit 1
}

[ -z "$1" ] && usage

# Resolver un token (num|rango|nombre|all) → uno o más índices base-0
resolve() {
  local tok="$1"
  if [ "$tok" = "all" ]; then
    for i in "${!SCENES[@]}"; do echo "$i"; done
  elif [[ "$tok" =~ ^[0-9]+-[0-9]+$ ]]; then
    local a="${tok%-*}" b="${tok#*-}"
    for ((n=a; n<=b; n++)); do echo $((n-1)); done
  elif [[ "$tok" =~ ^[0-9]+$ ]]; then
    echo $((tok-1))
  else
    local found=""
    for i in "${!SCENES[@]}"; do
      if [ "${SCENES[$i]##*:}" = "$tok" ]; then found="$i"; break; fi
    done
    [ -z "$found" ] && { echo "Escena desconocida: $tok" >&2; exit 1; }
    echo "$found"
  fi
}

# Separar selectores de la bandera de calidad
IDX=()
for arg in "$@"; do
  case "$arg" in
    -ql|-qm|-qh|-qk) QUALITY="$arg" ;;
    *) while read -r i; do IDX+=("$i"); done < <(resolve "$arg") ;;
  esac
done

# Validar rango y deduplicar conservando orden
SEEN=" "
SEL=()
for i in "${IDX[@]}"; do
  if [ "$i" -lt 0 ] || [ "$i" -ge "${#SCENES[@]}" ]; then
    echo "Índice fuera de rango: $((i+1)) (1-${#SCENES[@]})"; exit 1
  fi
  case "$SEEN" in *" $i "*) continue ;; esac
  SEEN="$SEEN$i "
  SEL+=("$i")
done

[ "${#SEL[@]}" -eq 0 ] && { echo "Nada que renderizar."; usage; }

case "$QUALITY" in
  -ql) RES_DIR="480p15" ;;
  -qm) RES_DIR="720p30" ;;
  -qh) RES_DIR="1080p60" ;;
  -qk) RES_DIR="2160p60" ;;
esac

cd "$(dirname "$0")"
OUT_DIR="media/final/${RES_DIR}"
mkdir -p "$OUT_DIR"

echo "==> ${#SEL[@]} escena(s) a $QUALITY → ${OUT_DIR}/"
for k in "${!SEL[@]}"; do
  i="${SEL[$k]}"
  entry="${SCENES[$i]}"
  file="${entry%%:*}"
  scene="${entry##*:}"
  stem="${file%.py}"
  num="${stem%%_*}"        # prefijo del archivo
  echo "==> [$((k+1))/${#SEL[@]}] $scene  [${DIR_ESCENAS}/${file}]"
  manim $QUALITY --disable_caching "${DIR_ESCENAS}/${file}" "$scene"

  src="media/videos/${stem}/${RES_DIR}/${scene}.mp4"
  dst="${OUT_DIR}/${num}_${scene}.mp4"
  if [ ! -f "$src" ]; then
    echo "Error: no encontrado $src"; exit 1
  fi
  cp -f "$src" "$dst"
  echo "    →  ${dst}"
done

echo ""
echo "Hecho. MP4s en: ${OUT_DIR}/"
ls -1 "${OUT_DIR}"/[0-9][0-9]_*.mp4 2>/dev/null || true
