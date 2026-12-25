"""Biblioteca de movimentos do rig. Cada movimento e uma funcao(t segundos)->pose, serve para qualquer personagem da base."""
import math,numpy as np
from rig import *
S=math.sin;C=math.cos;PI=math.pi
def e(t,a,b):# suave de a ate b
    u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
def chaves(t,K):
    if t<=K[0][0]:return dict(K[0][1])
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:return mistura(p,q,e(t,a,b))
    return dict(K[-1][1])
def mais(q,**k):q=dict(q);q.update(k);return q
def soma(q,**k):
    q=dict(q)
    for a,v in k.items():q[a]=tuple(np.array(q[a],float)+v) if isinstance(q[a],(tuple,list)) else q[a]+v
    return q
def respira(q,t,f=1.):return soma(q,quadril=(0,S(t*1.9)*1.0*f),ombros=S(t*1.9+.4)*.22*f,cab_y=S(t*1.9-.5)*1.2*f,cab=S(t*.9)*.9*f)
def parado(t):return respira(pose(),t)
def passo(f,o,L=42,H=20):
    q=(f+o)%1
    if q<.6:u=q/.6;return(L-u*2*L,0.,-14*max(0,1-u*7)+(26*max(0,(u-.72)/.28)**1.5))
    r=(q-.6)/.4;return(-L+2*L*(r*r*(3-2*r)),-H*S(PI*r),26*(1-r)*(1-r)+34*S(PI*r)*(1-r)-14*r)
def andar(t,f=1.1,L=42):
    a=t*f;w=a*2*PI;q=pose(quadril=(0,-153-4*C(w*2)*-1),tronco=2+S(w*2)*.8,cab=-1+S(w*2+.7)*1.2,cab_y=S(w*2+.9)*1.6,pe_f=passo(a,0,L),pe_t=passo(a,.5,L),mao_f=(-56-C(w)*34,122-abs(C(w))*8),mao_t=(58+C(w)*32,118-abs(C(w))*8),ang_f=88-C(w)*-22,ang_t=78-C(w)*24);q['vel']=2*L/.6*f;return q
def lamparina(t):
    q=andar(t);w=t*1.1*2*PI;return mais(q,mao_t=(106+S(w*2)*2,46+C(w*2)*3),ang_t=4.,dedos_t=MAOS['segurar'],obj_t=1,fl=1+.12*S(t*13)+.08*S(t*21))
from scipy.interpolate import CubicSpline
_CORRE=CubicSpline([0,.17,.33,.46,.62,.8,.92,1],[(56,0,-10),(-2,0,0),(-62,-1,32),(-88,-34,76),(-48,-70,84),(38,-48,22),(68,-15,-12),(56,0,-10)],bc_type='periodic')
def correr(t):
    f=1.75;a=t*f;w=a*2*PI
    pe_=lambda o:tuple(float(v) for v in _CORRE((a+o)%1))
    q=pose(quadril=(0,-147-9*abs(S(w+.5))),tronco=13,curva=5,cab=-9+S(w*2)*1.8,cab_y=S(w*2+.6)*2.5,pe_f=pe_(0),pe_t=pe_(.5),mao_f=(-34-C(w)*56,84-C(w)*-14),mao_t=(74+C(w)*44,82-C(w)*20),ang_f=20-C(w)*-50,ang_t=0-C(w)*50,dedos_f=MAOS['pegar'],dedos_t=MAOS['pegar'],sob_ang=-.35,boca=.22+.1*S(w),sorriso=-.1);q['vel']=430;return q
def pular(t):
    b=pose();ag=pose(quadril=(-6,-112),tronco=20,curva=8,mao_f=(-84,96),mao_t=(20,110),cab=-10);ar=pose(quadril=(0,-160),pe_f=(-30,-22,40),pe_t=(22,-32,30),mao_f=(-122,-16),mao_t=(130,-20),ang_f=-140,ang_t=-40,dedos_f=MAOS['aberta'],dedos_t=MAOS['aberta'],cot_f=-1,boca=.75,sorriso=1.2,sob_alt=.7)
    q=chaves(t%1.5,[(0,b),(.34,ag),(.6,ar),(.86,ar),(1.02,mais(ag,sorriso=1.)),(1.4,mais(b,sorriso=1.))]);u=((t%1.5)-.44)/.52
    if 0<u<1:q['y']=-150*4*u*(1-u)
    return q
SENTADO=pose(quadril=(-30,-36),tronco=-4,curva=12,pe_f=(58,0,0),pe_t=(80,0,0),mao_f=(46,92),mao_t=(80,88),ang_f=40,ang_t=40)
def sentar(t):
    m=pose(quadril=(-22,-96),tronco=26,curva=6,pe_f=(20,0,0),pe_t=(44,0,0),mao_f=(-40,110),mao_t=(92,80),cab=-10);q=chaves(t,[(0,pose()),(.5,m),(1.05,SENTADO),(1.2,soma(SENTADO,quadril=(0,4))),(1.45,SENTADO)]);return respira(q,t) if t>1.2 else q
