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

> Os vídeos do lote 01 e do piloto do Golias foram apagados a pedido: eram do humor antigo. Ficaram só o código e as vozes.

## Lote de episódios (`lote-01`)

Os episódios 01 e 03 a 10 ficam em `lote-01/`, um arquivo pequeno por episódio, e dividem as mesmas 8 gravações.

1. Vozes: `python narracao/vozes.py producao/lote-01 <voz>` (uma chamada por voz, serve para todos os episódios).
2. Achar cada fala na gravação: `python narracao/alinha.py producao/lote-01`. Cria os `falas-<voz>.json`.
3. Ver todas as cenas de um episódio numa imagem: `python 04-moises.py folha saida.png`. Um instante: `python 04-moises.py ver mar+.5,pedra saida.png`.
4. Vídeo pronto, com som: `python 04-moises.py tudo` (4 a 6 minutos).
5. Conferir: `python producao/confere.py pasta_das_folhas video.mp4 ...`

Quem faz o quê: `personagens2d/filme.py` (cenas, câmera, boca, som e vídeo), `cenarios.py` (10 lugares) e `objetos.py` (os objetos das piadas).

## Lotes 04, 05 e 06: 30 episódios prontos, faltando só a voz

São os episódios 21 a 50, 10 por lote. Cada arquivo é uma tabela: quem fala, o texto, o tom de voz, o gesto e a câmera na mesma linha (`roteiro.py` explica).
Enquanto não há voz, eles rodam em ensaio, com o tempo de cada fala calculado pelo tamanho do texto. `folhas/` tem uma imagem por episódio, com o começo e o fim de cada cena.

Para terminar um lote (cabe no limite de um dia do Gemini, 10 chamadas):

1. Se algum texto mudou, refazer a lista: `python producao/junta_falas.py producao/lote-04`
2. Gravar, uma chamada por voz: `python narracao/vozes.py producao/lote-04`
3. Achar as falas: `python narracao/alinha.py producao/lote-04`
4. Ver as folhas de novo, porque o tempo real muda um pouco: `python 21-ras.py folha saida.png`
5. Vídeo pronto: `python 21-ras.py tudo`, e depois `confere.py`

## Publicação

- `legendas-tiktok.json`: legenda de cada vídeo.
- `agenda.py`: agenda no Buffer, no TikTok @luzdapalavraamem, às 11h, 16h e 19h. O plano gratuito aceita 10 posts na fila. A chave nunca vai para arquivo.
