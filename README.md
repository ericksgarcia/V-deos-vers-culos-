# Vídeos de versículos

Vídeos verticais (1080×1920) para TikTok, com personagens 3D, texto palavra por palavra e trilha própria.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `videos/` | Vídeos prontos. `salmo-23-4-tiktok.mp4` tem 17 s |
| `personagens/` | Carneiro e pastor em 3D, separados por partes do corpo (`.ply`), e `ficha.png` com os closes |
| `codigo/` | Código dos personagens, da cena, dos textos e da trilha |
| `personagens2d/` | Personagens em nanquim 2.5D: base articulada que gira 360°, cena com câmera e luz, biblioteca de movimentos e física. Veja o `LEIA-ME.md` da pasta |
| `narracao/` | Programa que gera a narração com o Gemini em uma única chamada |
| `roteiros/` | Canal de humor: roteiros prontos, 90 ideias, pesquisa de ganchos e conferidor. Veja o `LEIA-ME.md` da pasta |
| `producao/` | episódios em produção: vozes, cenas, som e vídeo pronto |
| `PADRAO-DE-QUALIDADE.txt` | Nível mínimo para os próximos personagens e cenários |

## Gerar o vídeo

Precisa de Linux, `gcc`, `ffmpeg` e Python 3 com `numpy`, `scipy`, `opencv-python` e `pillow`.

```bash
bash codigo/gerar.sh                   # vídeo completo
bash codigo/gerar.sh teste 0 345 440   # só alguns quadros, para conferir
```

A fonte dos textos é a Lora (Google Fonts). O caminho dela está na variável `F` de `codigo/textos.py`.

## O que mudar para fazer outro versículo

- **Texto e tempo de cada palavra:** lista `B` em `codigo/textos.py`
- **Câmera:** tabelas `kt` e `kv` em `codigo/cena.c`
- **Personagens:** `codigo/ovelha2.c` (carneiro) e `codigo/partes.c` (pastor)
- **Música:** `codigo/trilha.py`

## Narração

```bash
cd narracao && python3 narrar.py
```

O programa pede a chave do Gemini sem mostrá-la na tela. **Nunca salve a chave neste repositório.**

## Pendências

- [ ] Renderizar de novo: o vídeo atual tem um pequeno furo no manto do pastor, já corrigido no código e nos personagens.
- [ ] Gerar a narração e juntar ao vídeo. O programa ainda não foi testado com o Gemini real.
- [ ] Conferir o texto do versículo com a tradução escolhida.
