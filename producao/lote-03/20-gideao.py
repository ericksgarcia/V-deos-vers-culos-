"""Gideao e os trezentos (Juizes 7). A graca e o medo do soldado; a confianca de Gideao esta certa."""
from base import *
G,S_='Gideão','Tiago'
fi={S_:{**ELENCO[S_],'chapeu':'elmo','cabelo':'curto'}}
tp=lambda n,**k:mundo(tropa(n,**k),0,-70)
P=dict(g=dict(n=G,x=-160,y=6,k=dict(sorriso=.6)),s=dict(n=S_,x=160,y=12,esp=True))
def L(nome,f,cam,mv,n=9,**o):return(nome,f,cam,mv,dict(o,tras=o.pop('tras',[tp(n)])))
jr=lambda k=1.:lambda c,p:(c.scale(k,k),jarro_tocha(c,p));cn=lambda c,p:(c.scale(.8,.8),corneta(c,p))
C=conversa(P,[
 L('abre','z1',((0,1.2,1350),(0,1.35,1390)),dict(g='olhar ao longe',s=('acenar',{})),26,antes=.05,depois=.2,tela=abertura(('GIDEÃO TINHA 32 MIL SOLDADOS.',0),('DEUS ACHOU MUITO.',2.4),tam=60),sons=[(0,plim,.6),(.1,som.tambor,.6)]),
 L('medo','g1',((-60,1.6,1450),(-60,1.75,1490)),dict(g='gritar'),26,depois=.15),
 L('vao','',((0,1.25,1360),(0,1.25,1360)),dict(g='parado',s='susto'),dur=1.5,tras=[mundo(tropa(26,anda=520.,foge=True),0,-70)],sons=[(0,lambda:som.tremor(1.3),.8)]+[(q,som.passo_,.5) for q in np.arange(0,1.4,.1)],treme=[(q,6) for q in(.1,.4,.7,1.)]),
 L('embora','s1','S',dict(s='sussurrar'),9,antes=.3,mudo=True),
 L('sobrou','g2 s2','D',dict(g='falar',s=('suspirar',dict(sorriso=.6))),9),
 L('ainda','g3','G',dict(g=('não',dict(palp=.8))),9,depois=.3,mudo=.4),
 L('pra','s3','S!',dict(s='susto'),9,t=.8,treme=[(.8,16)],sons=[(.8,susto,.5)]),
 L('agua','g4 s4','D',dict(g='apontar',s='não'),9,depois=.25),
 L('passei','s5','S',dict(s=('beber',dict(sorriso=1.))),9,antes=1.,sons=[(.2,som.agua,.5)]),
 L('trez','g5','G',dict(g='bater palmas'),3,depois=.2),
 L('quantos','s6','S',dict(s=('falar',dict(palp=.9,sorriso=.4))),3),
 L('gafa','g6','G',dict(g=('não sei',dict(sorriso=.8))),3,depois=.4,mudo=.3,sons=[('g6:1+.3',grilo,.35)]),
 L('numero','s7','S!',dict(s='medo'),3,t=.6,treme=[(.6,12)]),
 L('conta','g7','G',dict(g=('não',dict(sorriso=.7))),3,depois=.2),
 L('espada','s8','S',dict(s=('bater palmas',dict(sob_ang=1.,sorriso=.9))),3),
 L('jarro','g8',((-160,2.,1640),(-160,2.2,1700)),dict(g=('parado',dict(mt=jr(.9),mf=cn,mao_t=(98,-14),ang_t=-60,dedos_t=SEG,cam_t=1,cot_t=1,mao_f=(40,10),ang_f=-30,dedos_f=SEG,cot_f=1,cam_f=1,sorriso=1.2))),3,com='g'),
 L('um','s9','S',dict(s=('parado',dict(palp=.7,sob_ang=0.,sorriso=-.5))),3,antes=.55,depois=.45,mudo=True),
 L('tocha','g9',((-160,2.3,1760),(-160,2.7,1880)),dict(g=('erguer o cálice',dict(mt=jr(.9),sorriso=1.5))),3,com='g',depois=.25,sons=[(0,som.fogo if hasattr(som,'fogo') else plim,.6)]),
 L('fim','s10','S',dict(s=('sussurrar',dict(sob_ang=1.4,palp=1.1,mao_t=(80,-110),ang_t=-95,dedos_t=AP,cam_t=1,cot_t=1))),3,antes=.5,depois=.8,mudo=True,sons=[('s10:6+.5',dig,.9)])])
roda('20','20-gideao',dict(g=p_(G,AM),s=p_(S_,AZ)),C,'vale',fi,estilo='marcha',bpm=112,tom_=2)
