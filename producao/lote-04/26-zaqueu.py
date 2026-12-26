"""Zaqueu na arvore (Lucas 19:1-10). Jesus fica fora da tela, so a luz."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
Z_,N='Zaqueu','Menino'
gy=-352
P=dict(q=dict(n=Z_,voz='esperto',cor=AM,x=-120,y=gy,e=.86,pe=lambda z:1040+z*(292-gy)),n=dict(n=N,voz='crianca',cor=VD,x=-250,y=130,pe=lambda z:1040+z*110),v=dict(n='Marta',voz='esposa',cor=RS,x=210,y=20,esp=True))
arv=mundo(arvore(364),130,-16);fo=[mundo(folhas_(-190,-330,.75)),mundo(folhas_(-40,-338,.6))]
D3=((-20,1.3,1480),(-20,1.4,1510))
ep('26','26-zaqueu','vale','Zaqueu era rico, baixinho e queria ver Jesus. Então ele subiu numa árvore.',('ZAQUEU ERA BAIXINHO.','E SUBIU NUMA ÁRVORE.',8),P,[
 ('n','Moço, essa árvore é minha.','serious little kid, hands on hips','raiva'),
 ('q','Eu te pago. Quanto é?','businessman, hurried','falar'),
 ('n','O senhor não é o cobrador de imposto?','suspicious kid',('pensar',dict(sob_ang=-.5))),
 ('q','Sou.','proud, then regrets it',('sim',{}),None,dict(antes=.15,depois=.25)),
 ('n','Então é o dobro.','instant, cold negotiator',('parado',dict(palp=.7,sorriso=.5)),None,dict(depois=.3,mudo=.3)),
 ('q','Isso é um roubo!','outraged','gritar','Q!',dict(t=.5)),
 ('n','Aprendi com o senhor.','sweet, deadly','sim',None,dict(antes=.25,depois=.65,mudo=True,sons=[('@3+.4',dig,.7)])),
 ('v','Seu Zaqueu? O senhor tá preso aí?','nosy neighbor','olhar ao longe',D3,dict(com='qv')),
 ('q','Tô vendo a vista.','trying to look dignified',('acenar',dict(sorriso=1.)),None,dict(antes=.15)),
 ('v','De roupa de festa?','not buying it',('pensar',dict(palp=.6))),
 ('q','Gente. Ele olhou pra cá.','sudden awe, whispering',('parado',dict(palp=1.3,sob_alt=.8)),'Q',dict(antes=.3,depois=.3,mudo=True,frente=[feixe(.5)],sons=[(0,brilho,.6)])),
 ('q','Ele falou o meu NOME!','overwhelmed joy',('mão no coração',dict(lagrima=.6)),'Q!',dict(t=.8,mudo=.3,frente=[feixe(.6)])),
 ('n','E falou o quê?','curious','olhar ao longe'),
 ('q','Que hoje vai jantar na minha casa!','laughing and crying','louvar',None,dict(depois=.3)),
 ('q','Eu vou devolver tudo que eu tirei. Quatro vezes mais!','determined, new man','apontar para o céu',D3,dict(com='qvn',mudo=.4,mv=dict(v='bater palmas',n='susto'),depois=.3)),
 ('n','Começa pela árvore.','businesslike little kid, hand out',('parado',dict(palp=.7,sorriso=.9,mao_t=(98,40),ang_t=0,dedos_t=AB)),'N',dict(antes=.35,depois=1.,mudo=True,sons=[('@2+.45',dig,.9)]))],
 abre=dict(cam=((0,1.05,1420),(-40,1.3,1480)),mv=dict(q='olhar ao longe',n='andar',v=None),x_n=anda(-560,-250,2.6)),tras=[arv],frente=fo,estilo='malandra',bpm=110)
