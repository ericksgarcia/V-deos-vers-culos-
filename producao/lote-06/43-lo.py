"""A mulher de Lo (Genesis 19:15-26)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
L,E_,A_='Abraão','Sara','Anja';SL='Sara de sal'
P=dict(a=dict(n=A_,voz='nobre',cor=AZ,x=-235,y=0,k=dict(sob_ang=-.3)),l=dict(n=L,voz='velho',cor=AM,x=110,y=10),e=dict(n=E_,voz='esposa',cor=RS,x=-110,y=6))
est=mundo(lambda c,p:None,0,0)
fg=lambda **k:('andar apressado',k)
def pose_sal(t):q=dict(D['falar'](1.2));q.update(cab=-14,olhar=(-.9,0),palp=1.2,piscar=0,boca=.5,mao_t=(40,170),ang_t=120);return q
LO=((0,1.6,1460),(20,1.72,1490))
ep('43','43-lo','cidade_fogo','O anjo deu uma única regra pra família de Ló: não olhar pra trás.',('O ANJO DEU UMA REGRA SÓ:','NÃO OLHA PRA TRÁS.',10),P,[
 ('a','Corram. E não olhem pra trás.','firm, urgent angel','apontar',None,{}),
 ('l','Entendido!','obedient','sim',LO,dict(com='le')),
 ('e','Eu apaguei o fogo da cozinha?','worried, walking',fg(sob_ang=.7),None,dict(depois=.15)),
 ('l','Não olha.','quick',fg()),
 ('e','Eu não vou olhar. Eu só tô pensando.','defensive',fg(sob_ang=.5)),
 ('l','Pensa pra frente.','firm',('apontar',{}),None,dict(depois=.2)),
 ('e','Que barulho foi esse?','tempted',fg(palp=1.2,olhar=(-.8,0)),None,dict(sons=[(0,tamb,1.),(.15,baque,.8)],treme=[(0,16)])),
 ('l','Não importa.','through his teeth',fg(**bravo)),
 ('e','Parecia lá em casa.','very worried',fg(sob_ang=.9)),
 ('l','Não é mais a nossa casa.','gentle, sad',('suspirar',do),None,dict(mudo=.4)),
 ('e','E as minhas panelas?','heartbroken','mão no coração'),
 ('l','A gente compra outras.','patient',fg()),
 ('e','Era o jogo COMPLETO, Ló!','voice breaking','gritar','E!',dict(t=.4,depois=.2)),
 ('l','Amor. Falta pouco. É só não olhar.','begging, tender',('orar de pé',{})),
 ('e','Tá bom.','calm, too calm',('sim',dict(palp=.7,sorriso=.4)),None,dict(antes=.3,depois=.4,mudo=True)),
 ('l','Isso. Viu? Não é difícil.','relieved, walking, not turning back',fg(sorriso=.9),((110,1.9,1580),(110,2.,1600)),dict(com='l',depois=.1)),
 ('l','Você tá indo muito bem.','proud, encouraging',('andar',dict(sorriso=1.)),((110,1.9,1580),(30,1.5,1450)),dict(com='l',tras=[A(SL,pose_sal,-190,6)],depois=.5,mudo=True,sons=[('@4+.3',plim,.6)])),
 ('l','Amor?','smile fading, not turning around',('parado',dict(palp=1.1,sob_ang=.6)),((30,1.5,1450),(20,1.6,1470)),dict(com='l',tras=[A(SL,pose_sal,-190,6)],antes=.3,depois=.8,mudo=True,sons=[('@+.4',grilo,.4)])),
 ('l','Você olhou, né?','quiet, resigned, sad',('suspirar',dict(palp=.4,sob_ang=.9)),((110,2.4,1840),(110,2.55,1880)),dict(com='l',antes=.2,depois=1.,mudo=True,sons=[('@2+.45',dig,.8)]))],
 fichas={SL:de_sal(ELENCO[E_])},abre=dict(mv=dict(a='apontar',l='andar apressado',e='andar apressado'),x_l=anda(-20,110,3.),x_e=anda(-230,-110,3.),sem='a'),meio=(0,1.5,1420),estilo='marcha',bpm=122)
