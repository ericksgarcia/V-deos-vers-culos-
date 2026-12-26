"""Elias e o corvo entregador (1 Reis 17:2-6)."""
from base import *
E='Elias'
def cv(tr=0.,x=165):return[mundo(rocha(0),x+6,-6,k=.72),mundo(corvo_(lambda a:min(1,VOZ[0]*1.5),True,lambda a:tr),x,-92,k=1.75)]
P=dict(e=dict(n=E,x=-150,y=10),c=dict(d=lambda *a:None,x=165))
RC=((150,2.15,1720),(150,2.32,1770));RP=((140,2.6,1870),(140,3.,1990))
def L(nome,f,cam,mv='parado',tr=0.,x=165,**o):return(nome,f,cam,dict(e=mv),dict(o,tras=[*cv(tr,x+95 if cam in('E','E!') else x),*o.get('tras',())]))
C=conversa(P,[
 L('abre','z1',((-10,1.5,1420),(0,1.7,1470)),'olhar ao longe',x=165,antes=.05,depois=.15,tela=abertura(('TODO DIA, UM CORVO LEVAVA',0),('COMIDA PRO PROFETA ELIAS.',1.6),tam=58),sons=[(0,plim,.6),(.4,som.vento,.6)]),
 L('entrega','c1',RC,com=''),
 L('sou','e1','E','levantar' if 0 else 'acenar'),
 L('pao','c2',RC,com='',depois=.1),
 L('denovo','e2','E',('pensar',dict(sob_ang=.7,sorriso=-.2)),antes=.25,depois=.45,mudo=True),
 L('volta','c3',RP,com='',depois=.15),
 L('salada','e3','E','não sei',depois=.4),
 L('corvo','c4',RP,com='',antes=.45,depois=.35,mudo=True,sons=[(.05,grilo,.35)]),
 L('fruta','e4','E',('sussurrar',dict(sorriso=.9,sob_ang=.8)),depois=.15),
 L('CORVO','c5',((150,2.1,1700),(135,3.1,2010)),com='',tr=.4,treme=[('c5:3',10)],depois=.3),
 L('pedaco','e5','E',('ler o pergaminho' if 0 else 'parado',dict(palp=.6,sob_ang=-.5,mt=lambda c,p:(c.scale(.9,.9),prato(c,p)),**segura(mao_t=(92,10),ang_t=-10))),antes=.6,depois=.4,mudo=True),
 L('dificil','c6',RP,com='',tr=1.,antes=.5,depois=.5,mudo=True,sons=[('c6+1.3',dig,.6)]),
 L('devo','e6','D','mão no coração'),
 L('pago','c7',RC,com='',depois=.25,mudo=.4,sons=[(0,brilho,.5)]),
 L('bom','e7','E','louvar',depois=.2,mudo=.4,frente=[feixe(.45)]),
 L('surpresa','c8',RC,com='',depois=.1),
 L('oque','e8','E!',('pular',dict(sorriso=1.6,palp=1.2)),t=.5),
 L('fim','c9',RP,com='',antes=.7,depois=.75,mudo=True,sons=[('c9:3+.45',dig,.9)])])
roda('17','17-corvo',dict(e=p_(E,AM),c=dict(ator=None,cor=AZ,vel=1.22,semi=-1.,pausa=.3)),C,'deserto',estilo='deserto',bpm=100)
