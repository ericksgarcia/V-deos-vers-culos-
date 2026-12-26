"""Samuel escolhe um rei e o pai esquece um filho (1 Samuel 16:1-13)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
S_,J,V='Samuel','Abraão','Davi pastor'
P=dict(s=dict(n=S_,voz='velho',cor=AZ,x=-220,y=10),j=dict(n=J,voz='nobre',cor=LJ,x=200,y=10,esp=True,k=dict(sorriso=.7)),v=dict(n=V,voz='comico',cor=AM,x=20,y=20,esp=True,pe=lambda z:1040+z*290))
ir=lambda n,m='parado',**k:A(n,m,0,0,esp=True,**k);T3=((0,1.5,1420),(0,1.58,1440));sv=dict(com='sj')
ep('44','44-irmao','casa','Samuel foi escolher um rei na casa de Jessé. O pai esqueceu de um filho.',('SAMUEL PROCURAVA UM REI.','O PAI ESQUECEU UM FILHO.',11),P,[
 ('j','Esse é o mais velho. Alto, forte!','proud salesman father','apontar',T3,{**sv,'tras':[ir('Josué','parado',sorriso=.8,palp=.7)]}),
 ('s','Não é ele.','calm, sure','não',T3,{**sv,'tras':[ir('Josué',palp=1.2,sob_ang=.7)]}),
 ('j','Esse aqui canta!','still selling','apontar',T3,{**sv,'tras':[ir('Judas','louvar',boca=.9)],'sons':[(.1,vento,.6)]}),
 ('s','Também não.','calm','não',T3,{**sv,'tras':[ir('Judas',sob_ang=.7)]}),
 ('j','Esse... é quieto.','running out of qualities',('apontar',do),T3,{**sv,'tras':[ir('Tomé',**seco)],'sons':[(.1,vento,.6)],'antes':.2,'depois':.6,'mudo':True}),
 ('s','Não. Acabou?','patient','não',None,{}),
 ('j','Acabou. Sete.','certain',('sim',{})),
 ('s','Tem certeza?','eyebrow up',('pensar',dict(palp=.7))),
 ('j','Eu sei contar os meus filhos.','offended',('falar',bravo),None,dict(depois=.35)),
 ('s','Pensa bem.','very calm',('parado',dict(palp=.6)),None,dict(antes=.3,depois=.4,mudo=True)),
 ('j','Ah. Tem o Davi.','slowly remembering, embarrassed',('parado',dict(palp=1.3,sob_alt=.7,sorriso=-.3)),'J',dict(antes=.7,depois=.35,mudo=True,sons=[(.2,grilo,.35)])),
 ('s','Você esqueceu de um FILHO?!','losing his prophet calm','gritar','S!',dict(t=.8)),
 ('j','Ele tá com as ovelhas!','as if that explained it','não sei'),
 ('v','Chamou, pai?','cheerful boy',('acenar',dict(sorriso=1.)),T3,dict(com='sjv',x_v=anda(420,20,.7),antes=.1)),
 ('s','É ELE.','awed, certain',('susto',dict(sorriso=.4)),'S',dict(mudo=.5,depois=.3,frente=[feixe(.6)],sons=[(0,brilho,.7)])),
 ('j','ESSE?','genuinely shocked','susto','J!',dict(t=.05)),
 ('v','O que foi que eu fiz?','worried kid',('não sei',do)),
 ('s','Meu filho, você vai ser rei.','solemn, warm','impor as mãos',((-90,1.8,1530),(-90,1.9,1560)),dict(com='sv',mudo=.5,depois=.4,x_v=-60,mv=dict(v=('parado',dict(palp=1.25,sob_alt=.7))))),
 ('v','Legal. Posso acabar de contar as ovelhas?','polite, down to earth',('falar',feliz)),
 ('v','Eu nunca esqueci nenhuma.','innocent, looking at dad',('parado',dict(sorriso=.7,palp=.8,olhar=(.8,0))),((110,1.85,1540),(120,2.,1580)),dict(com='vj',antes=.35,depois=1.,mudo=True,mv=dict(j=('cobrir o rosto',{})),sons=[('@3+.45',dig,.9)]))],
 abre=dict(mv=dict(s='andar',j='acolher',v=None),x_s=anda(-560,-220,2.6)),meio=(0,1.5,1420),estilo='alegre',bpm=106)
