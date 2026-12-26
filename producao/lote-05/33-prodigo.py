"""O filho prodigo ensaiou o discurso (Lucas 15:11-32)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
F,A_,T='Filho pródigo','Abraão','Tiago'
P=dict(f=dict(n=F,voz='comico',cor=AM,x=-150,y=8),a=dict(n=A_,voz='velho',cor=AZ,x=130,y=0,esp=True,k=dict(sorriso=1.)),t=dict(n=T,voz='esperto',cor=LJ,x=250,y=12,esp=True,k=seco))
pp=dict(mt=papel('PERDÃO','(ensaiado)',.9),**segura(mao_t=(116,-24),ang_t=-40))
ep('33','33-prodigo','vale','O filho gastou a herança inteira. E voltou com um discurso ensaiado.',('O FILHO GASTOU TUDO.','E ENSAIOU UM DISCURSO.',6),P,[
 ('f','Pai, eu pequei contra o céu e contra o senhor.','solemn, rehearsed',('falar',dict(pp,**do)),None,dict(sem='t')),
 ('a','FILHO!','overjoyed father, crying','gritar','A!',dict(t=.05)),
 ('f','Calma, pai. Tem mais.','polite, finding his place in the text',('ler o pergaminho',{}),None,dict(depois=.15)),
 ('f','Eu já não sou digno de...','solemn again',('falar',dict(pp,**do)),None,{}),
 ('a','Traz a melhor roupa!','shouting orders, joyful','chamar: venha'),
 ('f','Pai, eu ensaiei três dias.','a bit hurt',('parado',dict(pp,sob_ang=.6)),None,dict(antes=.25,depois=.35,mudo=True)),
 ('a','E um anel!','not listening, ecstatic','bater palmas'),
 ('f','Deixa eu terminar, por favor?','pleading',('orar de pé',{}),None,{}),
 ('a','E mata o novilho gordo!','triumphant','louvar','A!',dict(t=.5)),
 ('f','O gordo?','stops, hungry, whisper',('parado',dict(palp=1.3,sob_alt=.7)),'F',dict(antes=.35,depois=.3,mudo=True)),
 ('a','O gordo.','tender, solemn',('sim',dict(sorriso=1.)),None,dict(depois=.2)),
 ('f','Terminei.','instant, throws the speech away',('parado',dict(sorriso=1.)),None,dict(antes=.25,depois=.55,mudo=True,sons=[('@+.4',dig,.7)])),
 ('a','Você estava perdido, e foi achado.','moved, crying softly',('abraçar',dict(lagrima=.6,sorriso=1.)),((0,1.7,1490),(-10,1.85,1530)),dict(com='fa',x_a=40,x_f=-80,mv=dict(f=('chorar',dict(sorriso=.8))),mudo=.6,depois=.4,frente=[feixe(.6)],sons=[(0,brilho,.5)])),
 ('t','Que festa é essa?','suspicious older brother arriving','olhar em volta',None,dict(antes=.2)),
 ('a','O teu irmão voltou!','happy','apontar','D',{}),
 ('t','E cadê o meu novilho?','slow, sensing disaster',('pensar',dict(sob_ang=-.7))),
 ('a','Filho, tudo que é meu é teu.','gentle, sincere',('mão no coração',{}),'A'),
 ('t','Era meu.','smelling the barbecue',('parado',dict(seco,olhar=(-.8,0))),None,dict(antes=.3,depois=.3,mudo=True)),
 ('f','Tá muito bom, viu?','mouth full, sincere',('comer',dict(sorriso=1.)),None,dict(antes=.35,depois=1.,mudo=True,sons=[('@3+.45',dig,.9)]))],
 abre=dict(cam=((0,1.1,1360),(0,1.35,1420)),mv=dict(f=('andar devagar, triste',{}),a='correr',t=None),x_f=anda(-420,-150,3.),x_a=anda(560,130,2.4)),meio=(30,1.5,1430),estilo='alegre',bpm=106)
