"""Dormindo na tempestade (Marcos 4:35-41). Jesus fica fora da tela, na outra ponta do barco."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
G,T,N='Pedro','Tomé','André';su=dict(sombra=False)
P=dict(t=dict(n=T,voz='comico',cor=AM,x=-230,y=0,k=su,sempre=True),g=dict(n=G,voz='nobre',cor=LJ,x=0,y=0,k=su,sempre=True),n=dict(n=N,voz='esperto',cor=AZ,x=220,y=0,k=su,sempre=True))
bal=mundo(barco(1.),0,lambda a:36+16*S(a*2.4));on=mundo(ondas_(56,(40,84,116),46,1.5),0,0)
ru=dict(tela=chuva(lambda a:1.,150));cal=mundo(barco(1.),0,36);om=mundo(ondas_(66,(120,130,170),6,.6),0,0)
bom=dict(fundo='calmaria',sem='uv');P['u']=dict(d=bal,y=1,fixo=True);P['v']=dict(d=on,y=2,fixo=True);C2=dict(fundo='calmaria',sem='uv',frente=[cal,om])
cl=lambda **k:{**C2,**k}
ep('48','48-tempestade',('temporal','calmaria'),'O barco tava afundando. E Jesus tava dormindo.',('O BARCO TAVA AFUNDANDO.','E JESUS, DORMINDO.',4),P,[
 ('t','Alguém acorda Ele!','panicking in a storm','gritar',None,ru),
 ('g','Acorda você.','nervous, passing the job','apontar',None,ru),
 ('t','Você é o mais velho!','arguing in panic',('apontar',{}),None,ru),
 ('n','Ele trouxe até travesseiro.','impressed',('olhar ao longe',{}),None,dict(depois=.3,**ru)),
 ('t','E quem traz travesseiro pra BARCO?','outraged','não sei','T!',dict(t=.9,**ru)),
 ('g','Quem sabe que vai dormir.','thoughtful, calm for a second',('pensar',dict(palp=.7)),None,dict(antes=.25,depois=.5,mudo=.4,**ru)),
 ('n','Gente, eu engoli um peixe!','gargling, wave hits','susto','N!',dict(t=.5,sons=[(0,som.agua,1.)],treme=[(0,24)],frente=[mundo(goteira,220,0)],**ru)),
 ('t','A gente vai MORRER!','hysterical','cobrir o rosto','D',dict(treme=[('@3',18)],mv=dict(g='medo',n='medo'),**ru)),
 ('g','Mestre? Com licença. A gente tá morrendo.','very polite, embarrassed, terrified',('reverência',do),((40,1.9,1520),(50,2.,1550)),dict(com='g',antes=.2,depois=.4,**ru)),
 ('-','',None,None,((0,1.3,1400),(0,1.36,1420)),dict(com='tgn',dur=2.2,mudo=True,mv=dict(t=('susto',{}),g=('susto',{}),n=('susto',{})),sons=[(.1,brilho,.8)],**cl())),
 ('n','Ele falou com o vento.','whispering in awe',('sussurrar',dict(palp=1.2)),None,cl(mudo=True)),
 ('g','E o vento obedeceu.','whispering, trembling, sincere',('mão no coração',{}),None,cl(mudo=True,depois=.5,frente=[cal,om,feixe(.5)])),
 ('t','Agora eu tô com mais medo ainda.','tiny voice',('medo',{}),None,cl(antes=.3,depois=.4,mudo=True)),
 ('g','Ele perguntou cadê a nossa fé.','ashamed, sincere',('suspirar',do),None,cl(mudo=.5)),
 ('t','Tava no fundo do barco. Com a água.','honest',('falar',do),None,cl(antes=.25,depois=.4,mudo=True,sons=[('@7+.4',dig,.6)])),
 ('n','E agora, a gente faz o quê?','whispering',('sussurrar',{}),None,cl()),
 ('g','Ele voltou a dormir.','peeking',('olhar ao longe',dict(sorriso=.6)),None,cl(antes=.2,depois=.4)),
 ('t','Será que sobrou um travesseiro?','finally at peace, yawning',('bocejar',dict(sorriso=.6)),((-230,2.2,1760),(-230,2.4,1820)),cl(com='t',antes=.5,depois=1.,mudo=True,sons=[('@4+.45',dig,.9)]))],
 abre=dict(cam=((0,1.05,1360),(0,1.2,1400)),mv=dict(t='susto',g='medo',n='olhar em volta'),treme=[(1.,16),(2.2,16)],sons=[(0,plim,.6),(1.,tamb,.8),(2.1,som.agua,.8)],**ru),meio=(0,1.45,1420),estilo='marcha',bpm=126)
