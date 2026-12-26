"""A mula de Balaao (Numeros 22:21-35)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
B,AN='Isaías','Miguel'
mu=mundo(mula(),-130,10,k=1.12)
P=dict(m=dict(voz='maquina',cor=AM,x=30,y=0,d=mu,pe=lambda z:1040+z*320,z=.86),b=dict(n=B,voz='nobre',cor=LJ,x=180,y=16,esp=True),v=dict(n=B,voz='nobre',cor=LJ,x=0,y=17),a=dict(n=AN,voz='velho',x=235,y=0,esp=True,k=dict(sob_ang=-.4,mt=espada_g,**segura(mao_t=(112,10),ang_t=-60))))
MB=((30,1.42,1430),(40,1.52,1450))
ep('34','34-mula','deserto','A mula do profeta empacou três vezes. E ela tinha um bom motivo.',('A MULA EMPACOU 3 VEZES.','ELA TINHA UM BOM MOTIVO.',6),P,[
 ('b','Anda!','bossy, irritated prophet','apontar',MB,dict(com='mb')),
 ('m','Não.','bored deep donkey voice, deadpan',None,'M',dict(antes=.3,depois=.3,mudo=True)),
 ('b','Anda LOGO!','louder','gritar','B!',dict(t=.4)),
 ('m','O que foi que eu te fiz?','hurt but calm',None),
 ('b','Você tá me fazendo de bobo!','furious','raiva'),
 ('m','Moço, você tá discutindo com uma mula.','slow, tired',None,None,dict(antes=.2,depois=.3)),
 ('-','',None,None,((180,2.4,1830),(180,2.6,1890)),dict(com='b',dur=1.7,mudo=True,mv=dict(b=('parado',dict(palp=lambda t:.8+.5*min(1,max(0,t-.7)*3),sob_alt=lambda t:min(1,max(0,t-.7)*3)))),sons=[(.2,grilo,.5)])),
 ('m','Demorou, né?','dry',None,None,dict(depois=.2,mudo=True)),
 ('b','Você FALA?!','screaming','susto','B!',dict(t=.25,sons=[(0,susto,.6)])),
 ('m','Em todos esses anos, eu já parei assim?','patient, like a therapist',None),
 ('b','Nunca.','admitting','não'),
 ('m','E hoje, três vezes. O que isso te diz?','leading him to the answer',None),
 ('b','Que você tá cansada?','sincere guess',('pensar',{}),None,dict(antes=.4,depois=.5,mudo=True,sons=[('@3+.4',dig,.5)])),
 ('m','Olha pra trás, profeta.','resigned sigh',None,None,dict(depois=.2)),
 ('v','Ah.','tiny, terrified',('parado',dict(palp=1.4,sob_alt=1.,sorriso=-.6)),((110,1.6,1460),(130,1.75,1500)),dict(com='va',antes=.6,depois=.4,mudo=True,frente=[feixe(.6)],sons=[(.1,brilho,.6)],treme=[('@0',8)])),
 ('m','É. Ah.','flat echo',None,None,dict(antes=.15,depois=.35,mudo=True)),
 ('b','Desculpa. Você salvou a minha vida.','humbled, sincere',('mão no coração',do),MB,dict(com='mb',mudo=.5)),
 ('m','Eu aceito em cenoura.','businesslike',None,None,dict(antes=.4,depois=1.,mudo=True,sons=[('@3+.45',dig,.9)]))],
 abre=dict(cam=((30,1.15,1370),(30,1.3,1400)),mv=dict(b='empurrar',v=None,a=None)),estilo='deserto',bpm=104)
