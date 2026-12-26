"""O vinho melhor (Joao 2:1-11). Jesus so e citado."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
M,N,S_='Mateus','Tomé','Judas'
P=dict(q=dict(n=M,voz='nobre',cor=LJ,x=-230,y=8,k=dict(sorriso=.9)),n=dict(n=N,voz='comico',cor=AM,x=0,y=4),s=dict(n=S_,voz='esperto',cor=AZ,x=235,y=10,esp=True,k=dict(sob_ang=.5)))
tl=[mundo(talha(),-130,0,k=.9),mundo(talha((206,190,170)),130,-4,k=.86),mundo(talha(),345,0,k=.95)]
ca=dict(mt=lambda c,p:(ce.tubo(p,[(0,30),(0,-10)],8,(230,190,90),4),p.forma([(-26,-52),(26,-52),(16,-14),(-16,-14)],(240,200,100),3.4),p.forma(C_(0,-52,26,12,.3),(130,30,60),3)),**segura(mao_t=(100,14)))
ep('42','42-vinho','casa','Acabou o vinho no casamento. E o noivo foi o último a saber.',('ACABOU O VINHO DA FESTA.','O NOIVO NEM SABIA.',5),P,[
 ('q','Noivo! Parabéns!','party host, exuberant',('falar',dict(ca,sorriso=1.)),'D'),
 ('n','Pelo casamento?','happy, a bit lost',('parado',feliz)),
 ('q','Pelo VINHO!','ecstatic',('gritar',dict(ca)),'Q!',dict(t=.4)),
 ('n','Que vinho?','frozen smile',('parado',dict(sorriso=1.,palp=1.2)),None,dict(antes=.25,depois=.4,mudo=True,sons=[('@1+.4',grilo,.3)])),
 ('q','Todo mundo serve o bom primeiro. Você guardou o melhor!','impressed connoisseur',('ensinar',feliz)),
 ('n','Guardei?','tiny',('apontar para si',dict(sob_ang=.6))),
 ('q','GÊNIO!','bowing to him',('reverência',feliz),'D',dict(mv=dict(n=('parado',dict(sob_alt=.6))))),
 ('s','Senhor, posso falar uma coisa?','nervous waiter',('acenar',do)),
 ('n','Agora não. Eu sou um gênio.','instantly arrogant',('não',dict(palp=.5,sorriso=.7)),None,dict(antes=.25,depois=.45,mudo=.4,sons=[('@5+.4',dig,.6)])),
 ('s','Aquilo ali era água.','whispering','sussurrar'),
 ('n','Era o quê?','smile dying',('parado',dict(palp=1.2)),None,dict(antes=.2)),
 ('s','Água. Fui eu que enchi.','confessing',('apontar para si',do)),
 ('n','E virou VINHO como?','whisper-shout','susto','N!',dict(t=.5)),
 ('s','O filho da Maria só mandou encher.','awed, still amazed, sincere',('mão no coração',{}),None,dict(antes=.25,depois=.45,mudo=True,frente=[feixe(.6)],sons=[(0,brilho,.6)])),
 ('n','Quantos litros?','whispering',('pensar',{})),
 ('s','Uns seiscentos.','flat',('sim',seco),None,dict(antes=.2,depois=.4,mudo=True)),
 ('n','Quem foi que convidou Ele?','moved, almost crying',('falar',dict(lagrima=.4))),
 ('s','A sua sogra.','deadpan',('parado',seco),None,dict(antes=.3,depois=.5,mudo=True,sons=[('@2+.4',tamb,.7)])),
 ('n','Ninguém conta pra ela.','dead serious, whispering to camera',('sussurrar',dict(palp=1.1)),((0,2.6,1890),(0,2.85,1960)),dict(com='n',antes=.5,depois=1.,mudo=True,sons=[('@3+.45',dig,.9)]))],
 abre=dict(mv=dict(q=('andar',ca),n='dançar',s='olhar em volta'),x_q=anda(-560,-230,2.4)),tras=tl,meio=(0,1.5,1420),estilo='alegre',bpm=118)