AJO=pose(quadril=(-8,-93),pe_f=(-86,-2,58),pe_t=(48,0,0),mao_f=(38,92),mao_t=(43,92),cam_t=1,ang_f=-62,ang_t=-64,dedos_f=MAOS['plana'],dedos_t=MAOS['plana'],piscar=1,cab=9,inclina=.45,curva=8,sorriso=.1,sob_ang=.3)
def orar(t):
    m=pose(quadril=(0,-128),tronco=14,pe_f=(-70,0,40),pe_t=(46,0,0),mao_f=(-20,96),mao_t=(80,70));q=chaves(t,[(0,pose()),(.45,m),(1.,AJO)]);return soma(respira(q,t),boca=max(0,S(t*7))*.1) if t>1.2 else q
def louvar(t):
    b=pose(mao_f=(-126,-30),mao_t=(132,-34),ang_f=-116,ang_t=-64,dedos_f=MAOS['aberta'],dedos_t=MAOS['aberta'],cot_f=-1,cot_t=1,inclina=-.8,cab=-7,curva=-5,sorriso=1.,sob_alt=.6,sob_ang=.4,olhar=(.2,-.9));q=chaves(t,[(0,pose()),(.35,pose(quadril=(0,-148),mao_f=(-30,110),mao_t=(50,108),cab=5)),(.95,b)]);w=S(t*2.6)
    if t>.95:q=soma(q,mao_f=(w*7,-abs(w)*5),mao_t=(w*7,abs(w)*5),cab=w*2,tronco=w*2);q['boca']=.25+.2*S(t*5)
    return q
def abencoar(t):
    b=pose(giro=-.2,mao_t=(98,12),ang_t=-78,dedos_t=MAOS['bencao'],cot_t=1,cam_t=1,sorriso=.6,mao_f=(18,96),ang_f=-20,dedos_f=MAOS['plana']);q=chaves(t,[(0,pose()),(.7,b)]);return soma(respira(q,t),mao_t=(0,S(t*3)*4))
def apontar(t):
    b=pose(tronco=5,mao_t=(140,24),ang_t=-6,dedos_t=MAOS['apontar'],giro=.16,sob_ang=-.45,boca=.45,sorriso=0,olhar=(.8,0),pe_t=(46,0,0),quadril=(8,-152));return respira(chaves(t,[(0,pose()),(.25,pose(tronco=-5,mao_t=(40,70),cab=-3)),(.48,soma(b,tronco=3)),(.62,b)]),t)
def acenar(t):
    b=pose(mao_t=(122,-24),ang_t=-84,dedos_t=MAOS['aberta'],cot_t=1,sorriso=1.,giro=-.1,sob_alt=.4,cab=3);q=chaves(t,[(0,pose()),(.45,b)])
    if t>.35:q=soma(q,ang_t=S(t*11)*24,mao_t=(S(t*11)*9,0))
    return respira(q,t)
VISEMA=dict(X=(0,1.),A=(.85,1.),E=(.5,1.15),I=(.28,1.2),O=(.62,.62),U=(.3,.5),M=(0,.92),F=(.12,1.))
def falar(t):
    s='XEAUMOXFAEIOXMAXEUOAIXX';i=t*9;k=int(i)%len(s);n=(k+1)%len(s);u=e(i%1,0,.7);a,b=np.array(VISEMA[s[k]]),np.array(VISEMA[s[n]]);o,l=a*(1-u)+b*u
    q=pose(mao_t=(92,64),ang_t=-34,dedos_t=MAOS['aberta'],cam_t=1,mao_f=(-20,100),ang_f=10,dedos_f=MAOS['pegar']);r=S(t*3.1);q=chaves(t,[(0,pose()),(.5,q)]);q=soma(q,mao_t=(r*14,S(t*4.3)*12),ang_t=r*14,cab=S(t*2.7)*3,giro=S(t*1.6)*.12,sob_alt=max(0,S(t*2.2))*.6,mao_f=(S(t*2.4)*6,S(t*3.3)*6));q.update(boca=o,larg=l);return respira(q,t)
def pegar(t):
    m=pose(quadril=(-24,-98),tronco=44,curva=22,pe_f=(-34,0,0),pe_t=(38,0,0),mao_t=(78,170),mao_f=(-20,112),ang_t=20,cab=2,inclina=.7,olhar=(.6,.8),dedos_t=MAOS['aberta'],cam_t=1);g=mais(m,dedos_t=MAOS['pegar']);f=pose(mao_t=(84,58),ang_t=-30,cam_t=1,dedos_t=MAOS['pegar'],inclina=.35,olhar=(.7,.6),sorriso=.8,cab=5);return chaves(t,[(0,pose()),(.75,m),(1.0,g),(1.65,f)])
