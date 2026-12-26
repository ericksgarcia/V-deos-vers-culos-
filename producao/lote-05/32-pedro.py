"""Pedro anda sobre a agua (Mateus 14:22-33). Jesus fica fora da tela, so a luz."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
G,N,T='Pedro','André','Tomé'
su=dict(sombra=False)
fo=lambda a:-300
P=dict(g=dict(n=G,voz='nobre',cor=LJ,x=-70,y=0,esp=True,k=su,sempre=True),n=dict(n=N,voz='esperto',cor=AZ,x=120,y=0,esp=True,k=su,sempre=True),t=dict(n=T,voz='velho',cor=AM,x=290,y=0,esp=True,k={**su,**seco},sempre=True))
bx=lambda a:14*S(a*1.6)
barc=mundo(barco(.98),130,lambda a:36+5*S(a*2));mast=mundo(mastro,175,0);ag=mundo(ondas_(64),0,0)
ft=[barc,ag];tr=[mast]
fora=dict(x_g=-320,mv=dict())
A4=((-60,1.35,1440),(-90,1.45,1460))
ep('32','32-pedro','alto_mar','Pedro andou sobre as águas. Por uns quatro passos.',('PEDRO ANDOU SOBRE AS ÁGUAS.','POR UNS QUATRO PASSOS.',5),P,[
 ('n','Pedro, senta.','tired friend','não'),
 ('g','Eu vou.','heroic, chest out',('falar',dict(sorriso=.8))),
 ('t','Vai aonde? É ÁGUA.','deadpan pessimist','apontar',None,dict(depois=.2)),
 ('g','Ele me chamou!','thrilled','apontar para si',None,dict(frente=[feixe(.4)])),
 ('n','Leva a corda.','practical','falar'),
 ('g','Não preciso de corda.','overconfident',('não',dict(sorriso=.6,palp=.7))),
 ('t','Então leva o André.','flat',('parado',seco),None,dict(antes=.2,depois=.5,mudo=True,sons=[('@3+.4',grilo,.3)])),
 ('g','Gente... GENTE! Eu tô ANDANDO!','whisper growing into pure joy','andar pé ante pé',((-250,1.9,1590),(-300,2.1,1640)),dict(com='gn',x_g=anda(-230,-340,2.4),antes=.3,sons=[(0,brilho,.6),(.4,som.agua,.4),(1.2,som.agua,.4)])),
 ('n','Não olha pro lado!','terrified, whisper-shout','gritar'),
 ('g','O que é que tem do lado?','smile fading',('olhar em volta',dict(palp=1.2)),((-340,2.2,1720),(-340,2.4,1770)),dict(com='g',x_g=-340,antes=.2,depois=.35,mudo=.3)),
 ('n','NADA!','bad liar, too loud',('acenar',dict(sorriso=1.5)),'N!',dict(t=.05)),
 ('g','Isso é uma ONDA?','voice cracking','susto',((-300,1.7,1560),(-320,1.8,1590)),dict(com='g',x_g=-340,frente=[mundo(ondas_(20,alt=60,vel=1.6),0,0)],treme=[('@3',12)])),
 ('t','Eu falei da corda.','calm, I told you so',('falar',seco),None,dict(antes=.2,depois=.2,mudo=True)),
 ('g','Senhor, me SALVA!','desperate, real','louvar',((-330,2.,1580),(-330,2.2,1600)),dict(com='g',x_g=-340,mv=dict(),frente=[mundo(ondas_(-110,alt=26,vel=1.4),0,0)],depois=.25)),
 ('-','',None,None,((-330,1.7,1560),(-330,1.8,1590)),dict(com='g',x_g=-340,dur=1.5,mudo=True,mv=dict(g=('mão no coração',dict(lagrima=.4,sorriso=.8))),frente=[feixe(.9)],sons=[(0,brilho,.7)])),
 ('n','E aí? Como foi?','eager','falar','D',dict(antes=.2,frente=[mundo(goteira,-70,0)])),
 ('g','Foi ótimo. Quatro passos.','soaked, proud',('falar',dict(palp=.7,sorriso=.6)),None,dict(frente=[mundo(goteira,-70,0)])),
 ('t','Eu contei três.','petty','não'),
 ('g','E VOCÊ deu quantos?','sharp, victorious',('apontar',{}),'G',dict(frente=[mundo(goteira,-70,0)])),
 ('t','Alguém tinha que cuidar do barco.','looking away, ashamed',('virar para olhar',dict(sob_ang=.8)),None,dict(antes=.6,depois=1.,mudo=True,sons=[('@5+.45',dig,.9)]))],
 abre=dict(cam=((60,1.1,1380),(20,1.25,1410)),mv=dict(g='olhar ao longe',n='parado',t='parado')),tras=tr,frente=ft,meio=(110,1.42,1420),estilo='alegre',bpm=112)
