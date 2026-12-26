# Roteiros do canal

Humor em desenho: gente da Bíblia vivendo problemas de hoje. Três vídeos por dia, de 20 a 35 segundos.

| Arquivo | O que tem |
|---|---|
| `prontos/` | Roteiros completos, cena a cena |
| `IDEIAS.md` | 90 ideias, com frase de abertura, virada e nota do gancho |
| `GANCHOS.md` | Pesquisa de retenção, modelos de abertura e lista de checagem |
| `confere.py` | Confere os roteiros antes de animar |

## Ordem de publicação

| Dia | Vídeo 1 | Vídeo 2 | Vídeo 3 |
|---|---|---|---|
| 1 | 01 Magos | 02 Golias | 03 Adão |
| 2 | 04 Moisés | 05 Sansão | 06 Salomão |
| 3 | 07 Noé | 08 Plantão do Egito | 09 Jonas |

Não repetir em sequência personagem principal, lugar, aparelho, tipo de abertura e tipo de final. O YouTube pode tirar a monetização de canal com a mesma situação e o mesmo final várias vezes.

## Regras do humor

- O alvo da piada é a tecnologia, a burocracia ou a confusão. Nunca Deus, a oração, a cruz, um milagre ou a fé de alguém.
- Jesus quase não aparece; quando aparece, é a pessoa calma e sábia da cena.
- A piada nasce de um detalhe verdadeiro do texto. Cada roteiro traz a passagem.
- Sem marcas reais: nada de logotipo ou nome de aplicativo, loja ou banco.

## Como cada roteiro é escrito

Uma linha por cena, com cinco colunas: tempo em segundos, movimento de cada personagem, fala, texto na tela, câmera e piada visual. Os movimentos e personagens têm de existir em `personagens2d/`.

O cabeçalho diz a série, a passagem, o cenário, os objetos a desenhar e o tipo de final: `loop` (volta ao começo) ou `virada`.

## Conferir

```bash
python roteiros/confere.py
```

Acusa movimento ou personagem que não existe, fala que não cabe no tempo, cena com mais de 2,6 s, gancho com mais de 9 palavras, menos de 9 movimentos diferentes, muita cena parada, movimento repetido em seguida e duração fora de 20 a 35 s.