def chorar(t):
    b=pose(tronco=5,curva=20,cab=12,inclina=.6,mao_f=(34,30),mao_t=(66,34),ang_f=-66,ang_t=-104,dedos_f=MAOS['pegar'],dedos_t=MAOS['pegar'],cot_t=1,ombros=.6,sorriso=-1.3,sob_ang=1.3,sob_alt=.4,palp=.45,olhar=(.2,.8),quadril=(0,-153));q=chaves(t,[(0,pose()),(.7,b)])
    if t>.7:q=soma(q,ombros=abs(S(t*9))*.4,cab_y=S(t*9)*2);q['lagrima']=(t*.9)%1
    return q
def virar(t):
    a=2*PI*e(t,.15,2.05);q=pose(cab=S(a)*4,giro=.2*S(a)) ;k=C(a);s=-1 if S(a)<0 and k<0 else 1
    # 1 volta: frente direita -> costas -> frente
    q['vista']=1. if k<0 else 0.;q['lado']=(max(.3,abs(k))**.8)*(1 if k>=0 else -1);q['quadril']=(0,-157+3*abs(S(a*2)));u=abs(S(a*2));q['pe_f']=(-24,-9*u,0);return q
def acolher(t):
    b=pose(mao_f=(-112,72),mao_t=(134,66),ang_f=158,ang_t=14,dedos_f=MAOS['aberta'],dedos_t=MAOS['aberta'],sorriso=1.,sob_ang=.45,palp=.82,giro=-.18,cab=5,cot_f=1,cot_t=1);return respira(chaves(t,[(0,pose()),(.3,pose(mao_f=(-20,104),mao_t=(50,100),curva=5)),(.95,b)]),t)
def cair(t):
    d=pose(rot=-86,quadril=(0,-157),x=120,y=-66,mao_f=(-88,96),mao_t=(74,100),pe_f=(-30,0,20),pe_t=(22,-12,10),piscar=1,cab=6,boca=.12,sorriso=-.6);m=pose(tronco=-14,mao_f=(-110,40),mao_t=(124,30),dedos_f=MAOS['aberta'],dedos_t=MAOS['aberta'],boca=.7,sorriso=-.5,sob_alt=1,sob_ang=.8,pe_t=(40,-24,-20),rot=-12,x=10);return chaves(t,[(0,pose()),(.3,m),(.78,d),(.88,soma(d,y=-10,rot=4)),(1.0,d)])

M=MAOS
def nova(ent=.65,mod=None,ini=None,**k):
    """movimento com antecipacao, chegada e vida propria: mod(t)->deslocamentos somados"""
    ini=ini or pose();B=mais(ini,**k)
    def f(t):
        ant=mistura(ini,B,-.10)
        for d in DISC:ant[d]=ini[d]
        for d in('dedos_f','dedos_t','piscar','boca','palp','larg'):ant[d]=ini[d]
        q=chaves(t,[(0,ini),(ent*.32,ant),(ent,B)])
        if mod:
            w=e(t,ent*.75,ent*1.25);v=mod(max(0,t-ent*.75))
            for a,x in v.items():
                if a in('boca','larg','piscar','palp','lagrima','obj_t','obj_f','vel','vento'):q[a]=q[a]*(1-w)+x*w if a not in('obj_t','obj_f') else x
                else:q=soma(q,**{a:np.array(x)*w if isinstance(x,(tuple,list)) else x*w})
        return respira(q,t,.8)
    return f
def seq(*K):
    """sequencia de poses-chave (tempo, dict) relativas a pose padrao"""
    P=[(t,pose(**k)) for t,k in K];return lambda t:respira(chaves(t,P),t,.6)
def anda(f=1.1,L=42,H=20,**k):
    def g(t):
        a=t*f;w=a*2*PI;q=andar(t,f,L);q['pe_f']=passo(a,0,L,H);q['pe_t']=passo(a,.5,L,H);b=pose(**k);z=pose()
        for x in k:
            if x in DISC or x in('dedos_f','dedos_t','palp','boca','vento','fl'):q[x]=b[x]
            elif isinstance(b[x],tuple):q[x]=tuple(np.array(b[x])+(np.array(q[x])-np.array(z[x]))*(.14 if x[:3]=='mao' else 1))
            else:q[x]=q[x]+b[x]-z[x] if x[:3]!='ang' else b[x]+(q[x]-z[x])*.12
        return q
    return g
def visema(t,v=9.,s='XEAUMOXFAEIOXMAXEUOAIXX'):
    i=t*v;k=int(i)%len(s);n=(k+1)%len(s);u=e(i%1,0,.8);a=np.array(VISEMA[s[k]])*(1-u)+np.array(VISEMA[s[n]])*u;return dict(boca=float(a[0]),larg=float(a[1]))
