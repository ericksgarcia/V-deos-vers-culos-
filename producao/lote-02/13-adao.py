"""Adao tira a primeira identidade (Genesis 1 a 3). A atendente e o misterio final."""
import sys,os;P_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P_+"/../../personagens2d")
from objetos import *;from filme import *
D1,M='Adão','Marta';ca,cm=(255,224,92),(255,176,206)
MX,AX=150,-150
tedio=dict(palp=.5,sob_ang=0.,sorriso=-.35,olhar=(.2,.2))
bal=mundo(balcao(270,200,'IDENTIDADE'),MX+4,34);pn=mundo(painel(1),0,-640,k=.95)
def moca(mov='parado',**k):return A(M,mov,MX,-14,esp=True,**{**tedio,**k})
def ad(mov='falar',**k):return A(D1,mov,AX,10,**k)
PC=(MX-10,2.65,1960);PA=(AX+10,2.55,1900);DOIS=(0,1.75,1500)
par=lambda z=.05,b=DOIS:(b,(b[0],b[1]*(1+z),b[2]+500*z))
nota=dict(mao_f=lambda t:(70+7*S(t*15),40+3*S(t*30)),ang_f=20,cam_f=1)
def pisca(*T):return lambda c,a,u:c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=cor((6,6,18),235))) if any(t<=a<t+d for t,d in T) else None
Filme('13','13-adao',dict(z=dict(ator=None,cor=(255,255,255),vel=1.12),a=dict(ator=D1,cor=ca,vel=1.1,pausa=.25),m=dict(ator=M,cor=cm,vel=1.12,pausa=.2)),[
 Cena('abre',['z1'],[moca('bocejar'),bal,ad('acenar',sorriso=1.2),mundo(cones,-20,120,k=1.)],((0,1.5,1440),(0,1.68,1490)),antes=.05,depois=.35,tela=abertura(('ADÃO FOI TIRAR',0),('A PRIMEIRA IDENTIDADE DA HISTÓRIA',.7),tam=54),sons=[(0,som.plim,.6)]),
 Cena('mae',['m1','a1'],[pn,moca(**nota),bal,ad('não sei',sorriso=.6)],par(),depois=.2),
 Cena('falecida',['m2'],[moca(sob_alt=.3,**nota),bal],(PC,(PC[0],2.75,1990)),antes=.3,depois=.1,mudo=.5),
 Cena('nunca',['a2'],[ad('não',sorriso=.7)],(PA,(PA[0],2.7,1950)),depois=.35),
 Cena('pai',['m3'],[moca('suspirar',**nota),bal],(PC,(PC[0],2.75,1990)),depois=.1),
 Cena('todolugar',['a3'],[pn,moca(),bal,ad('apontar para o céu',sorriso=1.2)],par(.08),depois=.3,sons=[('a3:5',som.brilho,.4)]),
 Cena('idade',['m4','a4'],[pn,moca(**nota),bal,ad('apontar para si',sorriso=1.)],((0,1.8,1520),(0,1.9,1550)),depois=.4,mudo=.5),
 Cena('civil',['m5','a5'],[pn,moca(**nota),bal,ad('bater palmas',sorriso=1.4)],((0,1.85,1530),(-20,1.95,1560)),depois=.1,sons=[('a5',som.plim,.6)]),
 Cena('umasemana',['m6'],[moca('susto',palp=1.15,sob_alt=1.,sob_ang=.2),bal],murro(*PC,3.4,2220,.5),depois=.25,treme=[('m6:2',18)],sons=[('m6:2',som.susto_,.6)]),
 Cena('girafa',['a6'],[ad('não sei',sorriso=.2,sob_ang=.3)],((AX,2.6,1920),(AX,2.95,2030)),antes=.35,depois=.65,mudo=True,sons=[('a6:6+.6',som.dig,.6)]),
 Cena('onde',['m7'],[pn,moca('falar',palp=.95,sob_alt=.6,sorriso=.5,tronco=9),bal,ad('sim')],par(.08)),
 Cena('costela',['a7'],[ad('pensar',sob_ang=.4)],((AX,2.4,1840),(AX,2.95,2030)),depois=.7,mudo=.3,sons=[('a7:9+.5',som.dig,.5)]),
 Cena('bebeu',['m8'],[moca(palp=.75,sob_ang=.7,cab=5),bal],((PC[0],2.7,1980),(PC[0],3.1,2110)),antes=.4,depois=.4,mudo=True),
 Cena('residencia',['m9'],[pn,moca(**nota),bal,ad('susto')],par(.05),depois=.45),
 Cena('despejado',['a8'],[ad('enxugar a lágrima')],((AX,2.6,1920),(AX,2.9,2020)),mudo=.3,sons=[('a8:2',som.triste,.4)]),
 Cena('fruta',['a9'],[pn,moca(palp=.8),bal,ad('chorar')],par(.08),depois=.2),
 Cena('cara',['m10'],[moca('pensar',palp=.9,sob_alt=.5),bal],(PC,(PC[0],2.8,2000)),depois=.1),
 Cena('carissima',['a10'],[ad('chorar',lagrima=1.)],((AX,2.9,2020),(AX,3.4,2180)),antes=.25,depois=.7,mudo=True),
 Cena('proximo',['m11'],[pn,moca('chamar: venha'),bal,ad('virar para olhar')],((0,1.75,1500),(-30,1.6,1450)),depois=.6,mudo=True,sons=[('m11:1+.7',som.grilo,.5)]),
 Cena('soeu',['a11'],[pn,moca(palp=.6,sorriso=0.),bal,ad('olhar em volta',sob_ang=.6)],((0,1.7,1490),(0,1.85,1540)),antes=.3,depois=.4,mudo=True,tela=pisca((1.6,.07),(1.8,.05),(2.6,.1)),sons=[(1.6,som.estalo,.5),(1.8,som.estalo,.4)]),
 Cena('quem',['a12'],[pn,moca(volta=0.,palp=1.1,sorriso=.9,olhar=(0.,0.),sob_ang=0.),bal,ad('medo')],((60,2.,1600),(110,2.7,1900)),antes=.5,depois=.5,mudo=True,tela=pisca((.1,.06),(1.95,.09)),sons=[(0,lambda:som.tremor(2.6),.6)]),
 Cena('sumiu',[],[pn,mundo(balcao(270,200,'JÁ VOLTO'),MX+4,34),A(D1,'susto',AX,10,some=lambda a:a>=.45),mundo(papel('ADÃO','Nº 1',.6),MX,-190)],((0,1.75,1500),(0,1.75,1500)),dur=1.35,mudo=True,tela=pisca((0,.45)),sons=[(0,som.dig,.9),(.45,som.susto_,.8)],treme=[(.45,16)])],
 dict(reparticao=reparticao),{},dict(estilo='malandra',bpm=100,tom_=2),pasta=P_,aos_poucos='fixo').comando()
