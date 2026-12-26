# Roteiros do canal

Humor em desenho: gente da Bíblia vivendo problemas de hoje. Três vídeos por dia, de 20 a 35 segundos.

| Arquivo | O que tem |
|---|---|
| `estoque/` | **100 roteiros guardados no estilo aprovado**, prontos para virar vídeo |
| `LISTA.md` | Lista dos 100, com passagem, cenário e duração |
| `confere_estoque.py` | Confere os 100 e refaz a lista |
| `prontos/` | Roteiros do lote 01, no formato antigo, cena a cena |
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

## Jeito de fazer rir (vale a partir do lote 02)

1. **Frase de abertura.** Narrada e escrita na tela em até 4 segundos, diz do que se trata: "Lázaro passou quatro dias morto. Na segunda-feira, ele foi trabalhar."
2. **Uma situação só, que piora.** Duas pessoas conversando, no máximo três. Nada de trocar de assunto a cada cena.
3. **Cada um quer uma coisa.** Lázaro quer abonar a falta; o chefe quer a regra cumprida. A graça vem do choque.
4. **Alguém leva o absurdo a sério.** O chefe não se espanta com a ressurreição, só com o atraso. Ninguém no vídeo sabe que é engraçado.
5. **Fala de gente.** Curta, com interrupção, "é.", "tá." e silêncio. Se parece slogan, reescreva.
6. **Letreiro não é piada.** Trocar um objeto antigo por um moderno só monta a cena; a risada tem de vir do que a pessoa responde.
7. **Pausa antes ou depois da melhor fala**, sem música.
8. **Uma piada volta no fim**, com outro sentido, e o vídeo acaba nela.

Teste: leia só as falas em voz alta, sem imagem. Se não tiver graça assim, o desenho não salva.

Pilotos: `producao/lote-02/11-lazaro.py` e `13-adao.py`. Duram perto de 50 segundos, porque a conversa precisa de espaço.

## Como ler o estoque

`# número | título | passagem | cenário | quem aparece`. `Marta=Vizinha` quer dizer: usar o desenho da Marta no papel de vizinha. `z:` é a frase de abertura, narrada e escrita. Entre parênteses vai a ação, que não é falada. Bicho falante precisa ser desenhado como objeto, como o corvo do 17. Ao produzir, anote o número aqui embaixo.

Já usados do estoque (montados nos lotes 04, 05 e 06, esperando a voz): 009, 012, 014, 015, 016, 018, 021, 022, 023, 024, 027, 029, 030, 032, 034, 036, 040, 045, 046, 047, 050, 053, 058, 060, 063, 071, 072, 078, 088, 091.

## Formato antigo (lote 01)

Uma linha por cena, com cinco colunas: tempo em segundos, movimento de cada personagem, fala, texto na tela, câmera e piada visual. Os movimentos e personagens têm de existir em `personagens2d/`.

O cabeçalho diz a série, a passagem, o cenário, os objetos a desenhar e o tipo de final: `loop` (volta ao começo) ou `virada`.

## Conferir

```bash
python roteiros/confere.py
```

Acusa movimento ou personagem que não existe, fala que não cabe no tempo, cena com mais de 2,6 s, gancho com mais de 9 palavras, menos de 9 movimentos diferentes, muita cena parada, movimento repetido em seguida e duração fora de 20 a 35 s.
