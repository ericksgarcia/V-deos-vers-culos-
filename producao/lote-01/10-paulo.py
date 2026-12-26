"""Paulo avalia o navio (Atos 27 e 28; 2 Corintios 11:25)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../personagens2d")
from objetos import *;from filme import *
P,C='Paulo','Centurião';am,vm=(255,214,74),(255,160,130)
nav=mundo(navio,190,-120,-8,.8)
tab_=dict(mt=lambda c,p:(c.rotate(-70),c.scale(.75,.75),tabua(c,p)),**segura(mao_t=(86,40)))
Filme('10','10-paulo',dict(p=dict(ator=P,cor=am,vel=1.1),c=dict(ator=C,cor=vm,semi=-1.4,vel=1.06)),[
 Cena('quarto',['p1'],[nav,A(P,'falar',0,10,sob_ang=.6,sorriso=.8,**tab_),mundo(lambda c,p,a:(c.translate(0,170*max(0,a-.15)*3),onda(1)(c,p)) if a<1 else 0,0,-60,k=1.3),po(0,20,.2,1.6)],((0,1.85,1490),(0,2.1,1560)),antes=.12,tela=cartao(4,1.3,1120),placa=('4º NAUFRÁGIO',.05,255,110),sons=[(0,som.agua),(0,som.susto_,.5),(1.3,som.plim),(1.6,som.baque)],treme=[(.05,20),(1.6,10)]),
 Cena('ouvido',['c1'],[A(P,'parado',-150),A(C,'enxugar a lágrima',130,esp=True)],((0,1.8,1480),(60,2.1,1580))),
 Cena('avisei',['p2'],[A(P,'raiva',0)],((0,2.4,1770),(0,2.8,1910)),treme=[('p2:1',10)]),
 Cena('piloto',['c2'],[A(C,'não sei',0,esp=True)],((0,2.2,1690),(0,2.4,1760)),sons=[(0,som.mola,.5)]),
 Cena('garoa',['p3'],[A(P,'suspirar',0,palp=.6),lambda c,cam,a,u:c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=cor((20,34,70),90))),lambda c,cam,a,u:[bola(c,(i*173+int(a*30)*61)%1080,(i*311+a*2600)%1920,1,(180,220,244),200) or Pena(c,i).risco([((i*173)%1080,(i*311+a*2600)%1920),((i*173)%1080-14,(i*311+a*2600)%1920+70)],8,(214,236,250),n=2) for i in range(60)]],((0,2.4,1770),(0,2.6,1830)),depois=.3,mudo=.4,placa=('14 DIAS DE TEMPESTADE','p3:1',255,80),sons=[(0,lambda:som.agua(2.4),.8),('p3:3+.4',som.dig,.5)]),
 Cena('transporte',['c3'],[A(P,'olhar em volta',-140),A(C,'falar',130,esp=True)],((0,1.9,1510),(40,2.1,1580))),
 Cena('tabua',['p4'],[A(P,'falar',-30,**tab_)],((0,2.2,1690),(20,2.5,1790)),depois=.3,sons=[('p4:5',som.madeira,.7)]),
 Cena('vivos',['p5'],[A(P,'mão no coração',0),feixe(.8)],((0,2.2,1690),(0,2.5,1790)),mudo=.3,depois=.45,placa=('276 PESSOAS SALVAS','p5:4',255,86),sons=[(0,som.brilho,.7)]),
 Cena('cinco',['c4'],[A(C,'acolher',0,esp=True)],((0,2.,1600),(0,2.15,1650)),tela=estrelas5(5,330,.3),sons=[(.3+i*.05,som.tique,.6) for i in range(5)]),
 Cena('fogueira',['p6'],[mundo(fogueira(),150,30,k=1.2),A(P,'pegar do chão',-60)],((20,1.9,1510),(40,2.1,1570)),mudo=.5,sons=[(0,som.estalo,.5),(.4,som.estalo,.4),(.9,som.estalo,.4)]),
 Cena('cobra',['c5'],[mundo(fogueira(),0,40,k=1.),A(P,'olhar em volta',-140,mt=lambda c,p,a:(c.scale(1.35,1.35),cobrinha(c,p,a)),mao_t=(100,-40),ang_t=-30,dedos_t=AB,cam_t=1,cot_t=1),A(C,'susto',150,esp=True)],((0,1.85,1490),(-40,2.2,1610)),sons=[(0,som.cobra),('c5:1',som.susto_)],treme=[('c5:1',16)]),
 Cena('meia',['p7'],[mundo(fogueira(),165,30,k=1.25),A(P,'suspirar',-60,mao_t=lambda t:(100,-40+60*min(1,max(0,t-.1)/.12)),ang_t=-20,dedos_t=AB,cam_t=1,cot_t=1),mundo(cobrinha,lambda a:40+130*min(1,a/.35),lambda a:-300-420*a+1500*a*a if a<.62 else 9999,lambda a:a*500,1.3)],((20,2.,1550),(20,2.2,1620)),antes=.55,depois=.5,mudo=.3,tela=estrelas5(1,360,.6,True),sons=[(0,som.vento,.6),(.5,som.estalo),(.6,som.dig,.7)]),
 Cena('outro',['p8'],[A(P,'olhar ao longe',-120,sorriso=.8),A(C,'susto',150,esp=True)],((-60,2.1,1580),(-40,2.3,1660)),depois=.3,mudo=.3),
 Cena('nao',['c6'],[A(C,'correr',anda(-60,420,1.6,.5),20),A(P,'acenar',-130,-20),po(-30,20,.5,1.5)],((0,1.8,1480),(0,1.85,1490)),depois=.9,tela=cartao(4,.9,1120),placa=('5º NAUFRÁGIO: GRÁTIS',.9,255,82),sons=[('c6',som.susto_,.6),(.9,som.plim)]+[(q,som.passo_,.6) for q in np.arange(.5,1.6,.18)],treme=[('c6',14)])],
 dict(praia=praia_),{},dict(estilo='alegre',bpm=118,tom_=2)).comando()
