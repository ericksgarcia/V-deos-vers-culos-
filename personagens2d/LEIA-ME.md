# Personagens em nanquim, 2.5D

Uma base articulada única. Cada personagem é só uma ficha: cores, cabelo (`longo`, `curto`, `veu`), barba e roupa. Todo movimento serve para qualquer personagem.

| Arquivo | O que faz |
|---|---|
| `tinta.py` | Traço de nanquim, hachura e malha de tecido sombreada |
| `cabeca.py` | Fichas dos personagens, rosto, cabelo, barba e véu |
| `rig.py` | Ossos, cinemática inversa, mãos com 3 falanges, roupa, objetos e física |
| `movimentos.py` | Biblioteca de movimentos e transições (`LISTA`) |
| `perfil.py` | Cabeça de perfil, com desenho próprio |
| `volta.py` | O 2.5D: gira rosto, cabelo, roupa e braços conforme a profundidade |
| `cena.py` | Câmera, camadas em distâncias reais e luz das lamparinas |
| `cena_demo.py` | Cena de teste: campo de trigo à noite |
| `testa_base.py` | Confere quadro a quadro: cotovelo, punho, alcance da mão, saltos, pés e manto |
| `testa_desenho.py` | Desenha todos os movimentos em vários ângulos e acusa falhas |
| `personagens.py` | O elenco: 76 fichas (`ELENCO`), por grupo (`GRUPOS`) |
| `feicoes.py` | Formato do rosto, da barba e expressão de cada pessoa |
| `acessorios.py` | Coroas, turbantes, elmos, asas, auréola, armaduras, estampas e objetos |
| `elenco.py`, `elenco_acao.py`, `folha_rostos.py` | Folhas do elenco parado, em movimento e de perto |
| `testa_elenco.py` | Todo o elenco em 12 ângulos e a simetria do rosto de frente |
| `demo.py` | Vídeo que mostra desenho, ossos e malha lado a lado |
| `folha.py` | Imagem com uma pose de cada movimento |

## Instalar

```bash
pip install skia-python numpy scipy shapely
```

No Linux também é preciso o pacote `libegl1`, além do `ffmpeg` para montar o vídeo.

## Usar

```python
from movimentos import *
Q, nomes = sequencia([("andar", andar, 3), ("acolher", acolher, 2)], fps=60)
desenhar(canvas, Q[0], JESUS)          # desenho
desenhar(canvas, Q[0], JESUS, ossos=True)
```

## Girar o personagem

O controle `volta` diz para onde a pessoa olha: 0 frente, 35 três-quartos (padrão), 90 perfil, 180 costas. Valores negativos olham para a esquerda.

```python
em_perfil = gira_para(andar, 90)
virar = gira_para(parado, -50, de=90, dur=1.5)
```

## Conferir a base

Rode depois de mexer em ossos ou movimentos. As partes são independentes e podem rodar ao mesmo tempo.

```bash
python testa_base.py 0 5
```

```bash
python testa_desenho.py 0 6
```

```bash
python testa_elenco.py 0 4
```

O primeiro número é a parte (a partir de 0) e o segundo é o total de partes.

## Usar o elenco

```python
from elenco import *
desenhar(canvas, Q[0], ELENCO["Moisés"])
desenhar(canvas, segura("Moisés"), ELENCO["Moisés"])   # com o objeto dele na mão
```

O controle `asa` abre as asas dos anjos: 0 recolhida, 1 aberta.

## Novo personagem

Acrescente uma linha em `personagens.py`. Opções da ficha:

- `cabelo`: `longo`, `curto`, `calvo`, `veu`, `lenco`; `estilo`: `cacho` ou `liso`
- `barba` (0 a 1.4), `idade` (0 a 1), `jovem`, `fem`, `olho`, `labio`, `sobr`
- `forma`: `oval`, `redondo`, `quadrado`, `fino`, `coracao`, `longo`, `forte`, `diamante`, `magro`
- `nariz` (tamanho, largura), `dorso` (nariz alto), `boca_l`, `olho_i` (inclinação), `olho_l`, `olho_e`
- `barba_f`: `ponta`, `dividida`, `quadrada`; `barba_e`: `rala`
- `humor` (sorriso, sobrancelha, abertura do olho), `cab_e` (tamanho da cabeça), `saia` (roda da túnica), `ornato` (cor do bordado)
- `chapeu`: `coroa`, `tiara`, `turbante`, `mitra`, `elmo`, `louro`, `faixa`, `cordao`, `nemes`, `espinhos`
- `manto_t`: `faixa`, `capa`, `nenhum`
- `armadura`: `escamas`, `faixas`, `couro`; `peitoral`
- `textura`: `pelo`, `folhas`, `remendo`; `listras`, `faixas`
- `asas` (cor), `aureola`, `escala` (largura, altura)

## Novo movimento

```python
espanto = nova(.3, lambda t: dict(cab_y=S(t*26)), mao_f=(-96, 24), mao_t=(124, 14), boca=.8, sob_alt=1)
```

`nova` recebe o tempo de chegada, a vibração depois da chegada e os controles da pose final. Todos os controles estão em `PADRAO`, em `rig.py`.

## Licença da fonte

IM Fell English, sob a SIL Open Font License (`fonte/LICENSE-OFL.txt`).

Baloo 2 (legendas e placas dos vídeos), também sob a OFL (`fonte/LICENSE-Baloo2.txt`).
