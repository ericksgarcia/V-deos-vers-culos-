"""As ras do Farao (Exodo 8:1-15). A piada e o "amanha" do Farao."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
F,M,A_='Faraó','Moisés','Arão'
r1=mundo(sapos(9,1000,-70,-20,3,.45));r2=mundo(sapos(8,1100,90,240,9,.7))
P=dict(f=dict(n=F,voz='nobre',cor=LJ,x=200,y=8,esp=True,k=dict(sorriso=-.4),na_frente=[mundo(sapo_(),198,-508,k=.42)]),m=dict(n=M,voz='velho',cor=AM,x=-230,y=10),a=dict(n=A_,voz='comico',cor=AZ,x=0,y=0))
noi=dict(tela=noite(lambda a:1.,300),luz=(120,140,220,70))
ep('21','21-ras','egito','O Egito encheu de rã. E o Faraó pôde escolher o dia de acabar com aquilo.',('O EGITO ENCHEU DE RÃ.','O FARAÓ ESCOLHE QUANDO ACABA.',5),P,[
 ('f','TIRA essas rãs daqui!','furious king, panicking','gritar','F!',dict(t=.2,treme=[('@0',14)])),
 ('m','Deus tira. O senhor só escolhe a hora.','calm old man, patient','falar'),
 ('f','Eu escolho?','flattered, surprised','apontar para si'),
 ('m','Quando o senhor quer?','calm, simple question','acolher'),
 ('f','Amanhã.','proud, decisive, very pleased with himself',('sim',dict(palp=.7,sorriso=.6)),'F',dict(antes=.35,depois=.55,mudo=True,sons=[('@+.6',som.sapo,.7)])),
 ('a','Amanhã?!','shocked, voice cracks',('susto',{}),'A!',dict(t=.1)),
 ('m','Dá pra ser agora.','gentle, helpful','falar'),
 ('f','Eu já falei. Amanhã.','stubborn king, offended',('não',bravo)),
 ('a','Tem uma na sua coroa.','whispering, worried','sussurrar','D'),
 ('f','Eu sei.','cold, dignified, pretending it is fine',('parado',seco),'F',dict(antes=.3,depois=.6,mudo=True,sons=[('@+.6',som.sapo,.8)])),
 ('a','O senhor vai dormir com elas?','sincere, concerned','não sei'),
 ('f','É só uma noite. Passa rápido.','overconfident',('falar',dict(palp=.7,sorriso=.4)),None,dict(depois=.35)),
 ('-','',None,None,((200,2.3,1800),(200,2.4,1830)),dict(com='f',dur=1.3,mv=dict(f=('parado',dict(palp=1.3,sob_ang=.6,sorriso=-.4))),mudo=True,sons=[(.2,som.sapo,.6),(.6,som.sapo,.7),(.9,som.sapo,.6)],**noi)),
 ('f','Arão! Que horas são?','exhausted, sleepless, whispering',('sussurrar',dict(palp=1.,sob_ang=.8)),None,noi),
 ('a','Dez da noite.','sleepy, matter of fact',('bocejar',{}),None,noi),
 ('f','Falta muito pra amanhã?','broken, about to cry',('parado',dict(sob_ang=1.,palp=.8,sorriso=-.8,lagrima=.7)),'F',dict(antes=.35,depois=.9,mudo=True,**{**noi,'sons':[('@3+.45',som.sapo,1.)]}))],
 meio=(0,1.55,1440),abre=dict(cam=((0,1.2,1330),(0,1.4,1390)),mv=dict(f='parado',m='parado',a='olhar em volta'),sons=[(0,plim,.6),(.7,som.sapo,.6),(1.5,som.sapo,.7)]),tras=[r1],frente=[r2],estilo='deserto',bpm=104)
