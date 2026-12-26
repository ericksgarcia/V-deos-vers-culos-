"""Tome faltou a reuniao (Joao 20:24-29). Jesus nao aparece: so a luz."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
T,G,N='Tomé','Pedro','André'
pa=dict(mt=paes,**segura(mao_t=(92,14),ang_t=-20))
P=dict(t=dict(n=T,voz='comico',cor=AM,x=-225,y=10),g=dict(n=G,voz='nobre',cor=LJ,x=0,y=0,esp=True,k=dict(sorriso=.8)),n=dict(n=N,voz='esperto',cor=AZ,x=225,y=8,esp=True,k=dict(sorriso=.8)))
ep('38','38-tome','casa','Tomé faltou a uma reunião. Uma só.',('TOMÉ FALTOU A UMA REUNIÃO.','UMA SÓ.',5),P,[
 ('g','Tomé! Você não sabe o que perdeu!','bursting with news','gritar'),
 ('t','Eu fui comprar pão.','casual, holding bread',('falar',pa),None,dict(depois=.1)),
 ('n','ELE TÁ VIVO!','shaking with joy','louvar','N!',dict(t=.4)),
 ('t','Quem?','clueless',('parado',pa),None,dict(antes=.1)),
 ('g','O Senhor! Ele veio aqui!','crying with joy',('mão no coração',dict(lagrima=.5)),None,dict(mudo=.3,sons=[(0,brilho,.4)])),
 ('t','Aqui? Quando?','starting to worry',('olhar em volta',{})),
 ('n','Você saiu, ele chegou.','wincing',('não sei',do),None,dict(depois=.15)),
 ('t','Eu demorei vinte minutos.','stunned',('parado',dict(pa,palp=1.2)),None,dict(antes=.2,depois=.25,mudo=True)),
 ('g','Foi nesses vinte.','very gentle, painful',('suspirar',do),None,dict(antes=.2,depois=.6,mudo=True,sons=[('@2+.4',triste,.4)])),
 ('t','Eu só acredito vendo.','hurt, arms down',('não',bravo),None,dict(depois=.35)),
 ('n','Tomé, acabou o pão.','a week later, hungry',('falar',{}),'D',dict(antes=.3,sons=[(0,som.galo,.5)],tela=None)),
 ('t','Ninguém sai. Tem oito dias que eu não pisco.','sleepless, paranoid',('olhar em volta',dict(palp=1.35)),None),
 ('g','Tomé, vira pra trás.','whispering, awed',('apontar',dict(palp=1.2)),'G',dict(antes=.4,depois=.35,mudo=True,frente=[feixe(.8)],sons=[(0,brilho,.7)])),
 ('t','Meu Senhor e meu Deus!','broken with awe, crying, sincere',('ajoelhar e orar',dict(lagrima=.8)),((-225,1.9,1560),(-225,2.1,1600)),dict(com='t',mudo=True,depois=.6,frente=[feixe(1.)])),
 ('g','E agora? Acredita?','warm, teasing',('falar',feliz),None,dict(antes=.4)),
 ('t','Acredito. Mas o pão, agora, é você que busca.','happy, wiping tears, firm',('apontar',dict(sorriso=1.,lagrima=.4)),None,dict(antes=.2,depois=1.,mudo=.3,sons=[('@8+.45',dig,.9)]))],
 abre=dict(mv=dict(t=('andar',pa),g='olhar ao longe',n='parado'),x_t=anda(-560,-225,2.)),meio=(0,1.5,1420),estilo='alegre',bpm=100)
