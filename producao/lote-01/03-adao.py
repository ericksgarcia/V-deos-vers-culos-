"""Adao e os termos de uso (Genesis 2:16-17 e 3). O fruto nao tem especie: o texto biblico nao diz qual era."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../personagens2d")
from objetos import *;from filme import *
D1,E1='Adão','Eva';am,rs=(255,214,74),(255,176,206)
arb=lambda *X:lambda c,cam,a,u:[mundo(arbusto(1.9),x,40,sem=i)(c,cam,a,u) for i,x in enumerate(X)]
come=dict(mt=fruto(1),mao_t=lambda t:(62+5*S(t*9),-52),ang_t=-95,dedos_t=SEG,cam_t=1)
def espf(c,p,a):espada_g(c,p);c.translate(0,-70);c.scale(.62,1.5);fogueira()(c,p,a)
bis=lambda c,p:(p.forma(C_(0,-20,30,16),(206,150,86),3,sombra=((150,96,60),(20,-40),(-24,6))),[bola(c,x,y,4.5,(80,46,40)) for x,y in((-12,-28),(8,-34),(12,-12),(-6,-8),(-18,-14))])
Filme('03','03-adao',dict(a=dict(ator=D1,cor=am),e=dict(ator=E1,cor=rs),c=dict(ator=None,cor=(180,240,130),semi=-1.5,vel=1.12),j=dict(ator='Miguel',cor=(255,240,200),semi=-3),t=dict(ator=None,cor=(200,240,255),semi=1)),[
 Cena('leu',['e1'],[A(D1,'olhar em volta',-125,cab=-3,**come),A(E1,'raiva',130,esp=True),arb(-150,150)],((0,2.,1560),(20,2.15,1620)),antes=.16,tela=tela_termos('TERMOS DE USO','ACEITO',.08,1190),sons=[(.06,som.tique),(.1,som.erro)],treme=[(.08,16)],placa=('ADÃO CLICOU',.1,255,84)),
 Cena('cliquei',['a1'],[A(D1,'não sei',0),arb(-60,90)],((0,2.5,1840),(0,3.,2040))),
 Cena('regra',['e2'],[A(E1,'cobrir o rosto',0,esp=True),arb(-90,60)],((0,2.4,1800),(0,2.7,1900)),tela=lambda c,a,u:a%.4<.25 and tela_txt('1 REGRA',540,330,120,(255,110,100))(c,a,u),sons=[('e2:1',som.erro,.6)]),
 Cena('quemle',['a2'],[A(D1,'falar',-20),arb(-120,60),mundo(lambda c,p,a:(c.scale(1,min(1,.2+a*3)),pergaminho_(c,p)),70,-150,k=1.05)],((30,2.3,1740),(40,2.5,1800)),sons=[(0,som.raspa,.8)]),
 Cena('uma',[],[],((0,1.,1500),),dur=1.7,mudo=.3,tela=lambda c,a,u:(c.translate(540,1010),c.scale(5.4*(1+.12*u),5.4*(1+.12*u)),pergaminho_v(c,Pena(c,2)),rotulo(c,'NÃO COMA',0,-70,27,(170,36,44)),rotulo(c,'DESTA ÁRVORE.',0,-38,17),rotulo(c,'(é só isso)',0,20,12,(120,90,80))),sons=[(.0,som.raspa),(.3,som.triste,.7)]),
 Cena('ela',['a3'],[A(D1,'apontar',-100,olhar=(-1.2,-.3),cab=-6),A(E1,'susto',140,esp=True),arb(-150,150)],((0,2.,1560),(-30,2.2,1640))),
 Cena('link',['e3'],[A(E1,'gritar',0),arb(-90,70)],((0,2.4,1800),(40,2.6,1870)),treme=[('e3:1',10)]),
 Cena('golpe',['c1'],[mundo(cobra_(),0,-10,k=1.75)],((0,1.9,1440),(0,2.15,1500)),placa=('É GOLPE!','c1:3',270,120,(255,110,100)),sons=[(0,som.cobra,.6),('c1:3',som.plim)]),
 Cena('roupa',['a4'],[A(D1,'olhar em volta',-115,cab=8,olhar=(.6,.8)),A(E1,'susto',125,esp=True)],((0,2.,1510),(0,2.2,1560)),antes=.3,placa=('FOLHA: TAMANHO ÚNICO','a4:2',255,72),sons=[(0,som.vento,.6)]),
 Cena('foge',[],[A(D1,'correr',anda(-330,150,1.3)),A(E1,'correr',anda(-520,-20,1.3)),mundo(arbusto(.55),lambda a:-300+480*min(1,a/1.3),46),mundo(arbusto(.55),lambda a:-490+480*min(1,a/1.3),46)],((0,1.7,1460),(20,1.75,1470)),dur=1.6,sons=[(q,som.passo_,.6) for q in np.arange(.1,1.5,.17)]),
 Cena('sessao',['j1'],[mundo(portao(0),180,-40,k=1.05),A(D1,'medo',-190),A('Miguel','apontar',150,esp=True,mf=espf,**tras(mao_f=(-118,20),ang_f=-90))],((0,1.6,1440),(30,1.75,1480)),antes=.25,placa=('SAIR','j1:1',255,130,(255,110,100)),sons=[(0,som.metal,.8),('j1:1',som.erro,.7)],treme=[(.02,12)]),
 Cena('leio',['a5'],[mundo(lambda c,p,a:portao(min(1,a/.9))(c,p),0,-60,k=.95),A(D1,'andar devagar, triste',anda(40,-30,2),90),A(E1,'andar devagar, triste',anda(-90,-160,2),70)],((-40,1.75,1560),(-40,2.,1650)),fundo='deserto',mudo=.45,sons=[(.85,som.metal,.7)],treme=[(.9,10)]),
 Cena('cookies',['t1'],[A(D1,'susto',0,40),mundo(arbusto(.9,(170,160,90),(110,96,60)),200,60)],((0,2.1,1590),(0,2.2,1620)),fundo='deserto',tela=tela_termos('BISCOITOS?','ACEITAR',.95,1190,(66,130,200)),antes=.15,depois=.3,sons=[(0,som.plim),(1.0,som.tique)]),
 Cena('leu2',['e4'],[A(D1,'olhar em volta',-125,cab=-3,**{**come,'mt':bis}),A(E1,'raiva',130,esp=True)],((0,2.,1560),(20,2.15,1620)),fundo='deserto',antes=.16,depois=.45,tela=tela_termos('COOKIES','ACEITO',.08,1190),sons=[(.06,som.tique),(.1,som.erro)],treme=[(.08,16)],placa=('CLICOU DE NOVO',.1,255,84))],
 dict(eden=eden,deserto=deserto),{},dict(estilo='alegre',bpm=122)).comando()
