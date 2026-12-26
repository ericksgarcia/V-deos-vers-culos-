"""Davi na entrevista com Saul (1 Samuel 16:14-23; 17:34-37)."""
from base import *
S_,D_='Rei Saul','Davi pastor'
cur=lambda c,p:(c.scale(.8,.8),papel('CURRÍCULO','DAVI')(c,p));ler=dict(mt=cur,**segura(mao_t=(84,52),ang_t=-60))
mes=mundo(balcao(270,150,'VAGAS'),182,38)
P=dict(s=dict(n=S_,x=190,y=-16,esp=True,k=ler,sempre=1,na_frente=[mes]),v=dict(n=D_,x=-190,y=16,k=dict(sorriso=.7),pe=lambda z:1040+z*300))
C=conversa(P,[
 ('abre','z1',((0,1.35,1390),(0,1.55,1440)),dict(s=('ler o pergaminho',dict(obj_f=0.,obj_t=0.)),v='acenar'),dict(antes=.05,depois=.15,tela=abertura(('ANTES DE SER REI, DAVI FEZ',0),('ENTREVISTA DE EMPREGO.',1.7),tam=58),sons=[(0,plim,.6)])),
 ('exp','s1','S',dict(s=('falar',{**ler,**seco})),{}),
 ('ovelha','d1','V',dict(v='parado'),dict(depois=.2)),
 ('vendia','s2 d2',((0,1.65,1470),(0,1.75,1500)),dict(v='não'),dict(depois=.2)),
 ('desafio','s3','S',dict(s=('falar',{**ler,**seco})),{}),
 ('leao','d3','V',dict(v='parado'),dict(antes=.2,depois=.4,mudo=.4)),
 ('figur','s4','S',dict(s=('sim',dict(ler,sorriso=.9,palp=.8))),dict(depois=.2)),
 ('juba','d4',((-190,2.2,1700),(-180,2.5,1790)),dict(v='puxar a rede'),dict(com='v',depois=.4,mudo=.3)),
 ('cade','s5','S',dict(s=('medo',{})),dict(antes=.3)),
 ('saiu','d5','V',dict(v=('mão no coração',dict(sob_ang=.7,sorriso=.1))),dict(antes=.25,depois=.6,mudo=True,sons=[('d5:2+.4',dig,.6)])),
 ('depois','s6','S',dict(s=('sussurrar',dict(palp=1.1))),{}),
 ('urso','d6','V',dict(v='falar'),dict(depois=.1)),
 ('proc','d7',((-190,2.7,1850),(-190,2.95,1920)),dict(v=('parado',dict(sorriso=.9,palp=.85))),dict(com='v',antes=.3,depois=.45,mudo=True)),
 ('harpa','s7 d8',((0,1.65,1470),(0,1.8,1510)),dict(s=('falar',{}),v='sim'),dict(depois=.2,sons=[('s7',tamb,.4)])),
 ('cinco','s8','S',dict(s=('ler o pergaminho',dict(obj_f=0.,obj_t=0.,**ler))),{}),
 ('sentado','d9',((-190,2.3,1720),(-60,1.75,1560)),dict(v=('olhar ao longe',dict(sorriso=1.)),s=None),dict(antes=.2,depois=.6,mudo=.3,sons=[(0,brilho,.5)])),
 ('cadeira','s9','S!',dict(s=('virar para olhar',dict(palp=.5,sob_ang=-1.))),dict(t=1.5,sons=[(1.5,tamb,.8)],depois=.3,mudo=True)),
 ('nada','d10','V',dict(v=('não',dict(sorriso=1.4,palp=1.1))),dict(antes=.35,depois=.75,mudo=True,sons=[('d10:1+.45',dig,.9)]))])
roda('18','18-davi',dict(s=p_(S_,AZ,semi=-.6),d=p_(D_,AM,semi=1.8)),C,'trono',estilo='marcha',bpm=104)
