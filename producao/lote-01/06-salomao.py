"""Salomao e o carregador (1 Reis 3:16-28). A rainha usa o desenho da Ester, mas aqui e so 'esposa do rei'."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../personagens2d")
from objetos import *;from filme import *
R,K,N,Q='Rei Salomão','Menino','Menina','Rainha Ester';am,az,vd,rs=(255,214,74),(130,214,255),(180,240,150),(255,176,206)
esp_=lambda g=0:(lambda c,p:(c.rotate(g),espada_g(c,p)))
puxa=dict(mao_t=lambda t:(98+5*S(t*17),6),mao_f=lambda t:(70+5*S(t*17+1),24),dedos_t=PU,dedos_f=PU,ang_t=-20,ang_f=-20,tronco=lambda t:-12+3*S(t*5),cam_t=1,cam_f=1)
fio=lambda e=1.,x0=-128,x1=128,y=-152:mundo(carregador(((x0,0),(x1,0)),e),0,y)
kids=lambda mk='raiva',mn='gritar',**z:[A(N,mn,-215,40,**{**puxa,**z}),A(K,mk,215,40,esp=True,**{**puxa,**z})]
cm=lambda r='':dict(mt=lambda c,p:(c.scale(.95,.95),carregador_mao(r)(c,p)),**segura(mao_t=(98,-24)))
ERG=dict(mao_t=(70,-150),ang_t=-95,dedos_t=SEG,cam_t=1,cot_t=1)
desce=dict(mt=lambda c,p,a:(c.rotate(-10+100*min(1,max(0,a-.12)/.14)),espada_g(c,p)),mao_t=lambda t:(60+34*min(1,max(0,t-.12)/.14),-150+120*min(1,max(0,t-.12)/.14)),ang_t=-60,dedos_t=SEG,cam_t=1,cot_t=1)
Filme('06','06-salomao',dict(r=dict(ator=R,cor=am,semi=-.8),q=dict(ator=Q,cor=rs,semi=.6),k=dict(ator=K,cor=az,semi=-.6),a=dict(ator=N,cor=vd,semi=1.4,vel=1.2)),[
 Cena('corta',['r1'],[A(R,'gritar',0,-40,**desce)]+kids()+[fio()],((0,1.7,1440),(0,1.95,1520)),antes=.18,sons=[(.05,som.vento),(.24,som.metal),('r1:4',som.susto_,.6)],treme=[(.26,24)],tela=bateria(1)),
 Cena('meu',['a1','k1'],kids('gritar','gritar')+[fio(1.)],((0,1.72,1420),(0,1.85,1450)),sons=[(0,som.mola,.6),('k1',som.mola,.6)],treme=[('k1',8)]),
 Cena('dois',['r2'],[A(R,'pensar',0)],((0,2.4,1780),(0,2.8,1920)),mudo=.4,sons=[(0,som.tambor),('r2:2',som.tambor)]),
 Cena('pode',['k2'],[A(K,'bater palmas',0)],((0,3.,1520),(0,3.3,1560)),sons=[(0,som.plim,.7)]),
 Cena('tadinho',['a2'],[A(N,'chorar',0)],((0,3.,1520),(0,3.5,1600)),sons=[('a2:1',som.triste,.45)]),
 Cena('parem',['r3'],[A(R,'parar!',0)],((0,2.4,1780),(0,2.7,1890)),mudo=True,sons=[(0,som.metal,.6)],treme=[(.02,10)]),
 Cena('ama',['r4'],[A(R,'apontar para o céu',0),feixe(.5)],((0,2.1,1620),(0,2.3,1690)),mudo=.35,sons=[(0,som.brilho,.7)],depois=.4),
 Cena('entao',['a3'],[A(R,'mão no coração',-90,-30),A(N,'pular',110,30,esp=True,mt=lambda c,p:(c.scale(.8,.8),carregador_mao('')(c,p)),**segura(mao_t=(70,-20)))],((20,2.,1520),(40,2.2,1570))),
 Cena('nao',['r5'],[A(R,'não',0)],((0,2.8,1940),(0,3.2,2080)),antes=.3,depois=.5,mudo=True,sons=[('r5:0+.5',som.dig,.6)]),
 Cena('sumiu',['r6'],[A(R,'raiva',-20,**cm('DO REI'))],((20,2.3,1720),(40,2.8,1880)),placa=('PROPRIEDADE DO REI','r6:4',255,84),sons=[('r6:4',som.plim)]),
 Cena('rainha',['q1'],[A(R,'susto',-130),A(Q,'apontar para si',anda(520,130,.35),esp=True),po(200,10,.3,1.4)],((0,1.85,1500),(40,2.05,1560)),sons=[(0,som.vento,.8),(.35,som.baque,.6)],treme=[(.35,10)]),
 Cena('meio',['q2'],[A(N,'rir',-215,40),A(K,'rir',215,40,esp=True),A(Q,'raiva',0,-20,mt=esp_(8),**ERG)],((0,1.75,1460),(0,2.,1540)),sons=[(0,som.metal)],treme=[('q2:4',16)]),
 Cena('levar',['r7'],[A(R,'chorar',0,mt=lambda c,p:(c.scale(1.1,1.1),carregador_mao('')(c,p)),mao_t=(58,52),ang_t=-70,dedos_t=SEG,cam_t=1,mao_f=(64,40),cam_f=1)],((0,2.4,1780),(0,3.,1990)),depois=.55,tela=lambda c,a,u:bateria(1 if a<2.1 else 0)(c,a,u),sons=[('r7:4',som.triste,.4),(2.1,som.erro)])],
 dict(trono=trono),{},dict(estilo='marcha',bpm=120,tom_=3)).comando()
