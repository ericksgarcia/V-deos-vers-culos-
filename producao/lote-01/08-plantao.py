"""Plantao do Egito (Exodo 8 a 10)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../personagens2d")
from objetos import *;from filme import *
R,F,M='Marta','Faraó','Moisés';rs,am,cz,vd=(255,176,206),(255,214,74),(200,230,255),(190,246,140)
mic=dict(mt=microfone,**segura(mao_t=(56,-44),ang_t=-80))
def micsapo(c,p,a):microfone(c,p);c.translate(6,-46);c.scale(.5,.5);sapo_()(c,p,a)
nacabeca=lambda x,y,t=0,k=.7,**z:mundo(lambda c,p,a:a>=t-.2 and sapo_(**z)(c,p,a),x,lambda a:queda(y,t,260,.2)(a),k=k)
fala_=lambda t0,d:(lambda a:max(0,S((a-t0)*19))*(t0<a<t0+d))
FI={R:{**ELENCO[R],'fone':1}}
FX=lambda s,**k:faixa_tv(s,**k)
Filme('08','08-plantao',dict(r=dict(ator=R,cor=rs,semi=.8,vel=1.12),f=dict(ator=F,cor=am,semi=-.8),m=dict(ator=M,cor=cz,semi=-1.),s=dict(ator=None,cor=vd,semi=-3.5,vel=1.05)),[
 Cena('vivo',['r1'],[A(F,'correr',anda(-460,460,1.9),-60,.8,desde=.3),mundo(sapos(9,900,-30,40,3,.55),0,0),A(R,'gritar',0,30,mt=micsapo,**segura(mao_t=(70,-30),ang_t=-80)),nacabeca(-6,-470,.32),mundo(sapos(5,900,90,170,5,.8),0,0)],((0,1.8,1470),(0,2.05,1550)),antes=.1,tela=FX('SAPOS TOMAM O EGITO'),leg_y=1400,sons=[(0,som.sapo),(.32,som.sapo),(.32,som.estalo),(.7,som.sapo,.6)],treme=[(.32,14)]),
 Cena('muito',['r2'],[mundo(sapos(30,1300,-110,-20,8,.36),0,0),A(R,'susto',0,0,**mic),mundo(sapos(26,1200,30,330,9,.7),0,0)],((0,2.,1500),(0,1.35,1300)),depois=.4,tela=FX('SAPOS TOMAM O EGITO'),leg_y=1400,sons=[(q,som.sapo,.7) for q in(0,.2,.33,.6,.75,1.)]),
 Cena('palavra',['r3'],[mundo(sapos(8,900,-60,-10,4,.5),0,0),A(R,'correr',anda(-280,-60,1.2),10,**mic),A(F,'susto',170,0,esp=True),mundo(sapos(5,800,90,180,6,.7),0,0)],((-40,1.8,1480),(40,2.,1530)),sons=[(q,som.passo_,.6) for q in np.arange(.05,1.1,.2)]),
 Cena('controle',['f1'],[A(F,'ensinar',0),nacabeca(-4,-505,-1,.62),mundo(sapos(3,520,60,150,7,.8),0,0)],((0,2.2,1690),(0,2.5,1790)),mudo=.5,placa=('"SOB CONTROLE"','f1:4',255,100),sons=[('f1:4+.4',som.sapo)]),
 Cena('coroa',['r4'],[A(R,'apontar',-120,**{}),A(F,'parado',130,esp=True),nacabeca(134,-505,-1,.62)],((0,1.95,1530),(40,2.2,1620))),
 Cena('decor',['f2'],[A(F,'não',0,olhar=(.2,-.2)),nacabeca(-4,-505,-1,.62)],((0,2.6,1860),(0,2.9,1960)),antes=.3,depois=.5,mudo=True,sons=[('f2:1+.6',som.sapo,.9)]),
 Cena('povo',['m1'],[A(M,'falar',-120,obj_f=2.),A(F,'suspirar',135,esp=True),nacabeca(139,-500,-1,.62),mundo(sapos(9,900,40,170,12,.7),0,0)],((0,1.9,1510),(-30,2.1,1590)),mudo=.5),
 Cena('deixo',['f3'],[A(F,'gritar',0),mundo(sapos(12,900,40,190,12,.75),0,lambda a:-1500*max(0,a-.75)**2*4)],((0,2.,1550),(0,2.2,1610)),depois=.3,sons=[('f3',som.susto_,.4),(.9,som.estalo),(1.,som.vento)]),
 Cena('mudei',['f4'],[A(F,'não',0,sob_ang=-.8),mundo(sapo_(),lambda a:250-90*min(1,a/.4),40,k=1.)],((0,2.2,1660),(30,2.5,1750)),mudo=.3,depois=.3,sons=[('f4:3+.2',som.sapo)]),
 Cena('gafa',['r5'],[A(F,'correr',-150,-20),A(R,'correr',90,20,**mic),po(-60,10,.1),po(-170,0,.5)],((0,1.75,1460),(0,1.9,1500)),depois=.35,tela=varias(gafanhotos(46),FX('PLANTÃO: GAFANHOTOS')),leg_y=1400,sons=[(0,lambda:som.enxame(2.2)),*[(q,som.passo_,.6) for q in np.arange(.05,1.8,.19)]],treme=[(q,5) for q in np.arange(0,1.7,.15)]),
 Cena('tropeca',[],[A(F,'tropeçar',-40,0),mundo(coroa_,anda(0,190,.9,.2),lambda a:-430-500*max(0,a-.2)+900*max(0,a-.2)**2,lambda a:a*400,1.2)],((0,1.9,1510),(20,2.,1550)),dur=1.1,tela=gafanhotos(24,sem=5),sons=[(0,lambda:som.enxame(1.2),.7),(.25,som.mola,.6),(.95,som.metal,.6)],treme=[(.9,12)]),
 Cena('luz',['f5'],[A(F,'medo',0)],((0,2.2,1660),(0,2.2,1660)),depois=.3,mudo=True,tela=lambda c,a,u:escuro(((540,820),),t=.72)(c,a,u),sons=[(.72,som.dig,1.),(1.4,som.grilo,.3)]),
 Cena('podeir',['f6'],[A(F,'gritar',0),nacabeca(-4,-505,-1,.62),mundo(sapos(5,700,60,160,7,.8),0,0)],((0,2.3,1720),(0,2.7,1860)),tela=clarao(0,.4),sons=[(0,som.susto_,.6)],treme=[('f6:0',14),('f6:3',14)]),
 Cena('ficam',['m2'],[A('Miriã','ir embora',-190,-50,.86),A('Arão','ir embora',200,-50,.86),A(M,'ir embora',0,10,obj_f=2.),mundo(sapos(7,900,50,190,15,.75),0,0)],((0,1.9,1500),(0,1.75,1450)),mudo=.35,antes=.25,depois=.35),
 Cena('demito',['r6'],[mundo(microfone,60,lambda a:queda(10,.75,300,.3)(a) if a>.45 else -9999,60,1.),A(R,'correr em perfil',anda(-140,240,1.6),0),mundo(sapos(4,800,60,150,16,.7),0,0)],((0,1.9,1500),(30,2.,1530)),sons=[(q,som.passo_,.6) for q in np.arange(.05,1.3,.19)]+[(.75,som.baque,.5)]),
 Cena('gente',['s1'],[A(F,'cobrir o rosto',-190,-50,.9),mundo(sapo_(True,True,fala_(.2,2.)),60,30,k=2.1),mundo(sapos(4,900,90,170,17,.6),0,0)],((20,1.9,1480),(50,2.5,1580)),antes=.2,depois=.9,tela=FX('GENTE TOMA O EGITO'),leg_y=1400,sons=[(0,som.sapo),('s1:5+.8',som.sapo,.9)])],
 dict(egito=egito),FI,dict(estilo='marcha',bpm=130,tom_=-2)).comando()
