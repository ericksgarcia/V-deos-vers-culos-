"""Noe e o vizinho (Genesis 6 e 7; 2 Pedro 2:5). O teimoso e o vizinho; o aviso de Noe e serio."""
from base import *
N,V='Noé','Zaqueu'
arca=mundo(casco(),60,-70,k=1.05);ele=lambda x=-420,k=.8:mundo(elefante,x,-40,k=k)
P=dict(n=dict(n=N,x=150,y=0,esp=True,m='parado'),v=dict(n=V,x=-150,y=10,z=1.02))
C=conversa(P,[
 ('abre','z1',((60,.74,1190),(0,1.35,1370)),dict(n='atirar com força',v=('andar apressado',dict())),dict(antes=.05,depois=.15,x_v=anda(-560,-150,2.6),tela=abertura(('NOÉ FEZ UM BARCO NO SECO.',0),('O VIZINHO FOI RECLAMAR.',2.1),tam=62),sons=[(0,plim,.6)]+[(q,baque,.4) for q in(.5,1.4,2.3)])),
 ('elef','v1','D',dict(v='falar'),{}),
 ('qual','n1','N',dict(n=('virar para olhar',{})),dict(depois=.45,mudo=.3)),
 ('quintal','v2','V',dict(v='raiva'),{}),
 ('so','n2','N',dict(n='susto'),{}),
 ('como','v3','V',dict(v=('pensar',dict(sob_ang=-.6))),dict(depois=.1)),
 ('poco','v4','V!',dict(v='gritar'),dict(t=.7,sons=[(.7,susto,.5)],treme=[(.7,16)])),
 ('bom','n3','D',dict(n='bater palmas',v='cobrir o rosto'),dict(depois=.2)),
 ('mar','v5',((-60,1.35,1400),(-40,1.5,1440)),dict(v='apontar',n='parado'),{}),
 ('sei','n4','N',dict(n=('sim',seco)),dict(depois=.2)),
 ('levar','v6','V',dict(v=('não sei',dict(sorriso=1.2,palp=.7))),{}),
 ('vem','n5','N',dict(n=('falar',seco)),dict(depois=.55,mudo=True)),
 ('onde','v7','V',dict(v=('parado',dict(sob_alt=.8,palp=1.1))),dict(antes=.2,depois=.1,mudo=True)),
 ('aqui','n6','N',dict(n=('parado',seco)),dict(antes=.25,depois=.75,mudo=True,sons=[('n6+.5',tamb,.8)])),
 ('chamei','n7','D',dict(n='chamar: venha',v='susto'),dict(treme=[('n7:3',10)])),
 ('churras','v8','V!',dict(v='não sei'),dict(t=.8,depois=.35,sons=[(1.5,dig,.6)])),
 ('pingo','v9',((-150,2.6,1930),(-150,2.9,2030)),dict(v=('olhar em volta',dict(sob_alt=.8))),dict(antes=.7,depois=.45,mudo=True,sons=[(.25,som.agua,.25)],tela=chuva(lambda a:.03))),
 ('entra','n8','D',dict(n='acolher',v='olhar ao longe'),dict(depois=.3,mudo=.3,tela=chuva(lambda a:.25),sons=[(0,som.agua,.3)])),
 ('garoa','v10','V',dict(v=('não',dict(palp=.7,sorriso=.6))),dict(depois=.9,mudo=True,tela=chuva(lambda a:min(1.6,.3+a*.45)),sons=[(0,lambda:som.agua(3.4),.5),('v10:3+.8',lambda:som.tremor(1.4),.9)]))],
 tras=[arca,ele()])
roda('12','12-noe',dict(n=p_(N,AM),v=p_(V,AZ)),C,'vale',estilo='alegre',bpm=104)
