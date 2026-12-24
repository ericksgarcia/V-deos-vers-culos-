#!/usr/bin/env bash
# Gera o video completo. Uso: bash codigo/gerar.sh
# Para testar so alguns quadros: bash codigo/gerar.sh teste 0 345 440
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build && cd build
cp ../*.c ../*.py .
F="-O3 -march=native -ffast-math -w"
gcc $F partes.c -o partes -lm
gcc $F ovelha2.c -o ovelha2 -lm
gcc $F cena.c -o cena -lm
echo "1/4 personagens"
./partes > /dev/null
python3 -c "
import numpy as np
m=np.fromfile('m.bin',np.float32).reshape(-1,9);m[m[:,8]>=2].tofile('pastor.bin')"
./ovelha2
echo "2/4 textos"; python3 textos.py
if [ "${1:-}" = teste ]; then
  shift
  ./cena "$@" | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -i - quadro_%02d.png
  echo "Quadros em codigo/build/"; exit 0
fi
echo "3/4 trilha"; python3 trilha.py
echo "4/4 video (cerca de 6 minutos com 2 nucleos)"
enc(){ ./cena "$1" | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 20 -preset veryfast "tmp_$2.mp4" && mv "tmp_$2.mp4" "$2.mp4"; }
enc 0-245 s1 & A=$!
enc 245-510 s2 & B=$!
wait $A; wait $B
printf "file s1.mp4\nfile s2.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t 17 -movflags +faststart ../../videos/salmo-23-4-tiktok.mp4
echo "Pronto: videos/salmo-23-4-tiktok.mp4"
