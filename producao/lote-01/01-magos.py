"""Amigo secreto dos Reis Magos (Mateus 2:11)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../personagens2d")
from objetos import *;from filme import *
G,M,B,P,V,J='Mago Gaspar','Mago Melquior','Mago Baltazar','Pastor','Maria','José';am,az,vd=(255,214,74),(130,214,255),(170,240,150)
B1=lambda x,y=0:mundo(lambda c,p,a:bau(min(1,.25+a/.12))(c,p),x,y,k=1.05)
fr=dict(mt=frasco,**segura());inc=dict(mt=incenso,**segura(mao_t=(86,50)))
def avalanche(c,cam,a,u):
    cam.poe(c);r=np.random.default_rng(4)
    for i in range(66):
        l=i//11;x=-365+(i%11)*73+r.uniform(-16,16)+(l%2)*30;t=.12+l*.13+r.uniform(0,.2);y1=70-l*56;y=queda(y1,t,500,.25)(a)
        if a<t-.25:continue
        c.save();c.translate(x,y);c.rotate(r.uniform(-16,16));c.scale(.98,.98);fralda(c,Pena(c,i));c.restore()
def sombra(c,cam,a,u):w=min(1,a/1.1);c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=cor((20,10,34),150*w)))
bal=mundo(coroa_,anda(60,60,1),lambda a:-330-260*max(0,a-.35)+420*max(0,a-.35)**2,lambda a:a*500,1.1)
Filme('01','01-magos',dict(g=dict(ator=G,cor=am,semi=.6),m=dict(ator=M,cor=az,vel=1.1),b=dict(ator=B,cor=vd,semi=-1.5),p=dict(ator=P,cor=(255,170,120),semi=1.5,vel=1.15),v=dict(ator=V,cor=(255,190,214))),[
 Cena('ouro',['g1'],[A(M,'acolher',165,esp=True,desde=.6),B1(20),A(G,'susto',-150,desde=.2)],((0,1.72,1470),(-30,1.95,1510)),antes=.12,placa=('AMIGO SECRETO DOS MAGOS',0,255,70),treme=[(.1,22)],sons=[(0,som.metal,.7),(.02,som.brilho),(.1,som.susto_,.6)]),
 Cena('empolguei',['m1'],[A(M,'não sei',0,esp=True)],((0,2.5,1840),(0,3.1,2090)),sons=[(0,som.mola,.5)]),
 Cena('incenso',['g2'],[A(G,'suspirar',-20,cab=6,sob_ang=1.1,sorriso=-.9,**inc),mundo(etiqueta('R$ 12'),66,-250,lambda a:10*S(a*5),1.)],((20,2.2,1660),(30,2.5,1760)),placa=('INCENSO: R$ 12','g2:2')),
 Cena('fininho',[],[A(M,'olhar em volta',-150,desde=.4),A(B,'andar pé ante pé',anda(330,120,1.3),esp=True,mt=frasco,**segura(mao_t=(-20,110)))],((60,1.8,1480),(40,1.9,1500)),dur=1.35,sons=[(q,som.passo_,.35) for q in(.2,.55,.9,1.2)]),
 Cena('trouxe',['m2'],[A(M,'apontar',-150),A(B,'medo',150,esp=True,**fr)],((-60,1.8,1480),(60,2.1,1580))),
 Cena('mirra',['b1'],[A(B,'sussurrar',0,esp=True,olhar=(-.6,.1),**fr)],((0,2.6,1860),(0,2.9,1980)),antes=.45,depois=.75,mudo=True,sons=[(.05,som.grilo,.5),('b1:0+.7',som.grilo,.6)]),
 Cena('comer',['g3'],[A(M,'pensar',-170),A(G,'olhar em volta',165,esp=True,tronco=9,cab=8,mt=frasco,**segura(mao_t=(104,-6)))],((0,1.85,1500),(0,2.3,1660)),sons=[(.05,som.raspa,.5)]),
 Cena('moda',['b2'],[A(B,'raiva',0,esp=True,**segura(mao_t=lambda t:(96+16*S(t*24),-30),mt=frasco))],((0,2.3,1720),(0,2.5,1800)),treme=[('b2:6',14)]),
 Cena('lindo',['v1'],[A(M,'mão no coração',-215,-34),A(B,'reverência',225,-34,esp=True),mundo(berco,-105,10,k=.95),A(V,'acolher de frente',30),feixe(.7)],((0,1.7,1470),(10,1.85,1510)),mudo=.5,sons=[(0,som.brilho,.6)]),
 Cena('fralda',['v2'],[A(J,'sim',135,esp=True),A(V,'sussurrar',-70)],((20,2.2,1660),(20,2.6,1820)),mudo=.4),
 Cena('pastor',['p1'],[mundo(berco,-240,-20,k=.8),A(P,'correr',anda(-330,30,.5),mt=fralda,**segura(mao_t=(70,40),mao_f=(60,60))),po(-200,0,.1,1.4),A(V,'bater palmas',220,-30,esp=True)],((0,1.8,1490),(20,2.,1540)),placa=('MELHOR PRESENTE','p1:2'),sons=[(0,som.vento,.6),('p1:2',som.plim)],treme=[('p1:2',12)]),
 Cena('ouro2',['m3'],[A(V,'bater palmas',170,-30,esp=True),A(M,'chorar',-60)],((-20,2.2,1660),(-50,2.6,1840)),sons=[('m3:4',som.triste,.45)]),
 Cena('javolto',['m4'],[bal,A(M,'correr',anda(0,620,.55,.45),volta=35),po(60,0,.5,1.6)],((40,1.9,1500),(80,1.9,1500)),antes=.02,depois=.35,sons=[(.45,som.vento,.9),('m4:1+.3',som.tique,.6)]),
 Cena('sombra',[],[A(G,'virar para olhar',-130),A(B,'susto',140,esp=True),sombra],((0,1.8,1480),(0,2.05,1580)),dur=1.25,mudo=True,treme=[(q,9) for q in np.arange(0,1.2,.12)],sons=[(0,lambda:som.tremor(1.4),1.)]),
 Cena('denovo',['m5'],[A(G,'susto',-210,-10),A(B,'medo',210,-10,esp=True),A(M,'não sei',0),avalanche],((0,1.75,1450),(0,1.9,1500)),antes=.95,depois=.7,placa=('FRALDAS: 300 PACOTES',.5,255,78),treme=[(q,13) for q in(.15,.3,.45,.6,.8)],sons=[(.1,som.baque),(.35,som.baque,.7),(.6,som.baque,.6),('m5:4+.35',som.dig,.5)])],
 dict(casa=casa),{},dict(estilo='deserto',bpm=112,tom_=0)).comando()
