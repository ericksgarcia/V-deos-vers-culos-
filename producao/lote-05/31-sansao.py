"""Sansao e Dalila (Juizes 16:4-20)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
S_,L='Sansão','Dalila';R=S_+' raspado'
fi={R:{**ELENCO[S_],'cabelo':'curto','estilo':'liso','chapeu':None}}
P=dict(s=dict(n=S_,voz='nobre',cor=LJ,x=-130,y=4,k=dict(sorriso=.5)),l=dict(n=L,voz='esposa',cor=RS,x=150,y=10,esp=True,k=dict(sorriso=.7)))
P['r']=dict(n=R,voz='nobre',cor=LJ,x=-130,y=5)
co=dict(na=[mundo(cordas(),-130,-150)]);nc=[mundo(corda_no_chao,-130,30)]
ts=dict(mt=tesoura_(.8),**segura(mao_t=(100,20),ang_t=-60))
ep('31','31-sansao','tenda','Dalila perguntou o segredo de Sansão. Quatro vezes. Ele não desconfiou.',('DALILA QUERIA O SEGREDO.','SANSÃO NÃO DESCONFIOU.',6),P,[
 ('l','Amor... como faz pra te prender?','sweet, seductive, fake casual',('falar',feliz)),
 ('s','Com corda nova.','happy, helpful strongman','sim',None,dict(depois=.3)),
 ('l','Sansão, os inimigos!','fake alarm, theatrical','gritar','D',dict(antes=.4,mv=dict(s='susto'),frente=co['na'],sons=[(.1,susto,.6)])),
 ('s','Ué. Quem me amarrou?','sincerely puzzled','olhar em volta','S',dict(tras=nc,sons=[(0,som.estalo,.8)])),
 ('l','Não sei. E se fosse corda usada?','innocent voice, taking notes',('pensar',feliz),None,dict(antes=.15,depois=.2)),
 ('s','Usada, não. Tem que trançar o cabelo.','explaining kindly','ensinar',None,dict(depois=.3)),
 ('l','Sansão, os inimigos!','same fake alarm','gritar','D',dict(mv=dict(s='susto'),sons=[(.1,susto,.6)])),
 ('s','De novo? Que azar o seu, amor.','sympathetic, clueless',('acolher',do),None,dict(antes=.3,depois=.55,mudo=True,sons=[('@5+.45',grilo,.4)])),
 ('l','Você mentiu pra mim!','offended, crocodile tears','raiva'),
 ('s','Você me AMARROU!','incredulous','não sei','S!',dict(t=.4)),
 ('l','Quem ama, conta.','pouting, manipulative',('virar para olhar',{}),None,dict(mudo=.4)),
 ('s','É o cabelo.','giving in, sigh',('suspirar',do),None,dict(antes=.45,depois=.35,mudo=True)),
 ('l','Deita aqui no meu colo.','too sweet',('chamar: venha',dict(sorriso=1.4,palp=.6))),
 ('s','Que tesoura é essa?','relaxed, curious',('olhar ao longe',{}),'D',dict(mv=dict(l=('parado',dict(ts,sorriso=1.3))))),
 ('l','Só as pontinhas.','smiling, chilling',('parado',dict(ts,sorriso=1.3,palp=.6)),None,dict(antes=.3,depois=.7,mudo=True,sons=[('@3+.35',som.tesoura,.9)])),
 ('r','Amor... tá batendo um ventinho.','trusting, slowly touching his head',('parado',dict(palp=1.1,sob_ang=.7,mao_t=(40,300),ang_t=150)),((-130,2.2,1760),(-130,2.4,1820)),dict(com='r',antes=.5,depois=1.,mudo=True,sons=[(0,vento,.5),('@4+.45',dig,.9)]))],
 abre=dict(mv=dict(l='acolher',s='parado')),fichas=fi,estilo='malandra',bpm=100)
