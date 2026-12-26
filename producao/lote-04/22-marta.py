"""Marta e Maria (Lucas 10:38-42). Jesus so e citado; a licao dele fica inteira."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
M,R,L='Marta','Maria Madalena','Lázaro'
fu=[0.];pn=lambda z:mundo(panela(z),345,-6,k=1.)
P=dict(m=dict(n=M,voz='esposa',cor=RS,x=205,y=6,esp=True),r=dict(n=R,voz='crianca',cor=AM,x=-225,y=6,semi=-3.,k=dict(sorriso=.8)),l=dict(n=L,voz='comico',cor=AZ,x=0,y=0))
ep('22','22-marta','casa','Jesus foi visitar três irmãos. Só uma foi pra cozinha.',('JESUS VISITOU 3 IRMÃOS.','SÓ UMA FOI PRA COZINHA.',5),P,[
 ('m','Maria, me ajuda aqui?','busy, stressed woman','chamar: venha'),
 ('r','Shh. Tô ouvindo.','calm, dreamy, whispering',('sussurrar',dict(palp=.8))),
 ('m','Eu também queria ouvir!','frustrated','raiva'),
 ('r','Então senta.','simple, sweet','sim',None,dict(depois=.3)),
 ('m','E quem mexe a panela?','indignant','não sei'),
 ('r','Ninguém.','serene','parado','R',dict(antes=.2)),
 ('m','E queima?','suspicious',('pensar',dict(sob_ang=-.6))),
 ('r','Queima.','totally at peace',('sim',dict(sorriso=1.,palp=.7)),None,dict(antes=.35,depois=.5,mudo=True,sons=[('@+.5',grilo,.3)])),
 ('m','Lázaro! Fala alguma coisa!','desperate, calling her brother','gritar','D',dict(mv=dict(l='susto'))),
 ('l','O cheiro tá ótimo.','sincere, slow, harmless',('sim',feliz),None,dict(depois=.4,sons=[('@3+.4',dig,.6)])),
 ('m','Eu vou reclamar com Jesus!','determined, fuming','apontar','D',dict(x_m=lambda a:205+700*max(0,a-1.2)**1.5,depois=.5,sons=[(1.4,vento,.5)])),
 ('l','E aí? Falou?','curious, gentle','falar','D',dict(antes=.5,mv=dict(m=('suspirar',do)))),
 ('m','Falei. Ele disse que eu ando agitada com muita coisa.','embarrassed, softer',('enxugar a lágrima',do),None,dict(mudo=.4)),
 ('m','E que a Maria escolheu a melhor parte.','moved, quiet','mão no coração','M',dict(depois=.35,mudo=.4,sons=[(0,brilho,.4)],frente=[feixe(.35)])),
 ('l','Senta, então.','kind','chamar: venha'),
 ('m','Que paz.','long relieved sigh, happy',('suspirar',dict(sorriso=1.1,palp=.2)),((40,1.5,1430),(60,1.6,1450)),dict(com='mrl',antes=.6,depois=.4,mudo=True,mv=dict(r=('parado',dict(sorriso=1.)),l=('parado',dict(sorriso=.9))),tras=[mundo(panela(1.),345,-6)])),
 ('m','Alguém tá sentindo um cheiro?','slowly realizing, alarmed',('parado',dict(palp=1.2,sob_alt=.8,sorriso=-.4)),((215,2.3,1810),(60,1.5,1430)),dict(com='mrl',antes=.6,depois=.9,mudo=True,mv=dict(r=('parado',dict(sorriso=1.)),l=('parado',dict(sorriso=.9))),tras=[mundo(panela(1.6),345,-6)],sons=[('@4+.4',dig,.9)]))],
 meio=(20,1.52,1430),abre=dict(mv=dict(m='andar apressado',r=('parado',dict(sorriso=1.)),l='acenar'),x_m=anda(420,205,2.)),tras=[mundo(panela(.2),345,-6)],estilo='alegre',bpm=108)
