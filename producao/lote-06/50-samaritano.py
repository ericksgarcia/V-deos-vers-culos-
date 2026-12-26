"""O bom samaritano (Lucas 10:25-37)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
L,B,M='Fariseu','Bom samaritano','Mateus'
H_='Filho pródigo';hom=lambda x=50:A(H_,'cair',x,34,desde=3.,sob_ang=.8)
P=dict(l=dict(n=L,voz='nobre',cor=LJ,x=-225,y=4,k=dict(palp=.7)),b=dict(n=B,voz='esperto',cor=AM,x=215,y=6,esp=True),e=dict(n=M,voz='comico',cor=AZ,x=190,y=0,esp=True,na_frente=[mundo(balcao(280,150,'HOTEL'),190,46)]))
P['c']=dict(n=B,voz='esperto',cor=AM,x=-150,y=12)
ep('50','50-samaritano',('deserto','casa'),'Um homem caído na estrada. E o primeiro que passou tava atrasado pro culto.',('UM HOMEM CAÍDO NA ESTRADA.','E O RELIGIOSO, ATRASADO.',6),P,[
 ('l','Moço, você tá bem?','distant, not stopping','falar'),
 ('b','Ele tá desmaiado!','urgent','apontar','D',dict(com='lb',frente=[hom()])),
 ('l','Ai, é que eu tenho uma reunião.','apologetic, looking at the sky',('olhar ao longe',dict(sob_ang=.5))),
 ('b','De quê?','incredulous',('não sei',bravo)),
 ('l','Sobre ajudar o próximo.','proud, no irony',('ensinar',dict(sorriso=.6)),None,dict(depois=.55,mudo=.4,sons=[('@3+.4',grilo,.4)])),
 ('b','O próximo tá AQUI!','pointing down','apontar','B!',dict(t=.5)),
 ('l','Hoje é só o planejamento.','explaining patiently',('não',seco),None,dict(antes=.2,depois=.4,mudo=True,sons=[('@3+.4',dig,.6)])),
 ('b','Me ajuda aqui. Segura o pé dele.','practical','chamar: venha','D',dict(com='lb',frente=[hom()])),
 ('l','Eu vou mandar energia boa.','stepping back',('abençoar',feliz)),
 ('b','Manda ÁGUA!','fed up','gritar','B!',dict(t=.4)),
 ('l','Vou colocar na pauta!','already far away, waving',('acenar',dict(sorriso=1.)),((-60,1.35,1420),(-100,1.45,1440)),dict(com='lb',x_l=anda(-225,-420,1.8),frente=[hom()],depois=.3,mv=dict(b=('suspirar',seco)))),
 ('c','Cuida dele, por favor. Eu pago.','tired, kind',('falar',{}),((10,1.6,1460),(10,1.7,1490)),dict(com='ce',fundo='casa',antes=.4,sons=[(0,vento,.6)])),
 ('e','É seu parente?','curious innkeeper',('pensar',{}),None,dict(fundo='casa')),
 ('c','Não.','simple','não',None,dict(fundo='casa')),
 ('e','Seu amigo?','more curious','não sei',None,dict(fundo='casa')),
 ('c','Eu nunca vi ele na vida.','simple, honest',('não',{}),None,dict(fundo='casa')),
 ('e','Então por que é que o senhor tá pagando?','baffled',('não sei',{}),None,dict(fundo='casa',depois=.2)),
 ('c','Porque ele tava no meu caminho.','quiet, sincere, warm',('mão no coração',dict(sorriso=.6)),None,dict(fundo='casa',antes=.4,depois=.6,mudo=True,frente=[feixe(.5)],sons=[(0,brilho,.5)])),
 ('e','O senhor é pastor?','impressed',('falar',feliz),None,dict(fundo='casa',antes=.2)),
 ('c','Não. O pastor tá em reunião.','deadpan',('parado',seco),None,dict(fundo='casa',antes=.4,depois=1.,mudo=True,sons=[('@5+.45',dig,.9)]))],
 abre=dict(sem='ebc',mv=dict(l='andar'),x_l=anda(-560,-225,3.),frente=[hom()]),meio=(0,1.42,1410),estilo='deserto',bpm=104)
