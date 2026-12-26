"""Noe e os cupins (Genesis 6 e 7)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../personagens2d")
from objetos import *;from filme import *
O,T='Noé','Tiago';am,az=(255,214,74),(140,224,255)
cai=lambda x,t,g=12:mundo(viga,x,lambda a:queda(-10,t,700,.16)(a),lambda a:g*min(1,max(0,a-t)/.2),.95)
buraco=lambda x,y,k=1.:mundo(lambda c,p:p.forma(C_(0,0,60,11,.7),(36,22,24),4),x,y,k=k)
def conta(c,a,u):n=int(2+2845*min(1,max(0,a-.55)/.9)**2);texto(c,f'CUPINS: {n:,}'.replace(',','.'),W/2,255,100,(255,214,74) if n<2847 else (255,110,100))
def olhao(c,p,a):bola(c,0,0,60,(250,248,240));bola(c,8*S(a*5),4,30,(90,140,170));bola(c,8*S(a*5),4,16,(20,14,18));bola(c,8*S(a*5)+8,-6,6,(255,255,255))
f_=fone()
Filme('07','07-noe',dict(n=dict(ator=O,cor=am,semi=1.2,vel=1.12),s=dict(ator=T,cor=az,semi=-.4,vel=1.12)),[
 Cena('quem',['n1'],[cai(-60,.18,-10),A(T,'susto',160,esp=True),A(O,'gritar',-120,10,**f_),po(-60,0,.18,1.8),mundo(cupins(12),0,60)],((0,1.8,1480),(-30,2.05,1560)),antes=.2,placa=('CUPIM ENTROU NO GRUPO',.02,255,76),sons=[(.18,som.madeira),(.18,som.baque)],treme=[(.18,24),('n1:3',12)]),
 Cena('dois',['s1'],[A(T,'não sei',0)],((0,2.3,1720),(0,2.6,1820)),sons=[(0,som.mola,.5)]),
 Cena('cade',['n2'],[A(O,'olhar em volta',-10),mundo(lambda c,p,a:lupa(1.25,olhao)(c,p,a),40,-355)],((0,2.4,1780),(10,2.8,1920))),
 Cena('eram',['s2'],[A(T,'medo',0),mundo(cupins(18,160),0,50)],((0,2.1,1600),(0,2.3,1660)),depois=.7,mudo=.4,tela=conta,sons=[(0,lambda:som.roer(1.6),.9)]+[(q,som.tique,.4) for q in np.arange(.55,1.45,.08)]),
 Cena('fura',[],[buraco(20,14),A(O,'tropeçar',0,lambda a:0 if a<.35 else 60),mundo(cupins(9,40,500),0,60)],((0,1.9,1500),(0,2.2,1600)),dur=1.45,placa=('ARCA. DE MADEIRA.',.45,255,90),sons=[(.35,som.madeira),(1.,som.dig,.6)],treme=[(.35,18)]),
 Cena('grupo',['n3'],[A(O,'falar',0,**f_)],((0,2.3,1720),(0,2.5,1780)),placa=('GRUPO: ARCA OFICIAL',.05,255,80),tela=varias(balao('ALGUÉM TEM PREGO?',400,480,t=.5,tam=50),balao('Leão digitando...',720,610,(255,255,255),1.0,-1,44)),sons=[(.5,som.tique),(1.,som.tique)]),
 Cena('preguica',['n4'],[A(O,'raiva',-190,20,**f_),mundo(preguica,65,-90,k=1.15)],((0,1.8,1480),(10,1.95,1530)),depois=.35,placa=('DIGITANDO...','n4:3',255,96),mudo=.4,sons=[('n4:3',som.tique)]),
 Cena('agua',['s3'],[A(O,'susto',-150,-20),A(T,'correr',anda(430,90,.5),10,esp=True),mundo(jato(0),0,30)],((0,1.8,1480),(20,2.,1540)),sons=[(0,lambda:som.agua(2.)),(0,som.madeira,.6)],treme=[(q,6) for q in np.arange(0,1.6,.13)]),
 Cena('prego',['n5'],[cai(-190,.3,14),A(O,'carregar peso',-20),mundo(castor,-150,40,k=.62),mundo(castor,170,40,k=.62)],((0,1.9,1510),(0,2.1,1570)),sons=[(.3,som.madeira,.8),('n5:2+.3',som.plim,.6)],treme=[(.3,14)]),
 Cena('herois',['n6'],[mundo(castor,-150,30,k=1.05),mundo(castor,160,30,k=1.05),A(O,'acolher de frente',0,-20)],((0,1.9,1510),(0,2.,1540)),sons=[(0,som.brilho,.7)]),
 Cena('roem',['s4'],[A(T,'sussurrar',-110),mundo(lambda c,p,a:castor(c,p,a,1),150,30,k=1.15),mundo(tabua,235,-60,75,.42)],((0,2.1,1590),(40,2.4,1680)),mudo=.35,sons=[(.3,lambda:som.roer(1.8),.7)]),
 Cena('some',[],[mundo(castor,-190,20,k=.8),A(O,'cobrir o rosto',0),cai(150,.55,20),po(150,0,.55,1.5)],((0,2.,1540),(0,2.2,1600)),dur=1.2,sons=[(.55,som.madeira),(.55,som.baque,.6)],treme=[(.55,16)]),
 Cena('resolvi',['s5'],[A(T,'bater palmas',0,sorriso=1.2)],((0,2.3,1720),(0,2.5,1790)),sons=[(0,som.plim,.7)]),
 Cena('toc',[],[A(O,'olhar ao longe',-60),mundo(picapau,165,-330,k=1.3),mundo(picapau,225,-170,k=1.1,sem=7),mundo(picapau,115,-520,k=1.1,sem=8)],((30,1.9,1530),(60,2.2,1660)),dur=1.6,mudo=True,placa=('TOC TOC TOC',.15,255,110),sons=[(.12,lambda:som.bica(6,.08)),(.85,lambda:som.bica(8,.07))]),
 Cena('quem2',['n7'],[cai(-60,.18,-10),A(T,'susto',160,esp=True),A(O,'gritar',-120,10,**f_),po(-60,0,.18,1.8),mundo(picapau,20,-440,k=1.1),mundo(picapau,235,-560,k=.95,sem=4)],((0,1.8,1480),(-30,2.05,1560)),antes=.2,depois=.25,placa=('PICA-PAU ENTROU NO GRUPO',.02,255,70),sons=[(.18,som.madeira),(.18,som.baque),(.5,som.bica,.6)],treme=[(.18,24),('n7:3',12)])],
 dict(arca=arca),{},dict(estilo='malandra',bpm=124,tom_=2)).comando()
