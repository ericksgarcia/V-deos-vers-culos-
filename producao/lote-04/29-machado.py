"""O machado que boiou (2 Reis 6:1-7)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
E_,T_,D_='Eliseu','Tiago','Mateus'
P=dict(e=dict(n=E_,voz='velho',cor=AZ,x=170,y=0,esp=True),t=dict(n=T_,voz='comico',cor=AM,x=-190,y=10),u=dict(n=D_,voz='nobre',cor=LJ,x=180,y=6,esp=True))
cab=dict(mt=machado(True,False,-1),**segura(mao_t=(112,8),ang_t=-60));mc=dict(mt=machado(True,True,-1),**segura(mao_t=(112,8),ang_t=-60))
bo=lambda t0:mundo(machado(False,True),50,lambda a:60 if a<t0 else -20+6*S(a*3),lambda a:-20+8*S(a*2),k=lambda a:1.4 if a>=t0 else .001)
ep('29','29-machado','praia','O machado caiu no rio. E era emprestado.',('O MACHADO CAIU NO RIO.','E ERA EMPRESTADO.',5),P,[
 ('t','Mestre, aconteceu uma coisa.','nervous young man',('falar',dict(cab,**do)),None,dict(sem='u')),
 ('e','Grave?','calm old teacher',('parado',dict(sob_alt=.5))),
 ('t','Depende. O senhor conhece o dono do machado?','stalling, guilty',('falar',dict(cab,**do))),
 ('e','Que machado?','puzzled','pensar'),
 ('t','O que eu não tenho mais.','ashamed, tiny voice',('parado',dict(cab,sob_ang=1.)),None,dict(antes=.25,depois=.5,mudo=True,sons=[('@5+.3',triste,.3)])),
 ('e','Caiu onde?','sigh, patient','suspirar'),
 ('t','Ali. Fez um glub bem definitivo.','grim, precise','apontar',None,dict(depois=.3)),
 ('e','Me dá um graveto.','calm',('falar',dict(mt=graveto,**segura(mao_t=(90,20)))),'E',{}),
 ('-','',None,None,((20,1.6,1470),(10,1.75,1500)),dict(com='et',dur=1.7,mv=dict(e='atirar com força',t='olhar ao longe'),tras=[bo(1.15)],mudo=True,sons=[(.45,vento,.6),(.8,som.agua,.6),(1.15,plim,.8)])),
 ('t','Mestre... ele tá BOIANDO.','stunned','susto',((0,1.6,1470),(-40,1.9,1560)),dict(com='et',tras=[bo(-1)])),
 ('e','Pega.','casual',('parado',dict(sorriso=.5)),None,dict(depois=.1)),
 ('t','Mas ferro não boia!','scientific crisis','não sei'),
 ('e','Esse boia. Pega.','patient, amused',('sim',dict(sorriso=.9)),None,dict(depois=.35,mudo=.3)),
 ('u','E aí, cadê o meu machado?','loud cheerful owner','falar',((0,1.6,1460),(0,1.7,1490)),dict(com='ut',x_u=anda(520,180,.7),mv=dict(t=('susto',mc)))),
 ('t','Aqui! Inteirinho!','too fast, fake smile',('falar',dict(mc,sorriso=1.4)),None,{}),
 ('u','E por que ele tá molhado?','suspicious',('pensar',dict(palp=.6)),None,{}),
 ('t','Eu lavei.','frozen, lying badly',('parado',dict(mc,sorriso=1.3,palp=1.2)),None,dict(antes=.4,depois=.5,mudo=True,sons=[('@1+.4',grilo,.3)])),
 ('u','Que capricho! Leva o serrote também!','delighted, generous',('rir',{}),None,{}),
 ('t','Não. Não, senhor. Obrigado.','traumatized, looking at the river',('não',dict(palp=1.2,olhar=(.9,.2))),'T',dict(antes=.4,depois=1.,mudo=True,sons=[('@3+.4',som.agua,.4),('@3+.55',dig,.8)]))],
 abre=dict(mv=dict(t='colher com a foice',e='parado',u=None),sons=[(0,plim,.6),(1.4,som.agua,.8)]),estilo='alegre',bpm=108)
