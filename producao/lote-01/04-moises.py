"""Moises e o GPS (Exodo 14; Deuteronomio 1:2)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../personagens2d")
from objetos import *;from filme import *
M,I='Moisés','Miriã';am,rs,gp=(255,214,74),(255,170,150),(150,230,255);TEL='highpass=f=380,lowpass=f=3600,acompressor=threshold=0.1:ratio=4:makeup=2'
caj=lambda **k:{**dict(obj_f=2.),**k};LARG=1150
passa=lambda c,cam,a,u:mundo(rocha(1+int(a*1.05)),560-(a*LARG*.92)%1050,-46,k=1.05)(c,cam,a,u)
def ondas(k):return lambda c,cam,a,u:(mundo(onda(1+.25*S(a*3)),40*S(a*1.7),110,k=1.5*k)(c,cam,a,u))
def abre(c,cam,a,u):
    if not .75<=a<1.45:return
    w=min(1,(a-.75)/.7);cam.poe(c)
    for s in(-1,1):c.save();c.translate(s*(60+260*w),0);c.scale(s,1);p=Pena(c,3);p.forma([(0,-150),(-40,-300*w-160),(20,-520*w-170),(120,-600*w-170),(700,-560*w-170),(700,-140)],(96,176,200),4,sombra=((40,104,154),(40,-500),(300,-150)));[p.risco([(40+i*60,-160-420*w),(60+i*60,-160-200*w),(44+i*60,-160)],6,(230,248,250),200) for i in range(8)];c.restore()
Filme('04','04-moises',dict(m=dict(ator=M,cor=am,semi=-.6),i=dict(ator=I,cor=rs),g=dict(ator=None,cor=gp,filtro=TEL,vel=1.12)),[
 Cena('mar',['g1','m1'],[mundo(carros_longe,0,6,k=1.),A(I,'susto',-150,-20),A(M,'parar!',60,20,**dict(obj_f=2.)),po(20,20,.05,1.7),ondas(.8)],((0,1.8,1480),(40,2.05,1560)),fundo='deserto',antes=.1,placa=('EXÉRCITO ATRÁS, MAR À FRENTE',0,255,64),sons=[(0,som.agua,.8),(0,som.raspa),('m1:3',som.susto_,.7)],treme=[('m1:3',18)]),
 Cena('agua',['m2'],[A(M,'falar',-30,20,**fone(mao_t=(104,-40))),ondas(.7)],((10,2.4,1780),(20,2.6,1840)),sons=[(0,som.agua,.5)]),
 Cena('siga',['g2'],[A(M,'raiva',0,20,**fone(mao_t=(96,-10)))],((20,2.8,1960),(30,3.2,2100)),depois=.45,sons=[('g2:0+.9',som.grilo,.5)]),
 Cena('pergunta',['i1'],[A('Arão','raiva',-250,-60,.86),A('Josué','raiva',250,-60,.86,esp=True),A(I,'chamar: venha',0)],((0,1.75,1470),(0,1.95,1540))),
 Cena('caminho',['m3'],[A(M,'não',0,20,**fone(mao_t=lambda t:(96+10*S(t*22)*(t<.8),-20-60*abs(S(t*8))*(t<.8))))],((10,2.3,1740),(10,2.5,1800)),sons=[(.1,som.mola,.5)]),
 Cena('abre',[],[abre,A(I,'olhar ao longe',-170,-10),A(M,'louvar',60,20,desde=.5,obj_f=2.),feixe(.45)],((0,1.6,1430),(0,1.4,1360)),dur=2.5,mudo=.5,fundo=lambda a:'praia' if a<1.45 else 'mar_aberto',tela=clarao(1.42,.5),treme=[(q,8) for q in np.arange(.6,1.6,.1)],sons=[(.55,lambda:som.agua(2.2)),(.5,lambda:som.tremor(1.3),.8),(1.4,som.brilho,.7)]),
 Cena('rota',['g3'],[A(I,'bater palmas',0)],((0,2.1,1590),(0,2.3,1650)),fundo='mar_aberto',sons=[(0,som.plim)]),
 Cena('sabia',['m4'],[A(I,'correr',-150,-10),A(M,'correr',90,20,**fone()),po(-60,10,.1,1.3),po(-160,10,.45,1.3)],((0,1.75,1460),(0,1.95,1530)),fundo='mar_aberto',sons=[(q,som.passo_,.6) for q in np.arange(.05,1.4,.19)]),
 Cena('onze',['g4'],[A(I,'andar',-150,-10),A(M,'andar com cajado',90,20)],((0,1.7,1450),(0,1.8,1480)),fundo='deserto',placa=('11 DIAS','g4:2',255,130),sons=[('g4:2',som.plim)]),
 Cena('atalho',['m5'],[A(I,'susto',-130,-10),A(M,'apontar',80,20,**dict(obj_f=2.))],((0,2.,1550),(40,2.3,1660)),fundo='deserto',depois=.35,mudo=.3,sons=[('m5:2+.45',som.dig,.6)]),
 Cena('anos',[],[passa,A(I,'andar devagar, triste',-150,-10),A(M,'andar com cajado',90,20)],((0,1.65,1450),(0,1.65,1450)),fundo='deserto',dur=2.9,placa=('40 ANOS DEPOIS',.1,255,104),sons=[(.1,som.tambor),(.95,som.baque,.5),(1.9,som.baque,.5)]),
 Cena('pedra',['i2'],[mundo(rocha(3),130,-20,k=1.2),A(I,'apontar',-120)],((20,2.,1540),(40,2.3,1640)),fundo='deserto',mudo=.4),
 Cena('daca',['i3'],[A(M,'olhar em volta',-130,20,obj_f=2.),A(I,'raiva',120,esp=True,**fone())],((0,2.,1550),(60,2.3,1660)),fundo='deserto',sons=[('i3:1',som.vento,.6)],treme=[('i3:3',8)]),
 Cena('pedagio',[],[],((0,1.4,1500),),fundo='deserto',dur=1.7,mudo=True,tela=celular_tela('EVITAR PEDÁGIO',y=900),placa=('LIGADO',.55,250,130,(120,230,140)),sons=[(.05,som.tique),(.55,som.erro,.9)]),
 Cena('quarenta',['i4'],[A(M,'não sei',-140,20,obj_f=2.),A(I,'gritar',110,esp=True,**fone(mao_t=(110,-60)))],((20,1.9,1520),(90,2.5,1740)),fundo='deserto',sons=[('i4:0',som.susto_,.5)],treme=[('i4:0',14),('i4:1',14),('i4:6',22)]),
 Cena('volta',['m6'],[A(M,'apontar para si',0,20,sob_ang=-.7)],((0,2.6,1870),(0,3.,2010)),fundo='deserto',depois=.4,mudo=True,sons=[('m6:4+.4',som.dig)])],
 dict(praia=praia_,mar_aberto=mar_aberto,deserto=deserto),{},dict(estilo='deserto',bpm=126,tom_=2)).comando()
