"""Os amigos que desceram pelo telhado (Marcos 2:1-12). Jesus fica fora da tela."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
G,T,N,C_G='Pedro','Tiago','André','Cego'
Y=-760;so=dict(sombra=False)
bu=[0.]
cel=lambda b:mundo(laje(b),0,0)
P=dict(l=dict(d=cel(lambda a:1.),y=-900,fixo=True),t=dict(n=T,voz='comico',cor=AM,x=-235,y=Y+2,k=so,sempre=True,pe=lambda z:1040+z*(342-Y)),n=dict(n=N,voz='esperto',cor=AZ,x=235,y=Y+2,esp=True,k=so,sempre=True,pe=lambda z:1040+z*(342-Y)),g=dict(n=G,voz='nobre',cor=LJ,x=-215,y=10))
cam_t=((0,1.02,1560),(0,1.06,1580))
do_=lambda y,m='sentar',**k:A(C_G,m,0,y,**{**so,**k})
mc=lambda ys:[mundo(maca_corda(ys),0,0),do_(lambda a:ys(a)+4,'sentar',sorriso=.5)]
alto=lambda a:-430
ep('45','45-telhado','casa','A casa tava cheia. Então os amigos resolveram entrar pelo teto.',('A CASA TAVA CHEIA.','ELES ENTRARAM PELO TETO.',5),P,[
 ('g','Que barulho é esse?','suspicious homeowner',('olhar em volta',dict(cab=-8)),None,dict(sem='l',sons=[(0,baque,.7),(.4,baque,.7)])),
 ('t','Desculpa! É rapidinho!','from the roof, friendly','acenar',None,{}),
 ('g','Isso é o meu TETO?','horrified','susto','G!',dict(t=.5)),
 ('n','Era.','honest',('sim',seco),None,dict(antes=.3,depois=.5,mudo=True,sons=[('@+.35',som.estalo,.9)])),
 ('g','Mas tem PORTA!','desperate','gritar'),
 ('t','Tava cheia.','reasonable','não sei'),
 ('g','E a JANELA?','more desperate','apontar'),
 ('n','Ele não passa na janela.','explaining','não'),
 ('g','Ele quem?','dread',('parado',dict(palp=1.2,sob_ang=.5)),None,dict(antes=.2,depois=.2,mudo=True)),
 ('-','',None,None,cam_t,dict(com='tng',dur=2.2,mudo=True,mv=dict(t='puxar a rede',n='puxar a rede',g=('susto',{})),frente=mc(lambda a:-560+400*min(1,a/2.)),sons=[(0,som.raspa,.6),(.6,som.raspa,.6),(1.2,som.raspa,.6)])),
 ('t','Esse.','casual, proud','apontar',None,dict(depois=.35)),
 ('g','Vocês furaram a minha casa pra trazer um amigo?','furious, slow',('falar',bravo),((-110,1.6,1470),(-110,1.7,1500)),dict(com='g',frente=mc(lambda a:-110))),
 ('n','O senhor não furava?','sincere question',('não sei',do),None,dict(antes=.25,depois=.6,mudo=True)),
 ('g','Furava.','quiet, defeated, moved',('suspirar',do),None,dict(antes=.4,depois=.4,mudo=True)),
 ('t','ELE TÁ ANDANDO!','screaming with joy','louvar',cam_t,dict(com='tng',mv=dict(n='pular',g=('chorar',dict(sorriso=1.))),frente=[do_(8,'louvar',sorriso=1.2,lagrima=.4),feixe(.7)],sons=[(0,brilho,.7)],depois=.4)),
 ('g','Que coisa linda!','crying with joy, sincere',('enxugar a lágrima',dict(sorriso=1.,lagrima=.8)),((-110,1.7,1500),(-110,1.8,1530)),dict(com='g',frente=[do_(8,'bater palmas',sorriso=1.2)],mudo=.4)),
 ('n','Valeu a pena, né?','proud',('acenar',dict(sorriso=1.))),
 ('g','Valeu. E ele já pode me ajudar com o telhado?','wiping tears, practical',('apontar para o céu',dict(sorriso=.6)),((-110,1.6,1470),(-110,1.75,1510)),dict(com='g',frente=[do_(8,'parado',palp=1.2,sorriso=-.2)],antes=.3,depois=1.,mudo=.3,sons=[('@8+.45',dig,.9)]))],
 abre=dict(sem='l',tras=[cel(lambda a:min(1,max(0,a-1.6)/1.4))],cam=((0,.95,1610),(0,.98,1650)),mv=dict(t='pegar do chão',n='pegar do chão',g='olhar em volta'),sons=[(0,plim,.6),(1.,baque,.6),(1.8,baque,.6)]),estilo='malandra',bpm=112)
