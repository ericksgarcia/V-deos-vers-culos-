"""Salomao, as duas maes e o bebe (1 Reis 3:16-28)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
K,M,O='Rei Salomão','Rute','Dalila'
nen=mundo(bebe,0,44,k=1.45)
P=dict(k=dict(n=K,voz='nobre',cor=LJ,x=0,y=0,k=dict(palp=.8)),m=dict(n=M,voz='crianca',cor=AM,x=-225,y=14,semi=-3.),o=dict(n=O,voz='esposa',cor=RS,x=225,y=14,esp=True,k=seco))
es=dict(mt=espada_g,**segura(mao_t=(116,10),ang_t=-60))
ep('35','35-salomao','trono','Duas mulheres e um bebê. E um rei com uma ideia assustadora.',('DUAS MULHERES, UM BEBÊ.','E UM REI COM UMA IDEIA.',5),P,[
 ('m','Esse filho é meu!','desperate young mother','apontar para si','D'),
 ('o','É meu.','cold','não'),
 ('k','Fácil. Traz a espada.','relaxed wise king','ensinar',None,dict(depois=.15)),
 ('m','Pra QUÊ?','alarmed','susto','M!',dict(t=.2)),
 ('k','Metade pra cada uma.','reasonable tone, sword in hand',('falar',es),None,dict(depois=.5,mudo=.3,sons=[('@3+.35',som.estalo,.5)])),
 ('o','Justo.','satisfied nod',('sim',seco),None,dict(antes=.25,depois=.3,mudo=True)),
 ('m','JUSTO?!','screaming','gritar','M!',dict(t=.05,treme=[('@0',12)])),
 ('k','Interessante.','quiet, observing',('pensar',dict(palp=.6)),None,dict(antes=.2,depois=.25,mudo=True)),
 ('m','Não corta! Dá pra ela! Deixa ele viver!','crying, giving him up','chorar',None,dict(mudo=.5)),
 ('o','Eu fico com a metade de cima.','negotiating',('falar',seco),None,dict(antes=.2,depois=.55,mudo=True,sons=[('@6+.4',grilo,.35)])),
 ('k','O filho é dela. Mãe não aceita metade.','firm, warm verdict','apontar','K',dict(antes=.25,depois=.4,mudo=.4,sons=[(0,brilho,.4)])),
 ('m','Obrigada, meu rei!','sobbing with relief',('reverência',dict(sorriso=1.)),None),
 ('m','Mas... o senhor ia cortar mesmo?','small, worried',('sussurrar',dict(sob_ang=.7))),
 ('k','Claro que não.','offended, sword still up',('não',es),None,dict(depois=.1)),
 ('m','Então pode abaixar a espada?','polite, nervous',('apontar',dict(sob_ang=.8)),'D',dict(mv=dict(k=('parado',es)))),
 ('k','Ah. Desculpa.','just noticing',('suspirar',{}),None,dict(depois=.35,mudo=True)),
 ('o','Majestade, e a cabra? A gente também divide.','already pointing',('apontar',seco),None,dict(antes=.3,depois=.3)),
 ('k','Traz a espada.','tired, instant',('parado',dict(palp=.55,sorriso=-.2)),((0,2.6,1890),(0,2.9,1980)),dict(com='k',antes=.6,depois=1.,mudo=True,sons=[('@2+.45',dig,.9)]))],
 abre=dict(mv=dict(k='pensar',m='chorar',o='parado')),frente=[nen],meio=(0,1.5,1420),estilo='marcha',bpm=104)
