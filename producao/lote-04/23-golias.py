"""Davi e Golias, versao da conversa (1 Samuel 17:17-50)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
G,D_='Golias','Davi pastor'
qj=dict(mt=queijo,**segura(mao_t=(70,40),ang_t=-20))
P=dict(g=dict(n=G,voz='nobre',cor=LJ,x=170,esp=True,semi=-2.,pe=lambda z:1040+z*475,z=.8),i=dict(n=D_,voz='comico',cor=AM,x=-190,y=24,semi=2.,pe=lambda z:1040+z*300))
D2=((-10,1.4,1480),(-10,1.5,1520))
def tomba(a):return 0
ep('23','23-golias','vale','Golias desafiou um exército por quarenta dias. Mandaram o entregador de queijo.',('GOLIAS DESAFIOU UM EXÉRCITO.','MANDARAM O MENINO DO QUEIJO.',7),P,[
 ('g','Quem vai lutar comigo?!','huge bully, booming','gritar',None,dict(treme=[('@0',12)])),
 ('i','Eu.','small, simple, brave',('acenar',{}),D2,dict(com='gi',mv=dict(g=('olhar ao longe',{})))),
 ('g','Quem falou?','confused giant','olhar em volta'),
 ('i','Aqui embaixo.','polite',('acenar',{}),None,dict(depois=.1)),
 ('g','Onde?','confused, looking around','olhar ao longe'),
 ('i','Mais embaixo.','patient',('sim',{}),D2,dict(com='gi',mv=dict(g=('parado',dict(olhar=(.5,.9),cab=9)))) ),
 ('g','Isso é uma criança?','insulted','apontar',D2,dict(com='gi',depois=.15,mv=dict(i=('parado',qj)))),
 ('i','Eu vim trazer queijo.','sincere, friendly',('falar',qj),None,dict(antes=.2,depois=.5,mudo=True,sons=[('@3+.4',grilo,.4)])),
 ('g','Então deixa o queijo e vai embora.','tempted, trying to be tough',('falar',dict(palp=.7))),
 ('i','Não. Você falou mal do meu Deus.','serious now, firm',('não',bravo),D2,dict(com='gi',mudo=.4)),
 ('g','E você vai fazer o quê? Com esse pauzinho?','mocking laugh','rir'),
 ('i','O pau é pra ovelha.','calm, explaining','não',None,dict(depois=.1)),
 ('i','Pra você é a pedra.','calm, deadpan',('parado',seco),None,dict(antes=.2,depois=.4,mudo=True)),
 ('g','Que pedra?','suddenly unsure',('parado',dict(palp=1.1,sob_ang=.5)),None,dict(antes=.2,depois=.2,mudo=True)),
 ('-','',None,None,((-20,1.4,1480),(120,1.7,1560)),dict(com='gi',dur=1.9,mv=dict(i='atirar com força',g=(lambda t:D['susto'](0) if t<.75 else D['cair'](t-.75),{})),tras=[mundo(lambda c,p:pedra(p,0,8,.32),lambda a:-150+(250*min(1,max(0,(a-.55)/.18))),lambda a:-330-250*min(1,max(0,(a-.55)/.18)) if .5<a<.76 else 900)],sons=[(.5,vento,.8),(.74,som.estalo,1.),(1.45,baque,1.)],treme=[(.75,12),(1.45,30)],mudo=True)),
 ('i','Moço?','innocent, slightly worried',('olhar ao longe',dict(sob_ang=.4)),((100,1.25,1450),(100,1.32,1470)),dict(com='gi',mv=dict(g=('cair',dict(desde=3.))),antes=.3,depois=.4,mudo=True)),
 ('i','Alguém ainda quer o queijo?','innocent, to the crowd',('falar de frente',qj),((-190,2.1,1640),(-190,2.35,1710)),dict(com='i',antes=.4,depois=.9,mudo=True,sons=[('@4+.45',dig,.9)]))],
 abre=dict(cam=((0,1.15,1370),(0,1.3,1420)),mv=dict(g='gritar',i=('andar',qj)),x_i=anda(-520,-190,2.6)),estilo='marcha',bpm=112)
