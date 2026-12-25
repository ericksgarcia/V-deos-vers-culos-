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

O primeiro número é a parte (a partir de 0) e o segundo é o total de partes.

## Novo personagem

Copie uma ficha de `cabeca.py` e mude as cores, `cabelo` e `barba` (0 a 1).

## Novo movimento

```python
espanto = nova(.3, lambda t: dict(cab_y=S(t*26)), mao_f=(-96, 24), mao_t=(124, 14), boca=.8, sob_alt=1)
```

`nova` recebe o tempo de chegada, a vibração depois da chegada e os controles da pose final. Todos os controles estão em `PADRAO`, em `rig.py`.

## Licença da fonte

IM Fell English, sob a SIL Open Font License (`fonte/LICENSE-OFL.txt`).
