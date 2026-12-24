import numpy as np,cv2
from texto import texto
W,H=1080,1920;SC=2 # supersample das mascaras
def proj(nms,ox,sx,k,chao,lado='z',esp=0):
    out={}
    for n in nms:
        d=np.load(n+'.npz');v=d['v'];p=np.c_[W/2+(ox+sx*v[:,0])*k,chao-v[:,1]*k];z=v[:,2]*(1 if sx>0 else -1)
        out[n]=(p,z,d['f'],d['m'])
    return out
def pinta_id(partes,grupos):# z-buffer simples por ordenacao; devolve mapa de ids
    im=np.zeros((H,W),np.uint8);T=[];Z=[];I=[]
    for n,(p,z,f,m) in partes.items():
        g=grupos(n,m)[f[:,0]];T.append(p[f]);Z.append(z[f].mean(1));I.append(g)
    T=np.concatenate(T);Z=np.concatenate(Z);I=np.concatenate(I)
    for i in np.argsort(Z):cv2.fillConvexPoly(im,np.round(T[i]*16).astype(np.int32),int(I[i]),8,4)
    return cv2.medianBlur(im,7)
PAST='tunica manto cinto manga_direita manga_esquerda veu pes_sandalias cajado mao_direita mao_esquerda rosto barba cabelo cordao'.split()
OVE='corpo cabeca orelha0 orelha1 olho0 olho1 perna0 perna1 perna2 perna3 casco0 casco1 casco2 casco3'.split()
GP=dict(tunica=1,manto=2,cinto=3,manga_direita=4,manga_esquerda=4,veu=5,pes_sandalias=6,cajado=7,mao_direita=6,mao_esquerda=6,rosto=6,barba=8,cabelo=8,cordao=3)
GO=dict(corpo=11,cabeca=12,orelha0=13,orelha1=13,olho0=14,olho1=14,**{f'perna{i}':15 for i in range(4)},**{f'casco{i}':16 for i in range(4)})
def cena(k=440,chao=1450,xp=-.60,xo=.58):
    past=pinta_id(proj(PAST,xp,1,k,chao),lambda n,m:np.full(len(m),GP[n]))
    ov=pinta_id(proj(OVE,xo,-1,k,chao),lambda n,m:np.full(len(m),GO[n]))
    # la: contorno em cachos + rabo
    rng=np.random.default_rng(3);c=np.zeros((H,W),np.uint8);cor=(ov==11).astype(np.uint8);cs,_=cv2.findContours(cor,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);q=max(cs,key=len)[:,0]
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    t=0
    while t<s[-1]:
        x,y=q[np.searchsorted(s,t)];r=k*rng.uniform(.030,.045);
        if y<chao-.33*k:cv2.circle(c,(int(x),int(y)),int(r),1,-1)
        t+=r*1.15
    for i in range(7):cv2.circle(c,(int(W/2+(xo+.50+.035*np.sin(i*.5))*k),int(chao-(.74-.045*i)*k)),int(.043*k),1,-1)
    topo=(W/2+(xo-.50)*k,chao-1.03*k)
    for i in range(6):cv2.circle(c,(int(topo[0]+(i-1.6)*.036*k),int(topo[1]+abs(i-2.2)**1.5*.012*k)),int(.036*k),2,-1)
    ov[(c==1)&(ov!=12)&(ov!=13)&(ov!=14)]=11;ov[(c==2)&(ov!=13)&(ov!=14)]=11
    return past,ov
def fbm(sh,s,seed=0,o=5):
    r=np.random.default_rng(seed);out=np.zeros(sh,np.float32);a=1;n=0
    for i in range(o):
        g=r.random((max(2,int(sh[0]/s))+3,max(2,int(sh[1]/s))+3)).astype(np.float32);out+=a*cv2.resize(g,(sh[1],sh[0]),interpolation=cv2.INTER_CUBIC);n+=a;a*=.5;s=max(2,s/2)
    return out/n
def brilho(l,ks=((8,.35),(30,.3),(110,.35)),lim=.6):
    b=np.clip(l-lim,0,None);g=0
    for s,k in ks:
        q=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA);g=g+k*cv2.resize(cv2.GaussianBlur(q,(0,0),s/4),(W,H))
    return l+g
def srgb(l):l=np.clip(l,0,None);l=l/(1+.18*l);return (np.clip(l,0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1]
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
