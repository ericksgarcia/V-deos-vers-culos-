"""Feicoes: formato do rosto, nariz, olhos, barba e expressao de cada pessoa. Vale para todos os angulos."""
import numpy as np
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
from volta import rampa,suave
# largura da testa, das macas, da mandibula, do queixo; quanto o queixo desce
FORMAS=dict(oval=(1,1,1,1,0),redondo=(1.0,1.06,1.1,1.14,-6),quadrado=(1.0,1.01,1.09,1.24,2),fino=(.98,.95,.91,.92,7),coracao=(1.03,1.03,.95,.86,1),longo=(.95,.94,.95,1.02,13),forte=(.96,1.02,1.12,1.3,6),diamante=(.95,1.06,.98,.88,4),magro=(.98,.96,.9,.94,9))
@lru_cache(64)
def _tab(fo):
    t,m,j,q,c=FORMAS[fo] if isinstance(fo,str) else fo;Y=[-300,-205,-150,-104,-64,-26,14,80];y=np.linspace(-300,80,160);return y,PchipInterpolator(Y,[t,t,(t+m)/2,m,j,q,(1+q)/2*.5+.5,1])(y),c
def molde(F,psi,perfil=False):
    fo=F.get('forma','oval')
    if fo=='oval':return None
    y,s,c=_tab(fo);cx=rampa(psi,{0:0,35:7,90:0,180:0});k=.5 if perfil else (1. if psi<116 else .5)
    def f(P):
        o=P.copy();d=P[:,0]-cx;ad=np.abs(d);o[:,0]=P[:,0]+(np.interp(P[:,1],y,s)-1)*k*np.sign(d)*np.interp(ad,[0,74,122],[0,74,34]);u=np.clip((P[:,1]+112)/88,0,1);o[:,1]=P[:,1]+c*u*u*(3-2*u);return o
    return f
def barba_forma(P,tipo,cx):
    """ponta, dividida ou quadrada; P ja e copia"""
    if not tipo:return P
    d=P[:,0]-cx;u=np.clip((P[:,1]+38)/72,0,1.25)
    if tipo=='ponta':P[:,0]=cx+d*(1-.46*u);P[:,1]+=17*u*np.exp(-(d/26)**2)
    elif tipo=='dividida':P[:,1]+=u*(9-34*np.exp(-(d/11)**2));P[:,0]=cx+d*(1-.12*u)
    elif tipo=='quadrada':P[:,0]=cx+d*(1+.17*u);P[:,1]+=u*(8*np.clip(np.abs(d)/40,0,1)-7)
    return P
def humor(F,q):
    """expressao natural da pessoa, somada a do movimento: (sorriso, sobrancelha, abertura do olho)"""
    h=F.get('humor')
    if not h:return q
    q=dict(q);q['sorriso']=float(np.clip(q['sorriso']+h[0],-1,1));q['sob_ang']=float(q['sob_ang']+h[1]);q['palp']=float(q['palp']*h[2]);return q
