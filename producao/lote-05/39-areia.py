"""A casa na areia e a casa na rocha (Mateus 7:24-27)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
O,V='Pastor','Filho pródigo'
cv=lambda g=0.:mundo(casinha((232,196,140),(196,120,80),1.,g),-330,-30);ro=mundo(rochedo,360,-6,k=.86);co=mundo(casinha((196,180,170),(140,90,80),.8),360,-126)
P=dict(c=dict(d=cv(),y=-5,fixo=True),o=dict(n=O,voz='velho',cor=AZ,x=130,y=24,esp=True),v=dict(n=V,voz='comico',cor=AM,x=-130,y=24,k=dict(sorriso=.9)))
pa=dict(mt=lambda c,p:(ce.tubo(p,[(0,60),(0,-120)],11,MAD),p.forma([(-34,-110),(34,-110),(28,-176),(0,-196),(-28,-176)],(150,160,176),4)),**segura(mao_t=(112,8)))
MA=dict(mt=macaneta,**segura(mao_t=(98,20)))
tp=dict(fundo='temporal_praia',tela=chuva(lambda a:1.,150))
ce.CEN['temporal_praia']=lambda:[ce.ceu(((40,46,74),(78,86,116),(130,136,150)),None,tuple((*n,(92,98,124),(50,54,82)) for n in((-460,-820,1.7),(260,-900,2.),(500,-560,1.2)))),*ce.CEN['praia']()[1:]]
ep('39','39-areia',('praia','temporal_praia'),'Dois homens fizeram casa. Um deles fez questão da vista pro mar.',('DOIS HOMENS FIZERAM CASA.','UM QUERIA VISTA PRO MAR.',6),P,[
 ('v','Terminei a minha!','proud, cheerful','bater palmas'),
 ('o','Eu ainda tô cavando.','calm, working',('falar',pa)),
 ('v','Cavando pra quê?','amused','não sei'),
 ('o','Pra chegar na rocha.','simple',('falar',pa)),
 ('v','A areia é bem mais macia!','giving friendly advice',('ensinar',feliz)),
 ('o','É.','dry',('parado',dict(pa,**seco)),None,dict(antes=.35,depois=.45,mudo=True,sons=[('@+.4',grilo,.35)])),
 ('v','E eu fiz em dois dias!','proud','apontar para si'),
 ('o','Dá pra ver.','looking the house over, polite',('olhar ao longe',{}),((-120,1.3,1420),(-160,1.4,1440)),dict(com='ov',antes=.2,depois=.45,mudo=True,tras=[])),
 ('v','E tem vista pro mar!','selling it','apontar'),
 ('o','O mar também tem vista pra você.','gentle warning','apontar',None,dict(antes=.2,depois=.3,mudo=.3)),
 ('v','Que nuvem é aquela?','curious','olhar ao longe',None,dict(sons=[(.2,tamb,.7)],**tp)),
 ('o','Entra na minha.','urgent, kind','chamar: venha',None,tp),
 ('v','Não precisa! A minha tá bem fir...','confident, cut off suddenly',('falar',feliz),None,dict(depois=0,**tp)),
 ('-','',None,None,((-300,1.35,1440),(-300,1.45,1460)),dict(com='',sem='c',dur=1.8,mudo=True,tras=[mundo(casinha((232,196,140),(196,120,80),1.,lambda a:-75*min(1,max(0,a-.45)*1.6)**2),lambda a:-330-420*max(0,a-.7)**2,-30)],frente=[mundo(ondas_(0,(60,120,150),50,1.4),0,lambda a:420-560*math.sin(min(3.14,a*1.75)))],sons=[(.1,tamb,1.),(.5,baque,1.),(1.,som.agua,1.)],treme=[(.2,20),(.6,24)],**tp)),
 ('v','Oi.','tiny, soaked, holding a doorknob',('parado',dict(MA,sob_ang=.8)),((-130,2.3,1800),(-130,2.4,1830)),dict(com='v',antes=.6,depois=.4,mudo=True,frente=[mundo(goteira,-130,20)],sem='c',**tp)),
 ('o','Cadê a casa?','already knowing',('parado',seco),None,dict(sem='c',**tp)),
 ('v','Foi morar no mar.','processing it',('falar',dict(MA,sob_ang=.8)),None,dict(antes=.2,depois=.4,mudo=True,frente=[mundo(goteira,-130,20)],sem='c',**tp)),
 ('o','Entra. Mas tira a sandália.','warm host','chamar: venha',None,dict(sem='c',**tp)),
 ('v','Por quê?','sniffling',('parado',dict(MA,sob_ang=.8)),None,dict(frente=[mundo(goteira,-130,20)],sem='c',**tp)),
 ('o','Aqui não entra areia.','satisfied, deadpan',('não',dict(palp=.6,sorriso=.7)),None,dict(antes=.35,depois=1.,mudo=True,sons=[('@3+.45',dig,.9)],sem='c',**tp))],
 abre=dict(cam=((10,1.02,1380),(10,1.12,1400)),mv=dict(v='olhar ao longe',o=('falar',pa))),tras=[ro,co],estilo='alegre',bpm=106)