seg=M['segurar'];ab=M['aberta'];pl=M['plana'];pg=M['pegar'];pu=M['punho'];so=M['solta'];ap=M['apontar']
def pulso(t,f):return max(0,S(t*f))
def ampla(t):return S(t*2.1)
def ascender(t):
    q=louvar(t);u=e(t,.8,3.2);q['y']=-130*u;q['pe_f']=(-18,0,48*u);q['pe_t']=(16,-6*u,44*u);q['quadril']=(0,-157);q['vento']=u*4*S(t*1.7);return q
def rodopio(t):
    a=t/2.4*4*PI;q=virar(.15+1.9*((a/(2*PI))%1));k=C(a);q['lado']=(max(.3,abs(k))**.8)*(1 if k>=0 else -1);q['vista']=1. if k<0 else 0.;q.update(mao_f=(-118,40),mao_t=(124,36),ang_f=190,ang_t=-20,dedos_f=ab,dedos_t=ab,sorriso=1.2,boca=.5,cot_f=-1);q['quadril']=(0,-155+5*abs(S(a)));q['pe_f']=(-24,-12*pulso(a,1),10);q['pe_t']=(26,-12*max(0,-S(a)),10);q['vel']=160*S(a);return q
def dancar(t):
    w=t*2*PI*1.05;s=S(w);q=pose(quadril=(s*13,-150-7*abs(C(w))),tronco=s*7,curva=-s*9,cab=-s*8,mao_f=(-104,20-s*44),mao_t=(116,20+s*44),ang_f=200+s*30,ang_t=-30+s*30,dedos_f=ab,dedos_t=ab,cot_f=-1 if s>0 else 1,sorriso=1.2,boca=.35+.2*abs(s),sob_alt=.4,giro=s*.14,pe_f=(-30,-18*max(0,s),14*max(0,s)),pe_t=(30,-18*max(0,-s),14*max(0,-s)));q['cot_f']=1;return q
def de_costas(t):q=andar(t);q['vista']=1.;return q
def tropecar(t):
    q=chaves(t,[(0,andar(.9)),(.28,pose(tronco=26,quadril=(18,-142),pe_f=(-60,-20,50),pe_t=(30,0,10),mao_f=(-70,40),mao_t=(140,50),dedos_f=ab,dedos_t=ab,boca=.8,sob_alt=1,cab=-12,sorriso=-.3)),(.62,pose(tronco=34,quadril=(34,-128),pe_f=(70,0,0),pe_t=(-20,-6,30),mao_f=(-120,60),mao_t=(132,96),dedos_f=ab,dedos_t=ab,boca=.7,sob_alt=1,cab=-18)),(1.1,pose(x=26,tronco=-5,sob_alt=.6,boca=.2,mao_t=(56,74),mao_f=(-70,110),ang_t=-30)),(1.6,pose(x=0,sorriso=.8))]);return q
def levantar(t):
    d=cair(9.);return chaves(t,[(0,d),(.55,pose(quadril=(-34,-40),tronco=-20,curva=22,pe_f=(52,0,0),pe_t=(74,0,0),mao_f=(-96,120),mao_t=(70,96),dedos_f=ab,rot=0,cab=-6)),(1.15,pose(quadril=(-4,-96),tronco=22,pe_f=(-62,-2,48),pe_t=(44,0,0),mao_t=(82,86),mao_f=(-40,110))),(1.75,pose(sorriso=.8,sob_alt=.3)),(3,pose(sorriso=.8))])
