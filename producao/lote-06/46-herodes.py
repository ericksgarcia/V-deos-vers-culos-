"""Os magos perguntam ao rei errado (Mateus 2:1-12). O menino so e citado: a cena final e na casa."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/..")
from roteiro import *
H_,M,B='Rei Herodes','Mago Melquior','Mago Baltazar'
P=dict(h=dict(n=H_,voz='nobre',cor=LJ,x=215,y=4,esp=True,k=dict(palp=.8)),m=dict(n=M,voz='comico',cor=AM,x=-235,y=12,k=dict(sorriso=1.)),b=dict(n=B,voz='velho',cor=AZ,x=-20,y=6,k=dict(sob_ang=.5)))
ca=dict(fundo='casa',com='mb',x_m=-130,x_b=120);CA=((0,1.65,1480),(0,1.75,1510))
red=lambda k:[lambda c,cam,a,u:(cam.poe(c),halo(c,205,-330,200,(255,60,40),k*min(1,a/.5)))]
ep('46','46-herodes',('trono','casa'),'Os magos procuravam o novo rei. E foram perguntar logo pro rei velho.',('PROCURAVAM O NOVO REI.','PERGUNTARAM PRO VELHO.',7),P,[
 ('m','Boa noite! O rei tá?','cheerful, naive old man','acenar'),
 ('h','Eu sou o rei.','cold, seated power',('apontar para si',seco)),
 ('m','Não, o novo.','friendly correction',('não',feliz),None,dict(antes=.15,depois=.5,mudo=True,sons=[('@2+.35',tamb,.7)])),
 ('h','Que NOVO?','dangerous, low','parado','H!',dict(t=.4)),
 ('b','Melquior.','whispering warning','sussurrar'),
 ('m','O que nasceu! A gente trouxe até presente!','thrilled','bater palmas'),
 ('h','Pra mim?','softening, hopeful',('apontar para si',dict(sorriso=.6,sob_alt=.5)),None,dict(antes=.2)),
 ('m','Não.','cheerful, no filter',('não',feliz),None,dict(antes=.25,depois=.5,mudo=True,sons=[('@+.4',dig,.6)])),
 ('b','Ele tá ficando vermelho.','whispering, nervous',('sussurrar',dict(palp=1.2)),'D',dict(frente=red(110),mv=dict(h=('raiva',{})))),
 ('h','Achem o menino e me avisem. Eu também quero adorar.','fake sweetness, sinister',('acolher',dict(sorriso=1.4,palp=.55,sob_ang=-.7)),None,dict(depois=.35,mudo=.3)),
 ('m','Que simpático!','touched','mão no coração'),
 ('b','MELQUIOR!','whisper-scream','gritar','B!',dict(t=.05)),
 ('m','Que menino lindo.','moved to tears, sincere, soft',('mão no coração',dict(lagrima=.5,sorriso=1.)),CA,{**ca,'antes':.5,'depois':.35,'mudo':True,'frente':[feixe(.7)],'sons':[(0,brilho,.7)],'mv':dict(b=('ajoelhar e orar',{}))}),
 ('m','Agora vamos lá avisar o Herodes?','bright idea',('apontar',feliz),CA,ca),
 ('b','Deus avisou em sonho pra não voltar lá.','serious',('não',{}),None,{**{k:v for k,v in ca.items() if k!='com'},'com':'b','x_b':-20}),
 ('m','Mas ele foi tão gentil!','disappointed',('não sei',do),None,dict(fundo='casa',depois=.2)),
 ('b','Melquior.','tired, loving',('suspirar',seco),None,dict(fundo='casa',antes=.4,depois=.4,mudo=True)),
 ('m','Já sei. Você guia.','sulking',('virar para olhar',do),None,dict(fundo='casa',antes=.3,depois=1.,mudo=True,sons=[('@3+.45',dig,.9)]))],
 abre=dict(mv=dict(h=('parado',seco),m='andar',b='andar'),x_m=anda(-600,-235,2.6),x_b=anda(-420,-20,2.6)),meio=(0,1.5,1420),estilo='marcha',bpm=104)
