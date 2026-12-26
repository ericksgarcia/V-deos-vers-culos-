"""Os tres na fornalha (Daniel 3). O quarto homem e tratado com reverencia: so luz."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
K,S_,M='Nabucodonosor','Estêvão','André'
X0=170
luz=mundo(lambda c,p:(halo(c,0,-230,300,(255,250,226),235),halo(c,0,-230,150,(255,255,255),230)),X0+150,-10)
P=dict(k=dict(n=K,voz='nobre',cor=LJ,x=-260,y=30),s=dict(n=S_,voz='comico',cor=AM,x=X0-60,y=4,esp=True,k=dict(sorriso=.9)),m=dict(n=M,voz='esperto',cor=AZ,x=X0+70,y=2,esp=True,k=dict(sorriso=.9)))
fg=[mundo(chamas(-262,262,9,150),X0,16)]
fo=dict(frente=fg)
ep('27','27-fornalha','egito','O rei jogou três homens na fornalha. Depois foi conferir a conta.',('O REI JOGOU 3 NO FOGO.','DEPOIS CONFERIU A CONTA.',7),P,[
 ('k','Quantos a gente jogou?','puzzled king','pensar'),
 ('s','Três!','cheerful, helpful, from a distance','acenar',None,fo),
 ('k','Eu tô vendo quatro.','slow, uneasy',('olhar ao longe',dict(palp=1.2)),'K',dict(antes=.3,depois=.35,mudo=True)),
 ('m','Isso!','cheerful confirmation','sim',None,fo),
 ('k','E quem é o quarto?!','scared','susto'),
 ('s','Deus mandou.','simple, reverent, warm',('mão no coração',dict(sorriso=.8)),((X0+20,1.9,1560),(X0+40,2.,1590)),dict(com='sm',mudo=True,depois=.45,sons=[(0,brilho,.6)],**fo)),
 ('k','Vocês não estão QUEIMANDO?','losing his mind','gritar','K!',dict(t=.8)),
 ('m','Tá agradável.','relaxed, like at a spa',('suspirar',dict(sorriso=1.1,palp=.3)),None,dict(antes=.2,depois=.35,**fo)),
 ('k','Eu mandei esquentar sete vezes mais!','personally offended','raiva'),
 ('s','Ah, deu pra sentir. Obrigado.','sincerely grateful',('reverência',dict(sorriso=1.)),None,dict(depois=.3,**fo)),
 ('k','Saiam já daí!','commanding, desperate','chamar: venha'),
 ('m','Agora?','disappointed',('não sei',do),None,fo),
 ('k','AGORA!','screaming','gritar','K!',dict(t=.05,treme=[('@0',14)])),
 ('k','Nem cheiro de fumaça.','sniffing, astonished',('pensar',dict(palp=1.1)),((-70,1.5,1440),(-70,1.6,1460)),dict(com='ksm',x_s=-20,x_m=120,antes=.4,depois=.25,mudo=.3)),
 ('m','Já o senhor...','hesitant, polite',('apontar',dict(sob_ang=.6)),'M',dict(antes=.2,depois=.3,x_m=X0+70)),
 ('k','O que tem?','proud, unaware',('parado',seco),((-260,2.4,1830),(-260,2.5,1860)),dict(com='k',mudo=True,depois=.2,frente=[mundo(chamas(-22,22,3,52,0),-250,-236)])),
 ('s','Tá pegando fogo na barba.','kind, helpful, casual',('sussurrar',{}),((-140,1.9,1560),(-150,2.,1590)),dict(com='ks',x_s=-20,mudo=True,depois=1.,mv=dict(k=('parado',dict(palp=1.35,sob_alt=.9,sorriso=-.5))),frente=[mundo(chamas(-26,26,3,74,0),-250,-238)],sons=[('@4+.4',dig,.9)]))],
 abre=dict(cam=((0,1.05,1330),(0,1.2,1370)),mv=dict(k='andar com cajado',s='acenar',m='acenar'),x_k=anda(-520,-260,2.4),frente=fg),tras=[mundo(forno,X0,0),luz],estilo='marcha',bpm=106)
