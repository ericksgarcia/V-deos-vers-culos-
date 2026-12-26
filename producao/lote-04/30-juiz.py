"""A viuva insistente e o juiz (Lucas 18:1-8)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
V,J,S_='Viúva idosa','Pilatos','Mateus'
P=dict(v=dict(n=V,voz='esposa',cor=RS,x=-240,y=16,semi=-1.,k=dict(sorriso=.6)),j=dict(n=J,voz='nobre',cor=LJ,x=215,y=4,esp=True,k=seco,na_frente=[mundo(balcao(260,140,'JUIZ'),215,40)]),s=dict(n=S_,voz='comico',cor=AZ,x=-15,y=0))
sem_mesa=dict(P['j'],na_frente=[]);so_j=lambda mv,x=60,**k:A(J,mv,x,0,esp=True,**k)
ep('30','30-juiz',('reparticao','rua','casa'),'O juiz não tinha medo de ninguém. Até conhecer essa viúva.',('ESSE JUIZ NÃO TEMIA NINGUÉM.','ATÉ CONHECER A VIÚVA.',7),P,[
 ('v','Bom dia. Quero justiça.','sweet, polite old lady','falar'),
 ('j','Volta amanhã.','bored judge, not looking up',('ler o pergaminho',seco),None,dict(depois=.1)),
 ('v','Bom dia. Quero justiça.','exactly the same sweet tone','falar',None,dict(sons=[(0,som.galo,.4)])),
 ('j','Já é amanhã?','confused','olhar em volta'),
 ('v','Já.','sweet','sim',None,dict(depois=.15)),
 ('j','Então volta semana que vem.','annoyed','não'),
 ('v','Eu trouxe cadeira.','cheerful',('sentar',dict(sorriso=1.)),((-50,1.45,1410),(-50,1.52,1430)),dict(com='vj',tras=[mundo(cadeira,-270,20,k=1.)],antes=.3,depois=.45,mudo=True,sons=[('@2+.35',baque,.6)])),
 ('s','Doutor, ela trouxe almoço.','whispering, scared clerk','sussurrar'),
 ('j','Ai! Que susto!','jump scare, yelping','susto',((-90,1.6,1470),(-90,1.7,1500)),dict(com='v',fundo='rua',frente=[so_j('susto',60)],antes=.4,sons=[(.35,susto,.7)],treme=[('@0',16)])),
 ('v','Bom dia. Quero justiça.','same sweet tone, at night','falar','V',dict(fundo='rua')),
 ('j','Aqui é a minha CASA!','losing it','gritar',((60,2.4,1820),(60,2.8,1950)),dict(com='',fundo='rua',tras=[so_j('gritar',60)])),
 ('v','Bonita. Quero justiça.','appreciative, then same tone',('olhar em volta',dict(sorriso=1.)),'V',dict(fundo='rua',antes=.25,depois=.6,mudo=True,sons=[('@2+.4',dig,.6)])),
 ('j','ASSINA! Dá tudo pra ela!','complete breakdown','gritar','J!',dict(t=.2,treme=[('@0',14)])),
 ('v','Obrigada, doutor. Deus abençoe!','radiant, sweet','acenar',None,dict(depois=.3,sons=[(0,brilho,.4)])),
 ('s','Que paz, né?','relieved','suspirar','D',dict(sem='v',antes=.4,mudo=True)),
 ('j','Que horas ela costuma vir?','quiet, lonely, looking at the door',('parado',dict(do,olhar=(-.8,0))),((215,2.4,1800),(215,2.6,1860)),dict(com='j',antes=.7,depois=1.,mudo=True,sons=[('@4+.45',dig,.8)]))],
 meio=(0,1.5,1430),abre=dict(mv=dict(v='andar',j=('ler o pergaminho',seco)),x_v=anda(-560,-240,2.6)),estilo='malandra',bpm=112)
