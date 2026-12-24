#!/usr/bin/env bash
# Gera o teste em vitral. Precisa de gcc, ffmpeg e: pip install numpy scipy scikit-image opencv-python-headless pillow
# Uso: bash estilos/codigo/gerar.sh
set -euo pipefail
A="$(cd "$(dirname "$0")" && pwd)"; R="$A/../.."; B="$A/build/w"; mkdir -p "$B/q" "$A/build/estilos"; cd "$B"
cp "$A"/*.py "$A"/*.c "$R/codigo/partes.c" .; cp "$A/Lora.ttf" ..
sed 's/^int main(){eixo();OUT/int main_o2(){eixo();OUT/' "$R/codigo/ovelha2.c" > ovelha2.c
gcc -O3 -march=native -w grade.c -o grade -lm && ./grade >/dev/null && python3 malhas.py >/dev/null; rm -f g_*.bin q/*
python3 vitral.py
for k in 0 1 2 3; do python3 anima_v.py $k & done; wait
ffmpeg -v error -y -framerate 30 -i q/v_%03d.jpg -ss 6.5 -t 8 -i "$R/videos/salmo-23-4-tiktok.mp4" -map 0:v -map 1:a -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 17 -preset medium -af "afade=t=in:d=0.15,afade=t=out:st=7.3:d=0.7" -c:a aac -b:a 192k -shortest -movflags +faststart "$A/../teste-vitral.mp4"
echo "Pronto: estilos/teste-vitral.mp4"
