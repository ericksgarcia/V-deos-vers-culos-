"""Jose, a tunica e os sonhos (Genesis 37:3-24)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
J,U,R='José do Egito','Judas','Tiago'
P=dict(j=dict(n=J,voz='comico',cor=AM,x=20,y=14,k=dict(sorriso=1.)),u=dict(n=U,voz='esperto',cor=LJ,x=-225,y=0,k=dict(seco)),r=dict(n=R,voz='velho',cor=AZ,x=230,y=0,esp=True,k=dict(seco)))
def poco(c,p):ce.tubo(p,[(-90,-150),(-90,-280)],14,MAD);ce.tubo(p,[(90,-150),(90,-280)],14,MAD);p.forma([(-130,-270),(0,-340),(130,-270)],(176,96,70),4.4,suave=False);p.forma([(-110,-150),(110,-150),(104,0),(-104,0)],(170,156,156),4.6,suave=False,sombra=((112,100,120),(90,0),(-100,0)));p.forma(C_(0,-150,112,16,.24),(40,34,52),4);[p.risco([(-104+i*52,-120+(i%2)*50),(-70+i*52,-122+(i%2)*50)],3,(112,100,120)) for i in range(5)]
ep('25','25-jose-tunica','deserto','José ganhou uma roupa nova. Os irmãos ganharam um motivo.',('JOSÉ GANHOU ROUPA NOVA.','OS IRMÃOS, UM MOTIVO.',5),P,[
 ('j','Gente, tô normal?','happy, naive show-off','acolher'),
 ('u','Tem umas sete cores aí.','irritated, sarcastic brother',('falar',seco)),
 ('j','O pai que deu!','proud, sweet',('apontar para si',feliz)),
 ('r','Pra mim ele deu uma pá.','bitter, flat',('parado',seco),None,dict(antes=.3,depois=.55,mudo=True,sons=[('@5+.4',grilo,.35)])),
 ('j','Ah, e eu tive um sonho!','cheerful','pular'),
 ('u','Não conta.','quick, tired',('não',bravo)),
 ('j','Vocês eram feixes de trigo.','dreamy storyteller','ensinar'),
 ('u','Não conta.','through his teeth',('não',bravo),None,dict(depois=.1)),
 ('j','E se curvavam pra mim!','delighted, no malice',('reverência',feliz),'D',dict(depois=.35)),
 ('r','Ele contou.','defeated','cobrir o rosto'),
 ('j','Aí eu tive outro!','even happier',('falar',feliz),'J!',dict(t=.2)),
 ('u','Melhor que esse?','dangerously calm',('parado',dict(palp=.5,sorriso=.5))),
 ('j','Muito! Tinha até o sol e a lua!','thrilled','apontar para o céu'),
 ('r','Fazendo o quê?','already knows the answer',('suspirar',seco)),
 ('j','Adivinha.','playful, giggling',('sussurrar',feliz),'J',dict(antes=.25,depois=.7,mudo=True)),
 ('u','José, vem ver uma coisa aqui no poço.','fake sweet, sinister friendly',('chamar: venha',dict(sorriso=1.3,palp=.7)),'D',dict(antes=.2,mv=dict(r=('sim',dict(sorriso=1.2,palp=.6))))),
 ('j','Opa! É surpresa?','innocent, excited',('pular',feliz),((60,2.,1580),(90,2.1,1610)),dict(com='j',tras=[mundo(poco,250,-30)])),
 ('r','É.','dry, looking at camera',('falar de frente',dict(seco,sorriso=.4)),'R',dict(antes=.6,depois=1.,mudo=True,sons=[('@+.45',dig,.9)]))],
 abre=dict(mv=dict(j=('dançar',feliz))),meio=(0,1.52,1430),estilo='malandra',bpm=104)
