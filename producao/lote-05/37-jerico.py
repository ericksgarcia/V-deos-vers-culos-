"""Jerico: andar em volta e ficar quieto (Josue 6)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
J,T,U='Josué','Tiago','Judas'
al=520
gu=dict(n=U,voz='esperto',cor=LJ,x=10,y=-al,esp=True,k=dict(sombra=False),sempre=True,pe=lambda z:1040+z*(342+al))
mu=mundo(muro(1700,al),0,-40);am=mundo(muro(1700,al),0,-36)
P=dict(u=gu,w=dict(d=am,y=-1,fixo=True),j=dict(n=J,voz='nobre',cor=AM,x=-130,y=20),t=dict(n=T,voz='comico',cor=AZ,x=130,y=30,esp=True))
fr=lambda a:0
AL=((0,1.12,1470),(0,1.18,1490))
cai=lambda t0:(lambda a:-36+900*max(0,a-t0)**2)
ep('37','37-jerico','vale','O plano pra derrubar a muralha era dar uma volta nela. E ficar quieto.',('O PLANO PRA DERRUBAR A MURALHA:','DAR UMA VOLTA. QUIETO.',9,54),P,[
 ('t','General, qual é o plano?','eager soldier','falar'),
 ('j','A gente anda em volta.','calm general','ensinar'),
 ('t','E depois?','excited','pular'),
 ('j','Depois vai pra casa.','completely serious',('falar',dict(palp=.8)),None,dict(antes=.15,depois=.5,mudo=True,sons=[('@3+.4',grilo,.35)])),
 ('t','E a muralha?','confused','apontar'),
 ('j','Amanhã, de novo.','calm','sim'),
 ('u','Ei! Vocês vão atacar ou não?','guard on the wall, annoyed','gritar',None,dict(tras=[ceu_cheio])),
 ('t','Posso responder?','whispering','sussurrar'),
 ('j','Não pode falar.','whispering back',('não',bravo)),
 ('u','Eles tão me ignorando.','genuinely hurt',('suspirar',do),None,dict(antes=.2,depois=.45,mudo=True,tras=[ceu_cheio])),
 ('t','Sexto dia. Eu já tô me apegando às pedras.','exhausted','suspirar'),
 ('j','Amanhã são sete voltas. Aí você grita.','commanding','apontar para o céu'),
 ('t','Ah, gritar é fácil. Eu tô guardando faz uma semana.','through gritted teeth',('raiva',{})),
 ('u','Bom dia, vizinhos! Mais uma voltinha?','friendly now, waving',('acenar',dict(sorriso=1.2)),None,dict(tras=[ceu_cheio])),
 ('t','AAAAAAH!','a week of frustration in one scream','gritar',((130,2.,1690),(130,2.5,1850)),dict(com='t',antes=.5,depois=.1,mudo=True,treme=[('@0',20),('@0+.5',20)],sons=[('@0+.6',tamb,1.)])),
 ('-','',None,None,((0,1.12,1470),(0,1.2,1490)),dict(com='',sem='w',dur=1.7,mudo=True,tras=[A(U,'susto',10,lambda a:min(-20,-al+900*max(0,a-.5)**2),esp=True,sombra=False),mundo(muro(1700,al),0,cai(.5)),mundo(escombros(),0,10,k=lambda a:min(1,max(.001,(a-.75)*4))),po(-250,0,.6,2.2),po(250,0,.7,2.2),po(0,0,.9,2.6)],treme=[(.2,26),(.6,26),(1.,30)],sons=[(.1,tamb,1.),(.7,baque,1.),(1.1,baque,.9)])),
 ('u','Era só ter pedido.','covered in dust, sincere',('sentar',dict(sob_ang=.8)),((0,2.,1600),(0,2.2,1640)),dict(com='',sem='w',tras=[mundo(escombros(),0,0),A(U,('sentar'),0,10,esp=True,sob_ang=.8)],antes=.6,depois=1.,mudo=True,sons=[('@3+.45',dig,.9)]))],
 fichas={U:{**ELENCO[U],'chapeu':'elmo','armadura':'escamas','metal':((196,128,70),(120,66,44)),'crista':(120,40,44)}},abre=dict(cam=((0,.98,1450),(0,1.06,1540)),mv=dict(u='olhar ao longe',j='andar',t='andar'),x_j=anda(-520,-130,3.),x_t=anda(-260,130,3.)),tras=[],estilo='marcha',bpm=116)
