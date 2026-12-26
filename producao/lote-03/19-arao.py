"""Arao explica o bezerro (Exodo 32:1-24). O alvo e a desculpa de Arao."""
from base import *
M,R_a,I='Moisés','Arão','Miriã'
bz=lambda x=20,k=1.:mundo(bezerro('ARÃO'),x,-70,k=k)
P=dict(m=dict(n=M,x=-200,y=14,k=dict(palp=.6,sob_ang=-.6)),a=dict(n=R_a,x=215,y=6,esp=True,k=dict(sorriso=.9,sob_ang=.7)))
BZ=((-40,2.3,1700),(-40,2.6,1790))
C=conversa(P,[
 ('abre','z1',((0,1.2,1350),(0,1.4,1400)),dict(m='andar com cajado',a='dançar'),dict(antes=.05,depois=.2,x_m=anda(-560,-200,3.2),tela=abertura(('MOISÉS SAIU POR 40 DIAS.',0),('O IRMÃO FICOU CUIDANDO.',1.9),tam=62),sons=[(0,plim,.6),('z1:8',som.raspa,.6)])),
 ('oque','m1','M',dict(m='parado'),dict(depois=.2,mudo=.4)),
 ('isso','a1','A',dict(a=('olhar em volta',dict(sorriso=1.2))),dict(depois=.2)),
 ('ISSO','m2',((-60,1.7,1480),(-60,1.95,1550)),dict(m='apontar',a=None),dict(depois=.35,mudo=True,sons=[(0,tamb)])),
 ('boi','a2','A',dict(a=('não sei',dict(sorriso=1.3))),dict(depois=.35,mudo=.4)),
 ('fogo','a3','D',dict(a='falar'),dict(depois=.2)),
 ('sozinho','m3','M',dict(m='parado'),dict(antes=.4,depois=.1,mudo=True)),
 ('soz','a4','A',dict(a=('sim',dict(sorriso=1.4))),{}),
 ('chifre','m4',BZ,{},dict(com='',depois=.15,mudo=True)),
 ('capri','a5','A',dict(a=('bater palmas',dict(sorriso=1.3))),{}),
 ('nome','m5',((20,2.7,1560),(20,3.3,1620)),{},dict(com='',depois=.4,mudo=True,sons=[('m5:3',tamb,.7)])),
 ('coinc','a6','A',dict(a=('susto',dict(sorriso=1.2))),dict(antes=.4,depois=.4,mudo=True)),
 ('quarenta','m6','D',dict(m='gritar',a='medo'),dict(treme=[('m6:0',14),('m6:5',20)],sons=[('m6:0',susto,.5)])),
 ('planta','a7','A!',dict(a=('apontar',dict(sorriso=1.4))),dict(t=1.6,depois=.45,sons=[('a7:9+.4',dig,.6)])),
 ('ouro','m7','M',dict(m=('pensar',{})),dict(depois=.25)),
 ('brinco','i1',((40,1.5,1430),(20,1.65,1470)),dict(m='virar para olhar',a='susto'),dict(frente=[A(I,'olhar em volta',lambda a:-520+430*min(1,a/1.1),70)],depois=.3,mudo=.4)),
 ('zoom','',((-10,3.2,1960),(-10,4.6,2360)),{},dict(com='',dur=1.1,mudo=True,sons=[(0,tamb),(.55,plim,.6)])),
 ('denovo','a8','A',dict(a=('pensar',dict(sorriso=1.1,sob_alt=.6))),dict(antes=.3,depois=.8,mudo=True,sons=[('a8:9+.5',dig,.9)]))],
 tras=[bz()])
roda('19','19-arao',dict(m=p_(M,AM,semi=-.5),a=p_(R_a,AZ),i=p_(I,RS)),C,'deserto',estilo='deserto',bpm=104,tom_=2)
