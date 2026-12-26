"""O sol parou (Josue 10:12-14). A graca e o sono do vizinho; o milagre e tratado com respeito."""
from base import *
import skia
def sem_sol():V=ce.vale();V[0]=ce.ceu(((64,132,176),(150,196,200),(250,224,170)),sol=None);return V
CEN['campo']=sem_sol
J,Q,K='Josué','Pastor','Menino'
sol=mundo(sol_(),-40,-560,k=.95);tv=lambda c,p:travesseiro(c,p)
tr=dict(mf=tv,mao_f=(-52,84),ang_f=90,dedos_f=SEG,cam_f=1);so=dict(tr,palp=.5,sob_ang=.8)
P=dict(p=dict(n=Q,x=-150,y=10,k=so,sempre=1),j=dict(n=J,x=150,y=0,esp=True,k=dict(sorriso=.6)))
def desce(c,cam,a,u):
    """o sol se poe atras dos morros: recorta pelo contorno do morro do fundo"""
    X=np.linspace(-900,900,90);Y=-150-210*(.5+.3*np.sin(X*.0034+3)+.2*np.sin(X*.009+6))+MORRO;P=skia.Path();P.moveTo(-900,-3000);[P.lineTo(float(x),float(y)) for x,y in zip(X,Y)];P.lineTo(900,-3000);P.close()
    c.save();m=c.getTotalMatrix();cam.poe(c);c.clipPath(P,skia.ClipOp.kIntersect,True);c.setMatrix(m);mundo(sol_(),-40,lambda a:-560+560*min(1,max(0,a-.9)/.75)**1.6,k=.95)(c,cam,a,u);c.restore()
MORRO=0
C=conversa(P,[
 ('abre','z1',((-20,1.15,1340),(-20,1.35,1400)),dict(p=('bocejar',tr),j=('olhar ao longe',{})),dict(antes=.05,depois=.15,tela=abertura(('JOSUÉ OROU E O SOL PAROU.',0),('O VIZINHO ACORDAVA CEDO.',2.),tam=60),sons=[(0,plim,.6),(.1,brilho,.4)])),
 ('dez','p1','P!',dict(p=('gritar',tr)),dict(t=1.,treme=[(1.,12)])),
 ('sei','j1','J',dict(j=('sim',dict(sorriso=.9,sob_ang=.6))),dict(depois=.25)),
 ('cade','p2','P',dict(p=('não sei',tr)),{}),
 ('orei','j2',((110,1.5,1420),(110,1.7,1480)),dict(j='apontar para o céu'),dict(com='j',depois=.35,mudo=.3,sons=[(0,brilho,.6)],frente=[feixe(.4)])),
 ('amem','p3','P',dict(p=('mão no coração',tr)),dict(depois=.2)),
 ('batalha','j3','J',dict(j='parado'),dict(depois=.2)),
 ('filho','p4','D',dict(p=('falar',tr)),{}),
 ('vinte','p5','P',dict(p=('suspirar',dict(tr,palp=.35))),dict(antes=.3,depois=.3,mudo=.3)),
 ('pai','k1',((-60,1.5,1430),(-20,1.6,1450)),dict(p=('virar para olhar',tr),j=None),dict(frente=[A(K,'correr',lambda a:-430+230*a,70)],depois=.35,sons=[(q,som.passo_,.5) for q in np.arange(0,2.4,.17)])),
 ('galo','p6','P',dict(p=('enxugar a lágrima',dict(tr,lagrima=.5))),dict(depois=.75,mudo=True,sons=[(0,triste,.3),('p6:9+.7',dig,.6)])),
 ('pouco','j4','J',dict(j=('acolher',dict(sorriso=.9))),{}),
 ('quanto','p7','P',dict(p=('parado',dict(tr,palp=.4,sob_ang=-.7))),dict(depois=.15)),
 ('dia','j5','J',dict(j=('não sei',dict(sorriso=.9,sob_ang=.8))),dict(antes=.35,depois=.3,mudo=True)),
 ('chora','','P',dict(p=('chorar',dict(tr,lagrima=1.))),dict(dur=1.4,mudo=True,sons=[(0,triste,.5)])),
 ('pronto','j6',((0,1.35,1400),(0,1.4,1410)),dict(j='louvar',p=('susto',tr)),dict(depois=.75,tras=[desce],tela=noite(lambda a:min(1,max(0,(a-1.2)/.45))),sons=[(1.,som.vento,.8),(1.6,plim,.5)])),
 ('boa','p8','P',dict(p=('bocejar',dict(tr,palp=.25))),dict(depois=.5,mudo=.4,tela=noite(),luz=(120,140,220,70))),
 ('nao','p9','P!',dict(p=('não',dict(tr,palp=1.1,sob_ang=1.2))),dict(antes=1.35,t=2.4,depois=.5,mudo=True,tela=noite(lambda a:1-min(1,a/.9)),sons=[(.25,som.galo if hasattr(som,'galo') else som.susto_,.8)],treme=[(2.4,16)]))],
 tras=[])
for c_ in C:
    if c_.nome not in('pronto','boa','nao'):c_.atores.insert(0,sol)
roda('16','16-sol',dict(p=p_(Q,AZ),j=p_(J,AM),k=p_(K,VD)),C,'campo',estilo='alegre',bpm=96,tom_=2)
