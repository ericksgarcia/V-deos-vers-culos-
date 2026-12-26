"""A viuva, o oleo e as vasilhas (2 Reis 4:1-7)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
V,E_,N='Viúva idosa','Eliseu','Menino'
L=[(x,k) for x,k in((-370,1.2),(-150,1.),(-80,1.2),(150,1.1),(240,1.3),(330,1.))]
P=dict(v=dict(n=V,voz='esposa',cor=RS,x=30,y=0,esp=True,semi=-1.),e=dict(n=E_,voz='velho',cor=AZ,x=-210,y=0),n=dict(n=N,voz='crianca',cor=VD,x=-260,y=40,pe=lambda z:1040+z*232))
jr=dict(mt=lambda c,p,a:(c.rotate(38),pote_maos(c,p)),**segura(mao_t=(96,10),ang_t=20))
pt=lambda n:mundo(potes_fila(L,0,n),0,0)
def cx(n):return[pt(n)]
ep('24','24-oleo','casa','A viúva só tinha um restinho de óleo. Aí o profeta mandou pedir pote emprestado.',('ELA SÓ TINHA UM POUCO DE ÓLEO.','O PROFETA PEDIU POTE VAZIO.',9,56),P,[
 ('e','O que a senhora tem em casa?','calm prophet','falar',None,{}),
 ('v','Um restinho de óleo.','ashamed, tired old lady',('falar',do)),
 ('e','Pede pote pros vizinhos. Vazio.','practical','apontar'),
 ('v','Pra quê?','suspicious old lady',('pensar',dict(sob_ang=-.5))),
 ('e','Pede muitos.','smiling, mysterious',('sim',dict(sorriso=.9)),None,dict(depois=.35,mudo=.4)),
 ('n','Mãe! Consegui seis potes e um penico!','excited little boy','acenar','D',dict(sem='e',tras=cx(0),x_n=anda(-520,-260,.6))),
 ('v','O penico, não.','firm, instant',('não',seco),None,dict(antes=.15,depois=.35,tras=cx(0),mudo=.3)),
 ('n','Mãe, tá saindo óleo ainda!','amazed kid','pular','D',dict(sem='e',mv=dict(v=('parado',jr)),tras=cx(4),frente=[mundo(jorro(-66,-150,-80,-88),0,0)],sons=[(0,som.agua,.4)])),
 ('v','Traz outro!','excited, bossy',('gritar',jr),None,dict(tras=cx(4))),
 ('n','Não para!','thrilled',('bater palmas',feliz),None,dict(tras=cx(5))),
 ('v','OUTRO!','ecstatic, shouting',('gritar',jr),'V!',dict(t=.05,tras=cx(6),treme=[('@0',12)])),
 ('n','Acabou, mãe.','out of breath',('não',{}),None,dict(tras=cx(6))),
 ('v','O óleo?!','panicking','susto',None,dict(tras=cx(6))),
 ('n','O pote.','matter of fact','não sei',None,dict(antes=.2,depois=.5,tras=cx(6),mudo=True)),
 ('v','Parou na hora.','astonished, quiet',('olhar em volta',dict(sob_alt=.7)),'D',dict(sem='e',antes=.4,depois=.4,mudo=True,tras=cx(6),mv=dict(n='parado'),sons=[(.1,brilho,.5)])),
 ('n','Eu falei do penico.','smug little kid',('parado',dict(palp=.6,sorriso=.8)),((-260,2.9,1800),(-260,3.2,1880)),dict(com='n',antes=.35,depois=.95,mudo=True,tras=cx(6),sons=[('@3+.45',dig,.9)]))],
 abre=dict(mv=dict(v=('suspirar',do),e='acolher',n=None)),meio=(-20,1.6,1460),estilo='alegre',bpm=106)
