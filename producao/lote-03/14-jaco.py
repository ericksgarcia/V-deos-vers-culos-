"""Jaco finge ser Esau (Genesis 27). A piada e o plano ruim."""
from base import *
J,I,E='Jacó','Isaque','Filho pródigo'
fi={E:{**ELENCO[E],'cab':(150,62,30),'cab_l':(210,104,54),'barba':1.,'barba_e':None,'cabelo':'longo','sobr':1.5,'tunica':(120,88,58),'tun_s':(70,46,36)},I:{**ELENCO[I],**{k:ELENCO['Abraão'][k] for k in('cab','cab_l')},'barba':1.,'barba_e':None,'idade':1}}
pl=dict(mf=pelo,mt=pelo);ceg=dict(palp=.12,olhar=(0,0))
P=dict(j=dict(n=J,x=-150,y=10,k=dict(sorriso=.5)),i=dict(n=I,x=150,y=0,esp=True,k=ceg,sempre=1))
C=conversa(P,[
 ('abre','z1',((-30,1.55,1430),(-90,1.75,1490)),dict(j=('andar pé ante pé',pl)),dict(antes=.05,depois=.15,x_j=anda(-420,-150,3.4),tela=abertura(('JACÓ COLOU PELO DE CABRITO',0),('PRA ENGANAR O PAI CEGO.',1.4),tam=58),sons=[(0,plim,.6)])),
 ('sou','j1','D',dict(j=('falar',pl),i='virar para olhar'),{}),
 ('voz','i1','I',dict(i='pensar'),{}),
 ('agora','j2','J',dict(j=('não sei',dict(pl,sorriso=.9))),dict(depois=.1)),
 ('pega','i2','I',dict(i=('parado',dict(sob_alt=.7))),dict(antes=.4,depois=.25,mudo=True)),
 ('dele','j3','J',dict(j=('sim',pl)),dict(depois=.3)),
 ('braco','i3','D',dict(i=('acolher',{}),j=('medo',pl)),{}),
 ('piora','i4',((10,2.3,1800),(20,2.55,1880)),dict(j=('parado',dict(pl,mao_t=(150,-10),ang_t=0,cot_t=1,cam_t=1,sob_ang=.8,sorriso=.8)),i=('impor as mãos',ceg)),dict(antes=.6,depois=.4,mudo=.3,com='ij',sons=[(.1,som.raspa,.35)])),
 ('rabo','i5','I!',dict(i='susto'),dict(t=1.,treme=[(1.,14)],sons=[(1.,susto,.5)])),
 ('moda','j4','J',dict(j=('sim',dict(pl,palp=1.2,sorriso=.9))),dict(antes=.25,depois=.5,mudo=True)),
 ('cacou','i6','D',dict(i='pensar',j=('acenar',pl)),{}),
 ('entreg','j5','J',dict(j=('não sei',dict(pl,sob_alt=.6))),dict(depois=.45,mudo=.4)),
 ('bee','i7','I',dict(i=('parado',dict(sob_ang=-.5))),dict(antes=.45,depois=.35,mudo=True)),
 ('fome','j6','J!',dict(j=('susto',pl)),dict(t=.15,depois=.25)),
 ('esau','e1',((-40,1.45,1410),(-40,1.6,1450)),dict(j=('susto',pl),i='virar para olhar'),dict(x_j=-10,tras=[A(E,'acenar',lambda a:-560+310*min(1,a/.5),-20,1.1)],treme=[(.5,18)],sons=[(.5,baque)])),
 ('quem','i8','I',dict(i='olhar em volta'),dict(depois=.1)),
 ('esse','j7','J',dict(j=('apontar',dict(pl,sorriso=1.2))),dict(depois=.2,mudo=.3,sons=[('j7:2',plim,.4)])),
 ('jaco','e2',((-120,2.4,1880),(-120,3.1,2120)),{},dict(com='',tras=[A(E,'raiva',-120,-20,1.1)],treme=[(.1,14)],sons=[(.05,susto,.5)])),
 ('imita','i9',((0,1.6,1450),(10,1.8,1510)),dict(i='gritar',j=('rir',pl)),dict(x_j=-60,tras=[A(E,'susto',-250,-40,1.1)],depois=.55,treme=[(0,12),('i9:3',14)],sons=[('i9:6+.4',dig,.8)]))])
roda('14','14-jaco',dict(j=p_(J,AM),i=p_(I,AZ),e=p_(E,LJ)),C,'tenda',fi,estilo='malandra',bpm=100,tom_=-2)
