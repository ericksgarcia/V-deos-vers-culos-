"""2.5D: cada peca do desenho tem profundidade; aqui ela gira em torno do eixo do corpo.
psi = para onde a pessoa olha: 0 frente, 35 tres-quartos (o desenho base), 90 perfil, 180 costas. O outro lado e o espelho."""
import numpy as np,math
from scipy.interpolate import PchipInterpolator as _P
from functools import lru_cache
def rampa(psi,K):x=sorted(K);return float(np.interp(psi,x,[K[k] for k in x]))
def suave(x,a,b):u=min(1,max(0,(x-a)/(b-a)));return u*u*(3-2*u)
def lados(volta):
    v=float(volta)%360;return (v,1) if v<=180 else (360-v,-1)
_M=dict(# para cada angulo, para onde vai cada coluna do desenho base
 rosto=([-70,-6,30,52,82],{0:[-74,-27,0,25,74],35:[-70,-6,30,52,82],90:[-32,46,72,78,86],125:[10,64,78,82,87]}),
 topo=([-94,-30,22,40,90],{0:[-98,-56,0,24,92],35:[-94,-30,22,40,90],90:[-104,0,58,72,88],125:[-104,30,74,80,88]}),
 veu=([-104,-56,-6,30,82,94],{0:[-104,-70,-27,0,70,100],35:[-104,-56,-6,30,82,94],90:[-110,-20,34,64,79,85],125:[-110,20,60,74,80,86]}),
 tronco=([-76,-30,10,62],{0:[-70,-34,-6,66],35:[-76,-30,10,62],90:[-56,-14,34,51],125:[-52,-14,26,46]}))
@lru_cache(4096)
def _f(nome,psi):
    X,K=_M[nome];k=sorted(K);Y=_P(k,np.array([K[a] for a in k],float),axis=0)(min(max(psi,k[0]),k[-1]));return _P(X,Y),X,Y
def mapa(nome,psi):
    if abs(psi-35)<.05:return lambda P:np.asarray(P,float)
    f,X,Y=_f(nome,round(psi,1))
    def w(P):
        P=np.asarray(P,float).copy();x=P[...,0];P[...,0]=np.where(x<X[0],Y[0]+x-X[0],np.where(x>X[-1],Y[-1]+x-X[-1],f(np.clip(x,X[0],X[-1]))));return P
    return w
def casca(P,sinal=1,RX=112.,RZ=62.):
    """profundidade de um ponto na casca da cabeca (elipsoide em cima, cilindro embaixo)"""
    P=np.asarray(P,float);v=np.clip((-140-P[...,1])/118,0,1);return sinal*(8+RZ*np.sqrt(np.clip(1-(P[...,0]/RX)**2-v*v,0,1)))
def gira3(P,z,g):
    """gira pontos (x,y) com profundidade z por g graus; devolve o ponto na tela e a nova profundidade"""
    P=np.asarray(P,float);c,s=math.cos(math.radians(g)),math.sin(math.radians(g));o=P.copy();o[...,0]=P[...,0]*c+z*s;return o,z*c-P[...,0]*s
def cabelo3(sinal,g):return lambda P:gira3(P,casca(P,sinal),g)[0]
LT={0:1.12,35:1,90:.12,125:-.5,180:-1.};FP={0:.12,35:1,90:1.08,130:.75,180:-.12};FM={0:1,35:1,90:1.05,135:.1,180:-1};FT={0:.45,35:1,90:1.06,130:.7,180:-.2}
def mao_volta(l,x,zr,psi,y=99):
    """onde a mao aparece quando o corpo gira. zr = quanto ela esta a frente do ombro na pose base"""
    if abs(psi-35)<.05:return x,zr
    s=-1 if l=='f' else 1;k=min(1,max(0,(zr-6)/40));z=-25*s*(1-k)+42*k;a,b=math.radians(35),math.radians(psi);f=x*math.sin(a)+z*math.cos(a);t=x*math.cos(a)-z*math.sin(a)
    x3=f*math.sin(b)+t*math.cos(b);z3=f*math.cos(b)-t*math.sin(b);xs=46*s*rampa(psi,LT)+(x-46*s)*rampa(psi,FM);zo=-53*s*math.sin(b);m=suave(abs(psi-35),0,20);fm=rampa(psi,FM);prof=-s*max(0,(x-46*s)*s)*math.sqrt(max(0,1-fm*fm))# braco aberto vira profundidade
    xf=float(mapa('rosto',min(psi,125))(np.array([[x,0.]]))[0,0]) if psi<=125 else x3;kf=suave(-y,-14,24);x3=x3*(1-kf)+xf*kf# mao no rosto acompanha o rosto
    return xs*(1-k)+x3*k,zr*(1-m)+m*((6+prof)*(1-k)+(z3-zo)*k)
