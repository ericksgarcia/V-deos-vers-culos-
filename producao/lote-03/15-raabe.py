"""Raabe esconde os espioes no linho (Josue 2:1-7)."""
from base import *
G,R,E,F='Judas','Raabe','Tiago','Tomé'
fi={G:{**ELENCO[G],'chapeu':'elmo','tunica':(120,60,56),'tun_s':(70,30,40),'manto':(90,96,120),'man_s':(44,46,70)}}
mx=[0.]
pilha=mundo(linho(7,170,1),255,92,k=1.02);pil_t=lambda t0,t1:mundo(linho(7,170,1,lambda a:1. if t0<a<t1 else 0.),255,92,k=1.02)
P=dict(g=dict(n=G,x=-190,y=10),r=dict(n=R,x=20,y=-6,k=dict(sorriso=.5)))
esc=lambda e=66,f=66,me='parado',mf='parado',**k:[A(E,me,205,e,esp=True,sombra=False,corta=88,**k),A(F,mf,310,f,esp=True,sombra=False,corta=88)]
LX=((225,2.1,1650),(225,2.25,1690))
C=conversa(P,[
 ('abre','z1',((40,1.3,1380),(60,1.45,1420)),dict(g=None,r='olhar em volta'),dict(antes=.05,depois=.2,tras=esc(20,20,'susto','medo'),frente=[pilha],tela=abertura(('2 ESPIÕES SE ESCONDERAM.',0),('NÃO ERAM BONS NISSO.',2.2),tam=62),sons=[(0,plim,.6),('z1:10',som.porta if hasattr(som,'porta') else baque,.6)])),
 ('noite','g1',((-60,1.6,1450),(-60,1.75,1490)),dict(g='falar',r='virar para olhar'),dict(frente=[pilha])),
 ('nao','r1','R',dict(r=('não',dict(sorriso=.8))),dict(depois=.2)),
 ('jafoi','e1',LX,{},dict(com='',tras=esc(200,200),frente=[pil_t(0,1.4)],mudo=True)),
 ('quem','g2','G',dict(g='olhar em volta'),dict(antes=.4,mudo=True)),
 ('linho','r2','R',dict(r=('falar',dict(palp=.8,sorriso=0.))),dict(antes=.35,depois=.3,mudo=True)),
 ('fala','g3','G',dict(g=('susto',dict(sorriso=.6))),{}),
 ('import','r3','R',dict(r=('sim',dict(palp=.7,sorriso=.2))),dict(depois=.3)),
 ('atchim','e2',LX,{},dict(com='',tras=esc(200,200),frente=[pil_t(.1,1.)],treme=[('e2',18)])),
 ('saude','f1',LX,{},dict(com='',tras=esc(200,lambda a:200-110*min(1,a/.15),mf='sim'),frente=[pilha],depois=.35,mudo=True)),
 ('dois','g4','G',dict(g=('pensar',dict(palp=.6,sob_ang=-.5))),dict(antes=.2,depois=.2)),
 ('kit','r4','R',dict(r=('parado',dict(palp=.9,sorriso=0.))),dict(antes=.5,depois=.6,mudo=True,sons=[(.05,grilo,.4)])),
 ('lado','g5',((-60,1.6,1450),(-60,1.75,1490)),dict(g='falar'),dict(frente=[pilha])),
 ('la','r5',((-70,1.75,1500),(-70,2.,1570)),dict(r='apontar',g='susto'),dict(frente=[pilha])),
 ('aqui','e3',((120,1.7,1480),(150,1.95,1550)),dict(g=None,r=('cobrir o rosto',{})),dict(tras=esc(lambda a:200-190*min(1,a/.14),200,'gritar'),frente=[pilha],depois=.45,mudo=True,treme=[(.14,14)],sons=[(.1,som.mola,.7)])),
 ('obrig','g6',((-60,1.55,1440),(-40,1.6,1450)),dict(g=('acenar',{}),r='parado'),dict(x_g=lambda a:-190-700*max(0,a-1.)**1.4,frente=[pilha],depois=.5,sons=[(1.2,som.vento,.8)])),
 ('tempo','r6',((110,1.7,1470),(120,1.9,1530)),dict(g=None,r=('virar para olhar',dict(palp=.55,sob_ang=-.3))),dict(tras=esc(10,10),frente=[pilha],antes=.3,depois=.4,mudo=True)),
 ('primeiro','f2',((255,2.4,1750),(255,2.7,1840)),{},dict(com='',tras=esc(10,10,'não sei','sim',sorriso=1.2),frente=[pilha],antes=.2,depois=.6,mudo=True,sons=[('f2:5+.35',dig,.9)]))])
roda('15','15-raabe',dict(g=p_(G,AZ),r=p_(R,RS),e=p_(E,AM),f=p_(F,VD)),C,'casa',fi,estilo='malandra',bpm=108,tom_=1)
