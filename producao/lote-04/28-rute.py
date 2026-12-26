"""Rute e Noemi (Rute 1:8-22). O amor de Rute e serio; a graca e ela levar ao pe da letra."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
R,N='Rute','Sara'
P=dict(r=dict(n=R,voz='crianca',cor=AM,x=-130,y=6,semi=-3.,k=dict(sorriso=.9)),n=dict(n=N,voz='esposa',cor=RS,x=140,y=8,esp=True,semi=-1.))
pt=mundo(porta(0,'WC'),215,-30,k=1.05)
ep('28','28-rute','deserto','Noemi mandou a nora embora. A nora tinha outros planos.',('NOEMI MANDOU A NORA EMBORA.','A NORA NÃO FOI.',5),P,[
 ('n','Filha, pode voltar pra sua casa.','gentle, sad older woman','falar'),
 ('r','Aonde a senhora for, eu vou.','devoted, sincere, sweet','mão no coração',None,dict(mudo=.4)),
 ('n','Que lindo. Mas volta.','touched but practical',('sim',dict(sorriso=.8)),None,dict(depois=.15)),
 ('r','O seu povo é o meu povo.','intense, loving','mão no coração'),
 ('n','Eu vou ali no poço.','testing, slow','apontar','D'),
 ('r','Eu vou.','instant',('sim',feliz),None,dict(depois=.1)),
 ('n','É do lado!','baffled','não sei'),
 ('r','Onde a senhora dormir, eu durmo.','eyes shining','acolher','R',dict(depois=.3)),
 ('n','Rute, eu vou no banheiro.','flat, tired',('parado',seco),None,dict(antes=.35,depois=.3,mudo=True)),
 ('-','',None,None,'R',dict(dur=1.3,mudo=True,mv=dict(r=('parado',dict(sorriso=1.,palp=1.15))),sons=[(.2,grilo,.4)])),
 ('n','Rute.','warning','não','N',{}),
 ('r','Eu espero na porta.','happy compromise',('parado',feliz),((60,1.6,1460),(40,1.7,1490)),dict(com='r',x_r=-30,depois=.7,mudo=True,tras=[pt],sons=[('@3+.4',dig,.7)])),
 ('n','Eu saí daqui com tudo, e voltei sem nada.','breaking, deeply sad',('chorar',dict(lagrima=.7)),None,dict(antes=.4,depois=.3,mudo=.5,sons=[(0,triste,.3)])),
 ('r','E eu?','small, soft',('parado',do),None,dict(antes=.2,depois=.4,mudo=True)),
 ('n','Voltei com você.','moved, smiling through tears',('acolher',dict(sorriso=1.1,lagrima=.5)),'D',dict(antes=.4,depois=.4,mudo=.4,frente=[feixe(.4)],sons=[(0,brilho,.5)],mv=dict(r=('mão no coração',dict(sorriso=1.))))),
 ('n','Vem. Mas anda do meu lado, não atrás.','warm, wiping tears','chamar: venha',None,dict(depois=.15)),
 ('r','Por quê?','innocent','não sei'),
 ('n','Porque assusta.','deadpan',('parado',seco),((20,1.8,1520),(40,2.,1570)),dict(com='nr',x_r=5,antes=.4,depois=1.,mudo=True,mv=dict(r=('parado',dict(sorriso=1.2,palp=1.2))),sons=[('@1+.45',dig,.9)]))],
 abre=dict(mv=dict(n='andar',r='andar'),x_n=anda(-60,140,2.8),x_r=anda(-330,-130,2.8)),estilo='deserto',bpm=96)
