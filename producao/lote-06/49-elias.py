"""Elias, o anjo e o pao quentinho (1 Reis 19:1-8)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
E_,A_='Elias','Anjo'
mm=dict(mt=marmita,**segura(mao_t=(96,20),ang_t=0))
P=dict(e=dict(n=E_,voz='nobre',cor=LJ,x=-150,y=10,m='sentar',k=do,pe=lambda z:1040+z*225),a=dict(n=A_,voz='comico',cor=AM,x=170,y=4,esp=True,k=dict(sorriso=.5)))
sn=lambda **k:('sentar',{**do,**k})
ep('49','49-elias',('deserto','deserto_noite'),'Elias desistiu de tudo. E Deus mandou um anjo com pão quentinho.',('ELIAS DESISTIU DE TUDO.','DEUS MANDOU PÃO QUENTINHO.',5),P,[
 ('e','Chega. Eu desisto de tudo.','dramatic, exhausted prophet',sn(palp=.6)),
 ('a','Levanta e come.','kind, practical angel',('falar',mm),None,{}),
 ('e','Eu tô triste.','sulking, sincere',sn(sob_ang=1.)),
 ('a','Você tá com fome.','gentle diagnosis',('parado',dict(mm,palp=.7)),None,dict(depois=.25)),
 ('e','É uma tristeza PROFUNDA.','offended',sn(palp=.4,sob_ang=1.2),None,{}),
 ('a','Que horas você comeu?','like a mother',('pensar',{})),
 ('e','Ontem?','thinking, unsure',sn(olhar=(.2,-1.),palp=1.),None,dict(antes=.45,depois=.35,mudo=True)),
 ('a','Come.','final, calm',('falar',dict(mm,palp=.6)),None,dict(antes=.2,depois=.2)),
 ('e','Hum. Isso aqui é bom.','mouth full, surprised',('comer',dict(palp=1.)),((-150,2.2,1700),(-150,2.35,1740)),dict(com='e',antes=.4,mudo=.3)),
 ('a','E agora, tá melhor?','hopeful',('falar',feliz)),
 ('e','Agora eu tô triste de barriga cheia.','honest',sn(palp=.8,sorriso=0),None,dict(antes=.3,depois=.55,mudo=True,sons=[('@6+.4',dig,.6)])),
 ('a','Dorme.','soft, patient','abençoar',None,dict(depois=.1)),
 ('-','',None,None,((-110,1.7,1480),(-110,1.8,1500)),dict(com='e',fundo='deserto_noite',dur=1.7,mudo=True,mv=dict(e='dormir sentado'),frente=[mundo(zzz(),-90,-330)],tela=noite(lambda a:.9*min(1,a/.6)*min(1,max(0,1.7-a)/.4),300))),
 ('e','Ué. O mundo ficou mais claro.','waking, surprised, lighter',('olhar em volta',dict(sorriso=.8,sob_alt=.6)),((-150,2.2,1760),(-150,2.3,1790)),dict(com='e',sons=[(0,som.galo,.5)])),
 ('a','Come de novo. O caminho é comprido.','warm','apontar'),
 ('e','E Deus não tá bravo comigo?','vulnerable, small',('parado',dict(sob_ang=.9)),((-150,2.3,1800),(-150,2.4,1830)),dict(com='e',antes=.2,depois=.2,mudo=.4)),
 ('a','Ele que mandou o pão.','tender, sincere',('falar',dict(mm,sorriso=1.)),None,dict(antes=.3,depois=.5,mudo=True,frente=[feixe(.6)],sons=[(0,brilho,.6)])),
 ('e','Então eu não ia morrer?','relieved',('mão no coração',dict(sorriso=.4)),((-150,2.3,1800),(-150,2.4,1830)),dict(com='e')),
 ('a','Você ia almoçar.','deadpan, sweet',('parado',dict(mm,palp=.6,sorriso=.7)),None,dict(antes=.4,depois=1.,mudo=True,sons=[('@2+.45',dig,.9)]))],
 abre=dict(mv=dict(e=sn(palp=.5),a=('parado',mm)),x_a=anda(560,170,2.4)),estilo='deserto',bpm=90)
