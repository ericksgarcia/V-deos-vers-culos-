"""Rode e Pedro na porta (Atos 12:1-17)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
G,R,M='Pedro','Menina','Marta'
P=dict(g=dict(n=G,voz='nobre',cor=LJ,x=-90,y=16),r=dict(n=R,voz='crianca',cor=AM,x=-140,y=40,pe=lambda z:1040+z*230),m=dict(n=M,voz='esposa',cor=RS,x=130,y=0,esp=True))
f_=dict(fundo='rua',com='g',tras=[mundo(porta(0,'IGREJA'),130,-16,k=1.06)])
FO=((10,1.65,1480),(10,1.78,1510))
ep('36','36-rode',('casa','rua'),'A igreja orou a noite toda pra soltarem Pedro. Aí ele bateu na porta.',('A IGREJA OROU POR PEDRO.','AÍ ELE BATEU NA PORTA.',8),P,[
 ('r','Quem é?','curious little girl','chamar: venha'),
 ('g','É o Pedro.','whispering, urgent',('sussurrar',{}),FO,f_),
 ('r','O PEDRO?!','explodes with joy','pular','R!',dict(t=.1)),
 ('-','',None,None,((-60,1.6,1470),(-60,1.7,1500)),dict(com='r',dur=.8,x_r=anda(-140,700,.8),mv=dict(r='correr'),sons=[(0,vento,.7)])),
 ('g','Rode? A porta.','waiting, confused',('olhar em volta',{}),FO,{**f_,'antes':.4,'depois':.45,'mudo':True,'sons':[('@2+.35',grilo,.5)]}),
 ('r','Gente! O Pedro tá na porta!','out of breath','gritar','D',dict(sem='g',mv=dict(m='orar de pé'))),
 ('m','Agora não, menina. A gente tá orando.','eyes closed, annoyed',('orar de pé',{}),None,dict(depois=.1)),
 ('r','Pelo quê?','innocent','não sei'),
 ('m','Pra Deus soltar o Pedro.','devout, obvious',('orar de pé',dict(sob_alt=.4)),None,dict(depois=.55,antes=.1,mudo=True,sons=[('@4+.4',dig,.6)])),
 ('r','Mas ele tá SOLTO!','exasperated kid','raiva','R!',dict(t=.8)),
 ('m','Então ora com mais fé.','not listening, sweet',('orar de pé',dict(sorriso=.6))),
 ('g','Gente? Eu tô meio que fugindo.','whisper-shout, looking around',('sussurrar',dict(sob_ang=.6)),FO,{**f_,'sons':[(0,baque,.6)]}),
 ('m','Deve ser o anjo dele.','calm theology',('ensinar',{})),
 ('r','E anjo bate na porta?','skeptical',('pensar',dict(palp=.6)),None,dict(antes=.2,depois=.45,mudo=True)),
 ('m','PEDRO?!','opens the door, scream','susto',((40,1.6,1470),(60,1.9,1550)),dict(com='mg',fundo='casa',x_g=-110,antes=.3,sons=[(.2,susto,.7)],treme=[('@0',14)],mv=dict(g=('acenar',seco)))),
 ('g','Vocês não estavam orando por isso?','tired, baffled',('não sei',{}),'G',dict(depois=.2)),
 ('m','Estava. Mas eu não achei que era pra hoje.','ashamed, honest',('cobrir o rosto',{}),None,dict(antes=.35,depois=.55,mudo=True)),
 ('r','Posso abrir a porta agora?','sweet, being good',('acenar',dict(sorriso=1.1)),None,dict(antes=.35,depois=1.,mudo=True,sons=[('@4+.45',dig,.9)]))],
 abre=dict(cam=((10,1.3,1390),(10,1.5,1440)),fundo='rua',mv=dict(g='bater à porta',r=None,m=None),tras=[mundo(porta(0,'IGREJA'),130,-16,k=1.06)],sons=[(0,plim,.6),(1.2,baque,.6),(1.6,baque,.6)]),estilo='alegre',bpm=112)
