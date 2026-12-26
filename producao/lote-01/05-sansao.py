"""Sansao no salao: so as pontinhas (Juizes 16)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../personagens2d")
from objetos import *;from filme import *
X,C,L,N='Sansão','Careca','Dalila','Menina';am,rs,vd=(255,214,74),(255,160,196),(180,240,150)
FI={C:{**ELENCO[X],'cabelo':'calvo','chapeu':None},'Curto':{**ELENCO[X],'cabelo':'curto'}}
corta=lambda v=9:(lambda a:.55+.45*S(a*v))
tes=lambda k,v=9:dict(mt=lambda c,p,a:(c.rotate(78),tesoura_(k,corta(v))(c,p,a)),mao_t=lambda t:(96+6*S(t*v),-92),ang_t=-80,dedos_t=SEG,cam_t=1,cot_t=1)
sent=dict(y=-34);cad=lambda x:mundo(cadeira,x-10,0,k=1.12)
def cena_corte(n,k,q,fala,**z):return Cena(n,[fala] if fala else [],[A(L,'falar',-165,0,**tes(k)),cad(80),A(X,'sentar',80,-20,desde=1.4,**q)],((-20,1.8,1490),(0,2.,1550)),**z)
Filme('05','05-sansao',dict(s=dict(ator=X,cor=am,semi=-1.6),s3=dict(ator=C,cor=am,semi=-.6),s4=dict(ator=C,cor=am,semi=-1.6),s5=dict(ator=C,cor=am,semi=-1.6),s6=dict(ator=C,cor=am,semi=-1.6),d=dict(ator=L,cor=rs,semi=.4),n=dict(ator=N,cor=vd,semi=2)),[
 cena_corte('pontinhas',1.35,{},'s1',antes=.22,placa=('SANSÃO CONFIOU',.05,255,92),sons=[(0,lambda:som.tesouras(3,.3)),(.02,som.susto_,.4)],treme=[(.05,12)]),
 Cena('so',['d1'],[A(L,'sim',0,sorriso=1.3,palp=.75)],((0,2.6,1880),(0,3.,2020)),depois=.35,tela=lambda c,a,u:a>.75 and (c.translate(600,985),estrela5(Pena(c,1),0,0,44*salto(a-.75)*max(0,1-(a-.75)/.7),g=-90+a*60,co=(255,255,255))),sons=[(.75,som.plim)]),
 Cena('dormindo',['s2'],[cad(0),A(X,'dormir sentado',0,-20,desde=.8,sorriso=.9)],((0,2.2,1660),(0,2.5,1760)),mudo=.4),
 Cena('corta',[],[A(L,'raiva',-165,0,sorriso=1.,**tes(1.3,26)),cad(80),A(X,'dormir sentado',80,-20,desde=1.),mundo(fios(40),70,-110)],((0,1.9,1510),(0,2.1,1580)),dur=1.6,sons=[(q,som.tesouras,.8) for q in(0,.75)],treme=[(q,5) for q in np.arange(0,1.5,.12)]),
 Cena('montanha',[],[mundo(lambda c,p,a:monte_cabelo(.3+1.1*min(1,a/1.1))(c,p),80,20),mundo(fios(30,3),80,-120),A(L,'rodopiar',-90,10,desde=.3)],((0,1.8,1490),(0,1.75,1470)),dur=1.5,sons=[(0,som.vento,.7),(.6,som.baque,.5)]),
 Cena('prontinho',['d2'],[A(L,'bater palmas',-150),A(C,'levantar',150,-6,esp=True,desde=1.2),mundo(espelho(0),40,-300,k=1.5)],((0,1.9,1500),(20,2.1,1570)),sons=[(0,som.plim)]),
 Cena('cade',['s3'],[A(C,'susto',0),mundo(lambda c,p,a:espelho(min(1,a/.25))(c,p),165,-190,k=1.05)],((40,2.3,1720),(20,2.9,1960)),antes=.25,depois=.3,sons=[(0,som.vento,.6),('s3',som.susto_)],treme=[('s3',22)]),
 Cena('cima',['s4'],[A(C,'pensar',-120,mao_t=lambda t:(14+22*S(t*7),-235),ang_t=-120,dedos_t=AB,cam_t=1,cot_t=1),A(L,'não sei',140,esp=True)],((0,1.95,1530),(-40,2.3,1660)),mudo=.4,sons=[(.15,som.piu,.5),(.7,som.piu,.5)]),
 Cena('cresce',['d3'],[mundo(lambda c,p,a:(c.translate(-260*max(0,a-.5),0),monte_cabelo(.8)(c,p)),-60,30),A(L,'acenar',60)],((20,2.2,1620),(30,2.4,1690)),sons=[(.5,som.raspa,.8)]),
 Cena('porta',['s5'],[mundo(porta(0),150,-20,k=1.12),A(C,'empurrar',-40,10,tronco=16)],((20,1.8,1490),(60,2.05,1570)),placa=('PUXE','s5:4',255,130),sons=[(.1,som.madeira,.4),('s5:2',som.madeira,.4),('s5:4+.1',som.dig,.7)],treme=[(.1,6),('s5:2',8),('s5:3',9)]),
 Cena('licenca',['n1'],[mundo(lambda c,p,a:porta(min(1,max(0,a-.75)/.3))(c,p),150,-20,k=1.12),A(C,'olhar em volta',-190,0),A(N,'andar',anda(-90,30,.6),30,mao_t=(90,-10),dedos_t=AP)],((20,1.8,1490),(40,1.9,1520)),depois=.45,sons=[(.75,som.madeira,.5),(.8,som.plim)]),
 Cena('portoes',['s6'],[A(C,'chorar',0,0,desde=.8)],((0,2.3,1700),(0,2.6,1800)),antes=.1,sons=[('s6:2',som.triste,.5)]),
 Cena('lembra',[],[A(X,'carregar peso',anda(-60,60,1.6),10),mundo(portoes,lambda a:-75+75*a,-420,lambda a:-14+4*S(a*8),1.5)],((0,1.45,1400),(0,1.5,1420)),fundo='vale',dur=1.6,placa=('JUÍZES 16:3',.05,255,104),sons=[(0,som.tambor),(.5,som.tambor),(1.,som.tambor)],treme=[(.02,8),(.5,10),(1.,10)]),
 Cena('meses',[],[mundo(rocha(0),lambda a:420-430*a,-60,k=.8),A(C,'andar devagar, triste',0,some=lambda a:a<.6),A('Curto','andar devagar, triste',0,some=lambda a:.6<=a<1.2),A(X,'andar devagar, triste',0,some=lambda a:a>=1.2)],((0,2.1,1580),(0,2.1,1580)),fundo='deserto',dur=1.9,placa=('SEIS MESES DEPOIS',.05,255,88),sons=[(.6,som.estalo),(1.2,som.plim)]),
 Cena('denovo',['s1b'],[A(L,'falar',-165,0,**tes(1.9)),cad(80),A(X,'sentar',80,-20,desde=1.4)],((-20,1.8,1490),(0,2.,1550)),antes=.22,depois=.3,placa=('CONFIOU DE NOVO',.05,255,92),sons=[(0,lambda:som.tesouras(3,.3)),(.02,som.susto_,.4)],treme=[(.05,12)])
 ],dict(salao=salao,vale=vale,deserto=deserto),FI,dict(estilo='malandra',bpm=116)).comando()
