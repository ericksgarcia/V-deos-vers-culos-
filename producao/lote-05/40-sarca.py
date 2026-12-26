"""Moises tenta recusar a missao (Exodo 3 e 4). Deus e citado, nunca representado."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
M,R,A_='Moisés','Miriã','Arão'
P=dict(m=dict(n=M,voz='velho',cor=AM,x=-200,y=8),r=dict(n=R,voz='esposa',cor=RS,x=30,y=12,esp=True),a=dict(n=A_,voz='comico',cor=AZ,x=240,y=0,esp=True,k=dict(sorriso=.6)))
ep('40','40-sarca',('tenda','deserto'),'Moisés recebeu a maior missão da vida. E tentou escapar cinco vezes.',('MOISÉS RECEBEU UMA MISSÃO.','E TENTOU ESCAPAR 5 VEZES.',6),P,[
 ('r','Deus te chamou, e você falou que NÃO?','big sister, scandalized','gritar',None,{}),
 ('m','Eu falei que eu não sei falar.','defensive',('falar',do)),
 ('r','E você falou isso falando?','trap set','pensar',None,dict(depois=.1)),
 ('m','Falando.','realizing',('parado',dict(palp=1.1,sob_ang=.6)),None,dict(antes=.35,depois=.45,mudo=True,sons=[('@+.35',dig,.5)])),
 ('r','E falou bonito, aposto.','proud despite herself',('sim',feliz)),
 ('m','Falei.','modest, a little proud',('sim',dict(sorriso=.6)),None,dict(depois=.15)),
 ('m','Aí eu disse que ninguém ia acreditar em mim.','continuing, embarrassed','não sei'),
 ('r','E aí?','leaning in','parado'),
 ('m','Aí o meu cajado virou cobra.','as if it were a small detail',('falar',do),None,dict(depois=.35,mudo=.3)),
 ('r','E você acreditou?','hopeful','acolher'),
 ('m','Eu corri.','honest',('parado',seco),None,dict(antes=.25,depois=.5,mudo=True,sons=[('@1+.4',grilo,.35)])),
 ('r','Moisés!','disappointed sister','raiva','R!',dict(t=.1)),
 ('m','Aí eu pedi pra mandar outra pessoa.','whispering, ashamed','sussurrar'),
 ('r','Você pediu isso pra quem?!','horrified',('cobrir o rosto',{}),None,dict(depois=.1)),
 ('m','Ele disse que vai comigo.','quiet, moved, sincere',('mão no coração',dict(sorriso=.5)),None,dict(antes=.4,depois=.45,mudo=True,frente=[feixe(.6)],sons=[(0,brilho,.6)])),
 ('r','Então pronto. Vai dar certo.','tender',('acolher',dict(sorriso=1.)),None,dict(mudo=.4)),
 ('m','Vai. E quem vai falar é o Arão.','suddenly cheerful',('apontar',dict(sorriso=1.)),'M',dict(depois=.15)),
 ('a','Oi? Eu vou aonde?','happy, arriving with no idea',('acenar',dict(sorriso=1.)),'D',dict(depois=.2)),
 ('m','Eu ia te contar no jantar.','guilty, looking away',('parado',dict(sob_ang=.7,palp=.8,olhar=(-.8,.2))),None,dict(antes=.6,depois=1.,mudo=True,sons=[('@5+.45',dig,.9)]))],
 abre=dict(fundo='deserto',cam=((40,1.15,1370),(30,1.32,1410)),mv=dict(m='susto',r=None,a=None),tras=[mundo(sarca,170,-10,k=1.15)],sons=[(0,brilho,.7)]),meio=(10,1.5,1420),estilo='deserto',bpm=102)
