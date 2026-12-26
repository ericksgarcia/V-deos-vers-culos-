import sys,os;P_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P_+"/../../personagens2d")
from objetos import *;from filme import *
from cenarios import CEN,pote
import cenarios as ce
BR,AM,AZ,RS,VD,LJ=(255,255,255),(255,224,92),(150,220,255),(255,176,206),(180,240,150),(255,190,120)
Z=dict(ator=None,cor=BR,vel=1.13)
grilo,dig,susto,tamb,plim,triste,brilho,vento,baque=som.grilo,som.dig,som.susto_,som.tambor,som.plim,som.triste,som.brilho,som.vento,som.baque
seco=dict(palp=.62,sob_ang=0.,sorriso=-.3)
def roda(ep,arq,papeis,cenas,fundo,fichas={},**mus):
    F={f:CEN[f] for f in ([fundo] if isinstance(fundo,str) else fundo)}
    Filme(ep,arq,dict(z=Z,**papeis),cenas,F,fichas,mus,pasta=P_,aos_poucos='fixo').comando()
def p_(n,cor,vel=1.12,**k):return dict(ator=n,cor=cor,vel=vel,pausa=.22,**k)
