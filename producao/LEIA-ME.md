# Produção dos episódios

Cada episódio tem uma pasta com tudo o que ele precisa. O primeiro é `02-golias` ("Golias liga para o SAC").

| Arquivo | O que é |
|---|---|
| `vozes.json` | falas, voz e direção de cada personagem |
| `bruto-<voz>.wav` | gravação original, **uma chamada por voz** |
| `episodio.py` | cenas, movimentos, câmera, piadas visuais, legendas e som |
| `quadros/` | temporário, fora do git |
| `*.mp4` | vídeo pronto, 1080×1920 |

## Passo a passo

1. Vozes, uma por vez. A chave vai só na variável de ambiente, nunca em arquivo:
   `GEMINI_API_KEY=... python narracao/vozes.py producao/02-golias golias`
   Se `bruto-golias.json` já existir, o programa não gasta outra chamada. Corte, ritmo, altura e filtro de telefone são feitos depois, de graça, em `personagens2d/som.py`.
2. Conferir quadros soltos: `python episodio.py ver gancho+1,cai+.8 teste.png`
3. Som: `python episodio.py som`
4. Quadros, em 4 processos: `python episodio.py quadros 0 4` (depois `1 4`, `2 4`, `3 4`). Com `previa` no fim, faz só 1 a cada 3.
5. Juntar:
   `ffmpeg -framerate 30 -i quadros/%04d.jpg -i quadros/som.wav -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart video.mp4`

Se mudar o desenho, apague os `quadros/*.jpg`: quadro que já existe não é refeito.

## O que se reaproveita

- `personagens2d/estudio.py`: câmera com camadas, Vale de Elá de dia, sombra e luz, poeira, placas e legenda palavra por palavra.
- `personagens2d/som.py`: tratamento de voz, boca a partir do som, efeitos e música. Tudo por síntese, sem material de terceiros.
- Acessórios novos: objeto `celular`, `galo` na testa e `fone` de atendente (na ficha do personagem: `'galo':1`, `'fone':1`).
