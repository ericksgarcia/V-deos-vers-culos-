"""Jonas avalia a hospedagem (Jonas 1 e 2)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../personagens2d")
from objetos import *;from filme import *
J='Jonas';am,az=(255,214,74),(130,220,255)
alg=lambda x,y,k=1.3:mundo(alga,x,y,k=k)
fala_=lambda t0,d:(lambda a:.15+.5*max(0,S((a-t0)*15))*(t0<a<t0+d))
sard=lambda c,cam,a,u:[mundo(peixinho(((246,170,80),(150,190,210),(236,120,110))[i%3],.9),lambda a,i=i:-420+((a*330+i*97)%860),lambda a,i=i:-650+30*S(a*4+i)+i%3*46,sem=i)(c,cam,a,u) for i in range(8)]
mar_=lambda c,cam,a,u:(cam.poe(c),onda(1+.2*S(a*3))(c,Pena(c,3)))
def garganta(c,p,a):
    for k in sorted((((i/9+a*.9)%1)**2*6+.1 for i in range(9)),reverse=True):c.save();c.scale(k,k);p.forma(C_(0,0,150,16),mix((200,84,110),(70,16,44),max(0,1-k/3)),3/k+1);c.restore()
Filme('09','09-jonas',dict(j=dict(ator=J,cor=am,vel=1.1),x=dict(ator=None,cor=az,semi=-4,vel=1.08)),[
 Cena('estrela',['j1'],[mundo(peixao(lambda a:max(0,1-a/.8)),-250,-30,k=.62),mundo(jato(0,-150,-240),30,lambda a:0 if a<.55 else 9999,k=.42),A(J,'gritar',110,20,**fone(mao_t=(90,-24))),alg(110,-470),po(110,10,.25,1.3)],((-10,1.7,1470),(60,2.1,1580)),antes=.14,tela=lambda c,a,u:estrelas5(1,360,.1)(c,a,u),sons=[(0,som.agua),(.1,som.susto_,.5),(.15,som.triste,.35)],treme=[(.1,20)]),
 Cena('antes',[],[mundo(garganta,0,-260,lambda a:a*30,1.6),A(J,'susto',0,lambda a:-230,lambda a:1.1-.6*a,rot=lambda t:t*420,sombra=False)],((0,1.7,1440),(0,1.7,1440)),fundo='peixe',dur=1.5,placa=('TRÊS DIAS ANTES',.05,255,100),sons=[(0,lambda:som.vento(1.3)),(1.2,som.agua,.8)]),
 Cena('oi',['j2'],[A(J,'levantar',-20,desde=1.3)],((0,2.,1560),(0,2.2,1630)),fundo='peixe',depois=.7,mudo=True,tela=lambda c,a,u:[tela_txt(s,x,y,60,(236,190,200),t)(c,a,u) for s,x,y,t in(('oi...',240,430,.95),('oi...',820,560,1.15),('ção...',560,330,1.4))],sons=[('j2:0+.75',som.piu,.35),('j2:1+.5',som.piu,.3)]),
 Cena('vista',['j3'],[mundo(peixinho(),lambda a:-320+300*a,-520,k=2.),A(J,'olhar em volta',0)],((0,2.3,1720),(0,2.5,1790)),fundo='peixe'),
 Cena('dentro',['j4'],[A(J,'não sei',0,**{})],((0,2.5,1830),(0,2.8,1940)),fundo='peixe',mudo=.35,placa=('VISTA: INTERNA','j4:1',255,104),sons=[(0,som.dig,.5)]),
 Cena('mexe',[],[A(J,'tropeçar',0,20)],lambda a:(20*S(a*9),1.9+.1*S(a*5),1520+40*S(a*11)),fundo='peixe',dur=1.2,treme=[(q,14) for q in np.arange(0,1.1,.12)],sons=[(0,lambda:som.tremor(1.2)),(.3,som.mola,.6)]),
 Cena('cafe',['j5'],[sard,A(J,'apontar para si',0)],((0,2.1,1620),(0,2.5,1780)),fundo='peixe',depois=.35,placa=('CAFÉ INCLUSO: VOCÊ','j5:5',255,88),sons=[('j5:5+.3',som.dig,.6)]),
 Cena('ora',['j6'],[A(J,'ajoelhar e orar',0,10,desde=1.),feixe(.5)],((0,2.1,1560),(0,2.4,1640)),fundo='peixe',mudo=.3,sons=[(0,som.brilho,.5)],depois=.45),
 Cena('checkout',[],[mundo(peixao(lambda a:min(1,a/.25)),-300,-10,-24,.72),A(J,'susto',lambda a:-120+520*max(0,a-.25),lambda a:-160-900*max(0,a-.25)+520*max(0,a-.25)**2,.8,rot=lambda t:t*500,sombra=False),mar_],((0,1.5,1400),(40,1.5,1450)),fundo='praia',dur=1.5,placa=('CHECK-OUT',.3,255,130),sons=[(0,lambda:som.tremor(.4)),(.25,som.agua),(.25,som.mola),(.3,som.vento)],treme=[(.25,24)]),
 Cena('areia',[],[A(J,'cair',130,10,desde=.55),po(0,10,.35,2.2)],((0,1.8,1480),(0,1.95,1520)),fundo='praia',dur=1.1,sons=[(.35,som.baque)],treme=[(.35,20)]),
 Cena('azia',['x1'],[mundo(peixao(fala_(.3,1.9),1),-60,-60,k=.72),mar_,A(J,'levantar',215,40,.8,desde=.9)],((-40,1.6,1440),(-60,1.8,1500)),fundo='praia',antes=.3,depois=.35,placa=('RESPOSTA DO ANFITRIÃO',.05,255,76),sons=[(0,som.agua,.6),(.1,som.plim,.6)]),
 Cena('eu',['j7'],[A(J,'raiva',0),mundo(peixinho(),lambda a:60+260*max(0,a-.4),lambda a:-200-500*max(0,a-.4)+1100*max(0,a-.4)**2,lambda a:a*300,1.2)],((0,2.4,1760),(0,2.8,1900)),fundo='praia',sons=[(0,som.susto_,.5),(.4,som.agua,.4)],treme=[('j7:0',10)]),
 Cena('volte',['x2'],[mundo(peixao(lambda a:min(1,a/2.2)),-190,-40,k=.74),mar_,A(J,'medo',190,40)],((-40,1.65,1450),(0,1.9,1520)),fundo='praia',antes=.25,depois=.3,placa=('CUPOM: 1 DIÁRIA GRÁTIS','x2:2',255,76),sons=[('x2:2',som.plim)]),
 Cena('ninive',['j8'],[mundo(placa_madeira('NÍNIVE',tam=44,pe=230,lado=1),-60,-20,k=1.),A(J,'correr',lambda a:-190+260*min(1,a/1.8)+900*max(0,a-1.9),30),po(-150,30,.1,1.6),po(-60,30,.7,1.6),po(60,30,1.9,2.4)],((0,1.75,1460),(0,1.75,1460)),fundo='deserto',depois=.75,placa=('BEM LONGE DO MAR','j8:4',255,90),sons=[(q,som.passo_,.6) for q in np.arange(.05,2.2,.17)]+[('j8:4+.35',som.vento,.9)])],
 dict(praia=praia_,peixe=peixe_dentro,deserto=deserto),{},dict(estilo='alegre',bpm=126,tom_=-3)).comando()
