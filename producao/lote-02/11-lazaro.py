"""Lazaro volta ao trabalho (Joao 11). O alvo da piada e o chefe e a burocracia, nunca o milagre."""
import sys,os;P_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P_+"/../../personagens2d")
from objetos import *;from filme import *
L,M,K='Lázaro','Mateus','Marta';cl,cm,ck=(255,224,92),(150,220,255),(255,176,206)
MX,LX=150,-150
bal=mundo(balcao(270,200,'PONTO'),MX+4,34)
tedio=dict(palp=.52,sob_ang=0.,sorriso=-.35,olhar=(.3,.15))
def chefe(mov='parado',**k):return A(M,mov,MX,-14,esp=True,**{**tedio,**k})
def laz(mov='falar',**k):return A(L,mov,LX,10,**k)
PC=(MX-10,2.75,2010);PL=(LX+10,2.55,1900);DOIS=(0,1.75,1500)
par=lambda z=.04,b=DOIS:(b,(b[0],b[1]*(1+z),b[2]+40*z/.04*.5))
at=dict(mt=papel('ATESTADO','DE ÓBITO',.95),mao_t=(104,-34),ang_t=-60,dedos_t=SEG,cam_t=1,cot_t=1)
Filme('11','11-lazaro',dict(z=dict(ator=None,cor=(255,255,255),vel=1.14),l=dict(ator=L,cor=cl,vel=1.12,pausa=.22),c=dict(ator=M,cor=cm,vel=1.12,semi=-.5,pausa=.2),k=dict(ator=K,cor=ck,vel=1.1,semi=.6)),[
 Cena('abre',['z1'],[chefe('escrever no chão',quadril=(0,-158),tronco=4),bal,A(L,'correr',anda(-520,LX,1.5,1.2),10,some=lambda a:a<2.75),A(L,'suspirar',LX,10,some=lambda a:a>=2.75),po(LX,10,2.7,1.2)],((40,1.62,1500),(10,1.72,1510)),antes=.05,depois=.2,tela=abertura(('LÁZARO PASSOU 4 DIAS MORTO.',0),('NA SEGUNDA, FOI TRABALHAR.',1.95),tam=62),sons=[(0,som.plim,.6)]+[(q,som.passo_,.5) for q in np.arange(1.3,2.7,.17)]+[(2.72,som.baque,.7)],treme=[(2.72,12)]),
 Cena('quatro',['c1'],[chefe(),bal],(PC,(PC[0],2.9,2060)),depois=.35),
 Cena('morto',['l1'],[chefe(),bal,laz('falar')],par(),depois=.1),
 Cena('segunda',['c2'],[chefe('suspirar'),bal],(PC,(PC[0],2.95,2070)),depois=.55,mudo=.3),
 Cena('mortomorto',['l2'],[laz('não')],murro(*PL,3.3,2150,1.05),antes=.1,sons=[('l2:2',som.tambor,.7)],treme=[('l2:2',10)]),
 Cena('enterrado',['l3','c3'],[chefe(),bal,laz('gritar')],par(.06),depois=.3,treme=[('l3:2',10)]),
 Cena('caverna',['l4'],[laz('apontar para si',sob_ang=-.5)],(PL,(PL[0],2.9,2000)),treme=[('l4:3',8)]),
 Cena('naopega',['c4'],[chefe(palp=.8,sob_alt=.7,sob_ang=.3),bal],((PC[0],3.,2100),(PC[0],3.15,2150)),antes=.35,depois=.25,mudo=True),
 Cena('olha',[],[chefe(palp=.8,sob_alt=.7),bal,laz('parado',volta=0.,palp=.7,olhar=(0.,0.),sorriso=-.5)],((0,1.75,1500),(-70,2.05,1610)),dur=1.25,mudo=True,sons=[(.25,som.grilo,.5)]),
 Cena('atestado',['l5'],[chefe(),bal,laz('falar',sorriso=.9,**at)],par(),sons=[('l5:1',som.vento,.4)]),
 Cena('obito',['c5'],[chefe('ler o pergaminho',palp=.7,obj_f=0.,obj_t=0.,mt=papel('ATESTADO','DE ÓBITO',.9)),bal],(PC,(PC[0],2.9,2060)),depois=.2,sons=[('c5:5',som.tambor,.6)]),
 Cena('e',['l6'],[laz('sim',sorriso=.6,sob_ang=.9)],((LX,3.1,2110),(LX,3.2,2150)),antes=.2,depois=.45,mudo=True),
 Cena('quandovolta',['c6'],[chefe('não',palp=.6),bal,laz('susto')],par(.06),depois=.25),
 Cena('regra',['c7'],[chefe('ensinar',palp=.55),bal],(PC,(PC[0],2.95,2070)),depois=.2),
 Cena('soueu',['l7'],[laz('gritar')],murro(*PL,3.4,2200,.75),treme=[('l7:4',20)],sons=[('l7:4',som.susto_,.5)],depois=.12),
 Cena('parente',['c8'],[chefe(palp=.34,sob_ang=-.7,cab=4),bal],((PC[0],2.9,2060),(PC[0],3.7,2330)),antes=.5,depois=.75,mudo=True,sons=[(.05,som.grilo,.35)]),
 Cena('proximo',['l8'],[laz('não sei',sob_ang=1.,sorriso=-.3)],(PL,(PL[0],2.75,1960)),antes=.15,depois=.5,mudo=.4,sons=[('l8:5+.45',som.dig,.6)]),
 Cena('vaquinha',['k1'],[chefe(),bal,laz('virar para olhar'),A(K,'chamar: venha',lambda a:-440+80*min(1,a/.25),44,1.02)],((-130,1.5,1420),(-140,1.6,1450)),antes=.2,sons=[(.05,som.piu,.5)]),
 Cena('tocado',['l9'],[laz('mão no coração',sob_ang=1.1,sorriso=.7,lagrima=.6)],(PL,(PL[0],2.9,2010)),depois=.2,mudo=.3,sons=[(0,som.brilho,.4)]),
 Cena('dezreais',['k2'],[A(K,'falar',-370,44,1.02),laz('mão no coração',sob_ang=1.1,sorriso=.7)],((-262,2.1,1690),(-262,2.25,1735)),depois=.35,mudo=.5),
 Cena('propria',['l10'],[chefe('sim'),bal,laz('raiva')],murro(-60,1.9,1560,2.45,1790,1.1,-130),treme=[('l10:6',18)],sons=[('l10:6',som.susto_,.5)]),
 Cena('morrer',['l11'],[laz('cobrir o rosto')],((LX,2.4,1800),(LX,2.6,1860)),mudo=.4,depois=.1,sons=[('l11:3',som.triste,.35)]),
 Cena('avisa',['c9'],[chefe('gritar',palp=1.,sob_ang=-1.2),bal,laz('susto')],murro(60,1.9,1560,2.9,2060,1.05,MX-20),depois=.3,treme=[('c9:1',14),('c9:5',26)],sons=[('c9:0',som.susto_,.5),('c9:5',som.baque)])],
 dict(reparticao=reparticao),{},dict(estilo='malandra',bpm=104),pasta=P_,aos_poucos='fixo').comando()
