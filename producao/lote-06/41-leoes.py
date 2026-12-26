"""Daniel na cova dos leoes (Daniel 6)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
D_,K='Daniel','Nabucodonosor';al=560
so=dict(sombra=False)
P=dict(e=dict(d=mundo(leao(1,1.,True),70,16,k=1.),y=30,fixo=True),f=dict(d=mundo(leao(lambda a:1),250,-40,k=.82),y=-3,fixo=True),b=dict(d=mundo(borda(-30),0,0),y=-2,fixo=True),i=dict(n=D_,voz='comico',cor=AM,x=-190,y=10,m='sentar',k=dict(sorriso=.6),pe=lambda z:1040+z*225),k=dict(n=K,voz='nobre',cor=LJ,x=170,y=-al,esp=True,k=so,sempre=True,pe=lambda z:1040+z*(342+al)))
sen=lambda **k:('sentar',k);TD=((0,1.22,1480),(0,1.3,1500))
ep('41','41-leoes','cova','O rei jogou Daniel na cova dos leões. E foi o rei que não dormiu.',('DANIEL FOI PRA COVA DOS LEÕES.','O REI É QUE NÃO DORMIU.',9,54),P,[
 ('k','DANIEL! Você tá VIVO?','desperate king, shouting down','gritar','K!',dict(t=.2)),
 ('i','Fala baixo, majestade.','whispering, calm',sen(palp=.8)),
 ('k','Por quê?','loud whisper',('parado',dict(sob_ang=.5))),
 ('i','Eles dormiram agora.','whispering like a tired parent',sen(palp=.7),TD,dict(com='ik',depois=.5,mudo=True,sons=[('@2+.4',grilo,.3)])),
 ('k','Eu não preguei o olho a noite inteira!','upset, whisper-yelling','cobrir o rosto'),
 ('i','Eu dormi bem. Tava quentinho.','cozy, sincere',sen(sorriso=1.,palp=.6)),
 ('k','E eles não te MORDERAM?','incredulous','susto','K!',dict(t=.8)),
 ('i','Deus mandou um anjo fechar a boca deles.','sincere, reverent, soft',sen(sorriso=.8,olhar=(.2,-.8)),None,dict(mudo=.5,depois=.35,frente=[feixe(.6)],sons=[(0,brilho,.5)])),
 ('k','Glória a Deus! Sobe daí!','relieved, excited','louvar'),
 ('i','Já vou. É que esse aqui dormiu no meu braço.','whispering, stuck',sen(sob_ang=.6),((-80,1.8,1500),(-60,1.95,1540)),dict(com='i',depois=.35)),
 ('k','Tira o braço!','obvious solution','chamar: venha'),
 ('i','Majestade... o senhor já acordou um leão?','slow, serious',sen(palp=.7,sob_ang=-.2),None,dict(antes=.25,depois=.5,mudo=True)),
 ('k','Eu espero.','immediate, small',('sim',{}),None,dict(antes=.4,depois=.35,mudo=True,sons=[('@+.5',dig,.6)])),
 ('i','Dormiu, majestade?','whispering, much later',sen(olhar=(.4,-1.),cab=-10),((-60,1.7,1500),(-40,1.8,1520)),dict(com='i',antes=.4,mudo=True)),
 ('-','',None,None,((170,2.,1040+2*832),(170,2.1,1040+2.1*832)),dict(com='k',dur=1.6,mudo=True,mv=dict(k=('dormir sentado',so)),frente=[mundo(zzz(),240,-al-250)],sons=[(.3,som.raspa,.5),(.9,som.raspa,.5)])),
 ('i','Agora são três.','resigned whisper',sen(palp=.55,sorriso=.2),TD,dict(com='ik',antes=.3,depois=1.,mudo=True,mv=dict(k=('dormir sentado',so)),frente=[mundo(zzz(),240,-al-250)],sons=[('@2+.45',dig,.9)]))],
 abre=dict(cam=((0,1.04,1500),(0,1.1,1560)),mv=dict(k='olhar ao longe',i='sentar')),estilo='deserto',bpm=92)