PROS=dict(quadril=(-28,-74),tronco=62,curva=26,pe_f=(-88,-2,64),pe_t=(-70,-2,64),joe_t=-1,mao_f=(18,118),mao_t=(34,122),ang_f=-60,ang_t=-60,dedos_f=pl,dedos_t=pl,cam_t=1,piscar=1,inclina=.6,cab=6)
LISTA=[
('parado',parado,1.6),('andar',andar,2.7),('andar devagar, triste',anda(.72,30,10,tronco=7,curva=12,cab=9,inclina=.5,sorriso=-1,sob_ang=1,palp=.6,mao_f=(-50,130),mao_t=(54,126)),2.6),('andar apressado',anda(1.6,48,24,tronco=8,sob_ang=-.3,mao_f=(-40,96),mao_t=(76,92),ang_f=30,ang_t=10,dedos_f=pg,dedos_t=pg),2.),('andar com cajado',anda(1.,42,20,obj_t=2,mao_t=(108,58),ang_t=-8,dedos_t=seg),2.7),('levar a luz',lamparina,2.6),('carregar o cordeiro',anda(.95,38,18,obj_t=9,mao_t=(66,82),mao_f=(14,104),ang_t=165,ang_f=-8,cam_t=1,dedos_f=pg,dedos_t=pg,sorriso=.9,inclina=.35,cab=4),2.7),('andar para longe',de_costas,2.4),('andar contra o vento',anda(.85,36,16,tronco=19,curva=6,vento=-46,mao_t=(98,-8),ang_t=-100,dedos_t=pl,palp=.5,sob_ang=-.7,sorriso=-.6,cab=4),2.7),('subir o monte',anda(.85,40,40,tronco=17,quadril=(0,-150),obj_t=2,mao_t=(112,50),ang_t=-14,dedos_t=seg,cab=-8,boca=.18),2.6),('andar pé ante pé',anda(.8,40,34,tronco=16,curva=14,quadril=(0,-136),mao_f=(4,72),mao_t=(94,58),ang_f=-40,ang_t=-30,dedos_f=pg,dedos_t=pg,sob_alt=.7,cab=-4),2.5),('correr',correr,2.3),('pular',pular,1.5),('tropeçar',tropecar,1.8),('cair',cair,1.7),('levantar',levantar,2.2),
('falar',falar,2.8),('ensinar',nova(.6,lambda t:dict(mao_t=(S(t*3)*16,S(t*4.4)*12),ang_t=S(t*3)*16,mao_f=(S(t*2.3)*12,C(t*3)*10),giro=S(t*1.7)*.16,cab=S(t*2.4)*3.5,sob_alt=S(t*2)*.5,**visema(t)),mao_t=(110,44),ang_t=-46,dedos_t=ab,mao_f=(-98,66),ang_f=200,dedos_f=ab,cot_f=1),2.8),('sussurrar',nova(.6,lambda t:dict(cab=S(t*3)*2,boca=visema(t,10)['boca']*.4,larg=.7),tronco=9,mao_t=(96,-40),ang_t=-100,dedos_t=pl,giro=.2,palp=.7,cot_t=1),2.),('gritar',nova(.5,lambda t:dict(cab_y=S(t*30)*1.2,boca=1.15,larg=1.05),tronco=11,mao_f=(-34,-26),mao_t=(94,-34),ang_f=-50,ang_t=-104,dedos_f=pg,dedos_t=pg,cab=-7,sob_ang=-.5,palp=.7,sorriso=0),1.8),('apontar',apontar,1.5),('apontar para o céu',nova(.6,lambda t:dict(mao_t=(0,S(t*3)*4)),mao_t=(124,-48),ang_t=-86,dedos_t=ap,inclina=-.7,cab=-6,olhar=(.5,-.9),sorriso=.7,sob_alt=.6),1.7),('apontar para si',nova(.5,lambda t:dict(mao_t=(-abs(S(t*6))*5,0),**visema(t,7)),mao_t=(24,74),ang_t=196,dedos_t=ap,cam_t=1,cot_t=1,sob_alt=.5,cab=4),1.6),('acenar',acenar,2.),('chamar: venha',nova(.55,lambda t:dict(mao_t=(-abs(S(t*4.2))*30,-abs(S(t*4.2))*10),ang_t=-abs(S(t*4.2))*62,cab=S(t*4.2)*2.5),mao_t=(130,54),ang_t=-8,dedos_t=ab,sorriso=1,sob_alt=.4),2.2),('parar!',nova(.35,None,mao_t=(136,22),ang_t=-84,dedos_t=pl,tronco=6,sob_ang=-.8,sorriso=-.6,pe_t=(46,0,0),quadril=(8,-151),cam_t=1),1.5),('sim',nova(.3,lambda t:dict(inclina=S(t*8)*.6,cab=S(t*8)*5,cab_y=S(t*8)*4),sorriso=.9),1.6),('não',nova(.3,lambda t:dict(giro=S(t*8)*.26,cab=S(t*8)*2),sorriso=-.5,sob_ang=-.3),1.6),('não sei',nova(.4,lambda t:dict(cab=S(t*2)*3),ombros=1.1,mao_f=(-104,62),mao_t=(122,58),ang_f=196,ang_t=-14,dedos_f=ab,dedos_t=ab,cot_f=1,sob_alt=1,sorriso=-.6,cab=9),1.7),('pensar',nova(.6,lambda t:dict(cab=S(t*1.5)*3,ang_t=S(t*5)*6,olhar=(S(t*1.3)*.4,0)),mao_t=(60,34),ang_t=-128,dedos_t=[.1,.8,.9,1,.3,0],cam_t=1,mao_f=(28,100),ang_f=-10,dedos_f=pg,olhar=(.5,-.8),cab=7,sob_ang=-.2,sob_alt=.3,sorriso=-.2),2.2),('olhar em volta',nova(.4,lambda t:dict(giro=S(t*2.6)*.32,olhar=(S(t*2.6+.5)*.8,0),cab=S(t*2.6)*3,tronco=S(t*2.6)*3)),2.6),('olhar ao longe',nova(.55,lambda t:dict(giro=S(t*1.6)*.12),mao_t=(100,-96),ang_t=-162,dedos_t=pl,tronco=8,palp=.62,sob_ang=-.3,cot_t=1,pe_t=(44,0,0)),1.9),
('acolher',acolher,2.),('abraçar',nova(.75,lambda t:dict(tronco=S(t*2.4)*3,mao_f=(0,S(t*5)*3)),mao_f=(70,58),mao_t=(92,76),ang_f=-20,ang_t=150,dedos_f=pl,dedos_t=pl,cam_t=1,piscar=1,sorriso=1,cab=9,inclina=.3,curva=8),2.2),('mão no coração',nova(.6,None,mao_f=(16,58),ang_f=-24,dedos_f=pl,piscar=.85,cab=7,sorriso=.8,sob_ang=.5,inclina=.2),1.8),('abençoar',abencoar,2.),('impor as mãos',nova(.7,lambda t:dict(mao_t=(0,S(t*2.5)*3),mao_f=(0,S(t*2.5+.6)*3)),mao_t=(130,36),mao_f=(88,52),ang_t=12,ang_f=8,dedos_t=pl,dedos_f=pl,tronco=9,piscar=.9,inclina=.5,sorriso=.3,cab=5,pe_t=(44,0,0)),2.1),('curar o doente',nova(.8,lambda t:dict(mao_t=(S(t*2)*5,S(t*2.6)*3)),quadril=(-8,-93),pe_f=(-86,-2,58),pe_t=(48,0,0),mao_t=(128,84),ang_t=22,dedos_t=pl,mao_f=(20,104),ang_f=-10,inclina=.55,cab=8,sorriso=.6,sob_ang=.5,tronco=8),2.3),('louvar',louvar,2.5),('ajoelhar e orar',orar,2.6),('orar de pé',nova(.6,lambda t:dict(boca=visema(t,8)['boca']*.25,cab=S(t*1.6)*2),mao_f=(34,74),mao_t=(40,74),cam_t=1,ang_f=-64,ang_t=-66,dedos_f=pl,dedos_t=pl,piscar=1,cab=8,inclina=.5),2.),('prostrar-se',nova(1.1,None,**PROS),2.4),('reverência',nova(.7,None,tronco=36,curva=18,cab=6,inclina=.6,mao_f=(16,66),ang_f=-20,dedos_f=pl,mao_t=(98,96),ang_t=30,dedos_t=ab,quadril=(-14,-154),piscar=1,pe_f=(-44,0,0)),1.9),('bater palmas',nova(.45,lambda t:dict(mao_f=(-abs(S(t*10))*26,0),mao_t=(abs(S(t*10))*26,0),quadril=(0,-abs(S(t*10))*3)),mao_f=(42,56),mao_t=(56,56),cam_t=1,ang_f=-46,ang_t=-104,dedos_f=pl,dedos_t=pl,sorriso=1.3,boca=.45,sob_alt=.4),2.),('dançar',dancar,2.9),('rodopiar',rodopio,2.4),('virar de costas',virar,2.2),
('rir',nova(.4,lambda t:dict(cab_y=S(t*17)*4,ombros=S(t*17)*.4,tronco=S(t*2.6)*4,boca=.7+.25*S(t*17),larg=1.1),mao_f=(14,96),ang_f=-10,dedos_f=pl,cab=-7,inclina=-.4,sorriso=1.5,piscar=.88),2.1),('chorar',chorar,2.4),('enxugar a lágrima',nova(.6,lambda t:dict(mao_t=(S(t*5)*7,C(t*5)*4),lagrima=(t*.8)%1),mao_t=(76,-92),ang_t=-150,dedos_t=ap,cot_t=1,cab=8,sorriso=-.5,sob_ang=1,palp=.5),2.),('cobrir o rosto',nova(.6,lambda t:dict(ombros=S(t*9)*.3),mao_f=(-2,-84),mao_t=(68,-88),ang_f=-70,ang_t=-108,dedos_f=[0,0,0,0,.3,.2],dedos_t=[0,0,0,0,.3,.2],cam_t=1,cab=10,curva=14,inclina=.6,sob_ang=1),2.),('susto',nova(.22,lambda t:dict(cab_y=S(t*26)*1.5),mao_f=(-96,24),mao_t=(124,14),ang_f=-120,ang_t=-60,dedos_f=ab,dedos_t=ab,tronco=-12,boca=.85,larg=.7,sob_alt=1.3,palp=1.3,sorriso=0,cot_f=1,pe_f=(-50,0,0),quadril=(-10,-151)),1.5),('medo',nova(.45,lambda t:dict(cab_y=S(t*34)*1.6,quadril=(S(t*38)*1.5,0),mao_t=(S(t*36)*2,0),mao_f=(S(t*33)*2,0)),mao_f=(12,40),mao_t=(66,38),cam_t=1,ang_f=-60,ang_t=-110,dedos_f=pu,dedos_t=pu,quadril=(-6,-134),curva=18,sob_ang=1.3,sob_alt=.7,palp=1.25,sorriso=-1.2,boca=.15,tronco=-4),1.9),('raiva',nova(.45,lambda t:dict(cab_y=S(t*30)*1.2,mao_f=(S(t*31),0)),mao_f=(-82,106),mao_t=(94,102),ang_f=70,ang_t=70,dedos_f=pu,dedos_t=pu,ombros=.7,tronco=9,sob_ang=-1.5,palp=.75,sorriso=-1.3,cab=5),1.7),('suspirar',nova(.8,lambda t:dict(ombros=-e(t,.2,1)*1.1,cab=e(t,.2,1)*8,inclina=e(t,.2,1)*.5,boca=.25*S(min(PI,t*2.6))),ombros=.9,cab=-5,sorriso=-.5,sob_ang=.6),2.),('bocejar',nova(.6,lambda t:dict(boca=1.1*max(0,S(min(PI,t*1.9))),piscar=min(1,max(0,S(min(PI,t*1.9)))*1.5),larg=.7),mao_t=(84,-46),ang_t=-120,dedos_t=pl,cot_t=1,cab=-6,sob_alt=.6,ombros=.5),2.2),
('sentar',sentar,2.),('ler sentado',nova(.8,lambda t:dict(olhar=((t*.9%1)*.9-.3,0),cab=S(t*1.4)*2),mao_t=(78,54),mao_f=(40,64),ang_t=-10,ang_f=0,dedos_t=seg,dedos_f=seg,obj_t=3,cam_t=1,inclina=.6,olhar=(0,.8),cab=6,ini=SENTADO),2.6),('dormir sentado',nova(.8,lambda t:dict(cab=S(t*1.9)*4,cab_y=S(t*1.9)*2,boca=.12+.08*S(t*1.9)),piscar=1,cab=17,inclina=.6,curva=26,sorriso=0,ini=SENTADO),2.2),('ler o pergaminho',nova(.6,lambda t:dict(olhar=((t*.9%1)*.9-.3,0),**visema(t,8)),mao_t=(74,48),mao_f=(30,60),ang_t=-10,ang_f=0,dedos_t=seg,dedos_f=seg,obj_t=3,cam_t=1,inclina=.5,olhar=(0,.7),cab=5),2.4),('partir o pão',nova(.6,lambda t:dict(mao_f=(-abs(S(t*2.2))*18,abs(S(t*2.2))*5),mao_t=(abs(S(t*2.2))*12,0)),mao_f=(28,78),mao_t=(66,78),ang_f=-14,ang_t=-160,dedos_f=pg,dedos_t=pg,obj_t=4,cam_t=1,inclina=.5,olhar=(.1,.8),sorriso=.6,cab=5),2.2),('comer',nova(.6,lambda t:dict(mao_t=(0,(1-abs(S(t*2.4)))*66),boca=.45*abs(S(t*9.6))*(.4+.6*abs(S(t*2.4)))),mao_t=(58,-18),ang_t=-150,dedos_t=pg,obj_t=4,cam_t=1,cot_t=1),2.4),('erguer o cálice',nova(.7,lambda t:dict(mao_t=(0,S(t*2)*4)),mao_t=(112,-26),ang_t=-6,dedos_t=seg,obj_t=5,inclina=-.5,olhar=(.6,-.7),sorriso=.7,mao_f=(16,64),ang_f=-24,dedos_f=pl),1.9),('beber',nova(.6,lambda t:dict(cab=-5*e(t,.2,.9),inclina=-.5*e(t,.2,.9)),mao_t=(66,-14),ang_t=-34,dedos_t=seg,obj_t=5,cam_t=1,piscar=.8,cot_t=1),1.9),('semear',nova(.5,lambda t:dict(mao_t=(S(t*3.4)*46,C(t*3.4)*-20),ang_t=S(t*3.4)*46,tronco=S(t*3.4)*7,dedos_t=(-np.array(pu)*max(0,S(t*3.4-.3))*.95).tolist()),mao_t=(94,70),ang_t=-10,dedos_t=pu,mao_f=(-26,96),ang_f=60,dedos_f=seg,obj_f=6,sorriso=.6),2.7),('colher com a foice',nova(.6,lambda t:dict(mao_t=(S(t*3)*44,C(t*3)*14),tronco=S(t*3)*9,ang_t=S(t*3)*34),tronco=30,curva=14,quadril=(-14,-138),pe_f=(-40,0,0),pe_t=(44,0,0),mao_t=(96,128),ang_t=6,dedos_t=seg,obj_t=7,mao_f=(64,136),ang_f=30,dedos_f=pg,inclina=.6,cab=-8),2.5),('pegar do chão',pegar,2.1),('escrever no chão',nova(.8,lambda t:dict(mao_t=(S(t*4)*16,S(t*8)*4),olhar=(S(t*4)*.3,0)),quadril=(-14,-84),pe_f=(-86,-2,58),pe_t=(42,0,0),tronco=22,curva=16,mao_t=(118,124),ang_t=54,dedos_t=ap,mao_f=(28,104),inclina=.7,cab=4,olhar=(.6,.9),cam_t=1),2.5),('carregar peso',anda(.75,30,12,obj_t=8,mao_t=(70,74),mao_f=(24,92),ang_t=0,ang_f=-6,dedos_t=pg,dedos_f=pg,cam_t=1,tronco=-9,sob_ang=-.8,palp=.6,sorriso=-.6,boca=.15),2.4),('empurrar',nova(.6,lambda t:dict(quadril=(S(t*3)*7,0),cab_y=S(t*22)),tronco=30,quadril=(-6,-132),pe_f=(-86,0,34),pe_t=(18,0,0),mao_t=(116,30),mao_f=(86,44),ang_t=-70,ang_f=-70,dedos_t=pl,dedos_f=pl,sob_ang=-1,palp=.5,sorriso=-1),2.),('puxar a rede',nova(.6,lambda t:dict(mao_t=(S(t*4)*36,0),mao_f=(-S(t*4)*36,0),tronco=S(t*4)*7,quadril=(S(t*4)*6,0)),tronco=-13,quadril=(-16,-136),pe_f=(-46,0,0),pe_t=(44,0,-8),mao_t=(96,72),mao_f=(64,78),ang_t=4,ang_f=4,dedos_t=seg,dedos_f=seg,cam_t=1,sob_ang=-.7,sorriso=-.5),2.5),('remar',nova(.7,lambda t:dict(mao_t=(C(t*3)*34,S(t*3)*20),mao_f=(C(t*3)*34,S(t*3)*20),tronco=C(t*3)*15),mao_t=(86,64),mao_f=(64,72),ang_t=0,ang_f=0,dedos_t=seg,dedos_f=seg,cam_t=1,ini=SENTADO),2.6),('atirar com força',seq((0,{}),(.2,dict(tronco=-6,mao_t=(120,40),ang_t=-60,dedos_t=pu)),(.48,dict(tronco=-18,mao_t=(98,-62),ang_t=-130,dedos_t=pu,mao_f=(60,84),pe_f=(-44,0,0),quadril=(-18,-148),sob_ang=-.8)),(.68,dict(tronco=22,mao_t=(150,26),ang_t=10,dedos_t=ab,mao_f=(-110,80),pe_f=(-50,0,30),pe_t=(50,0,0),quadril=(16,-146),sob_ang=-.8,boca=.4)),(.95,dict(tronco=26,mao_t=(110,110),dedos_t=so,mao_f=(-100,90),pe_f=(-50,0,30),pe_t=(50,0,0),quadril=(18,-146))),(1.5,{})),1.8),('bater à porta',nova(.5,lambda t:dict(mao_t=(max(0,S(t*13))*18*(t%1.6<1),0)),mao_t=(104,-8),ang_t=-52,dedos_t=pu,tronco=6,pe_t=(42,0,0)),2.1),('ascender',ascender,3.6)]
def _fusao(a,b):return [k for k in a if k not in DISC and k not in('t','sim')]
def sequencia(L,fps=60,troca=.5,comeco=None):
    """encadeia movimentos por inercializacao: o novo ja comeca andando e a diferenca some suavemente (sem parar no meio)"""
    Q=[];N=[];tg=0.;of=None
    for n,f,d in L:
        q0=f(0.);q0.setdefault('vel',0.)
        if Q:u=Q[-1];of={k:np.array(u[k],float)-np.array(q0[k],float) for k in _fusao(u,0)}
        for i in range(int(round(d*fps))):
            t=i/fps;q=f(t);q.setdefault('vel',0.);q=dict(q)
            if of and t<troca:
                s=t/troca;w=1-(s*s*s*(s*(6*s-15)+10))
                for k,v in of.items():z=np.array(q[k],float)+v*w;q[k]=tuple(z) if z.ndim else float(z)
                for l in 'ft':
                    D=np.hypot(*of['pe_'+l][:2])
                    if D>9 and q['y']>-5 and abs(q['rot'])<20:p=q['pe_'+l];q['pe_'+l]=(p[0],p[1]-min(16,D*.35)*S(PI*s),p[2])
                if s<.42:
                    for k in('cam_f','cam_t'):q[k]=max(q[k],A[k]) if A[k]!=q[k] and q['mao_'+k[-1]][1]>18 else q[k]
            q['t']=tg;b=tg%3.3;q['piscar']=max(q['piscar'],1-abs(b-.085)/.085 if b<.17 else 0);q['piscar']=float(min(1,max(0,q['piscar'])));q['boca']=max(0,q['boca']);Q.append(q);N.append(n);tg+=1/fps
        A=Q[-1]
    return simula(inercia(Q,fps),fps),N
