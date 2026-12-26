"""O mana guardado (Exodo 16:19-20)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
M,E_='Tiago','Marta'
P=dict(e=dict(n=E_,voz='esposa',cor=RS,x=150,y=14,esp=True),m=dict(n=M,voz='comico',cor=AM,x=-150,y=-178,m='sentar',k=dict(sombra=False),sempre=True,pe=lambda z:1040+z*400))
pt=mundo(pote_mana(0),-160,6);mo=[mundo(moscas(5,130,-330),-150,0)]
sn=lambda **k:('sentar',dict(sombra=False,**k));pe_=dict(x_m=-190)
P['p']=dict(d=pt,y=-200,fixo=True)
def ab(o):return mundo(pote_mana(o,True),-20,10)
AB=((-10,1.5,1440),(-10,1.6,1460))
em=lambda m='parado',**k:A(M,m,-215,8,**k)
ep('47','47-mana','tenda','Moisés avisou: não guarda maná pra amanhã. Alguém guardou.',('MOISÉS: NÃO GUARDA MANÁ!','ALGUÉM GUARDOU.',7),P,[
 ('e','Que cheiro é esse?','sniffing, suspicious wife',('olhar em volta',dict(sob_ang=-.4))),
 ('m','Que cheiro?','too fast, fake innocent',sn(sorriso=1.2,palp=1.2),None,dict(frente=mo)),
 ('e','Esse. Que tá saindo do pote.','pointing',('apontar',bravo)),
 ('m','Que pote?','very bad liar',sn(sorriso=1.3,palp=1.2,olhar=(-.8,-.4)),None,dict(antes=.3,depois=.3,mudo=True,frente=mo,sons=[(.1,som.enxame,.25)])),
 ('e','O que você tá sentado em cima.','flat, tired',('parado',seco),'D',dict(antes=.2,depois=.5,frente=mo,mudo=.4)),
 ('m','É um investimento.','dignified',sn(palp=.6,sorriso=.3),None,dict(antes=.2,depois=.5,mudo=True,frente=mo,sons=[('@2+.4',dig,.6)])),
 ('e','Você guardou o MANÁ?','exploding','gritar','E!',dict(t=.6)),
 ('m','E se amanhã não cair?','sincerely afraid',sn(sob_ang=.9),None,dict(frente=mo,mudo=.4)),
 ('e','Caiu ontem?','like a lawyer','ensinar'),
 ('m','Caiu.','small',sn(sob_ang=.5),None,dict(frente=mo)),
 ('e','E anteontem?','closing in','apontar'),
 ('m','Caiu.','smaller',sn(sob_ang=.8),None,dict(frente=mo)),
 ('e','Deus esqueceu algum dia?','softer, sincere',('acolher',{}),None,dict(mudo=.4,depois=.3,sons=[(0,brilho,.35)])),
 ('m','Não.','ashamed, sincere',sn(sob_ang=1.,palp=.7),None,dict(antes=.25,depois=.35,mudo=True,frente=mo)),
 ('e','Então abre.','bracing herself',('raiva',{}),None,dict(depois=.15)),
 ('-','',None,None,AB,dict(com='e',sem='p',dur=1.7,mudo=True,mv=dict(e='susto'),tras=[em('susto')],frente=[ab(lambda a:min(1,max(0,a-.4)*2.5))],sons=[(.4,som.enxame,.7),(.5,susto,.5)])),
 ('m','Cresceu.','looking inside, amazed',('olhar ao longe',{}),((-90,1.9,1570),(-90,2.,1600)),dict(com='',sem='p',tras=[em('olhar em volta',cab=10,olhar=(.6,.9))],frente=[ab(1.)],antes=.2,depois=.4,mudo=True)),
 ('e','CRESCEU?!','disgusted scream','gritar','E!',dict(t=.05,sem='p')),
 ('m','Rendeu, até.','trying to sell it, optimistic',None,((-120,1.9,1570),(-120,2.05,1610)),dict(com='',sem='p',tras=[em('parado',sorriso=1.2,palp=.8)],frente=[ab(1.)],antes=.35,depois=1.,mudo=True,sons=[('@1+.45',dig,.9)]))],
 abre=dict(cam=((0,1.25,1390),(0,1.45,1440)),mv=dict(e='andar'),x_e=anda(520,150,2.4),frente=mo),meio=(0,1.6,1470),estilo='malandra',bpm=100)
