from comum import *
rng=np.random.default_rng(2);p,o=cena(440,1440);acc=np.zeros((H,W,3),np.float32)
Q=[]
def curvas(mask,mn=60):
    cs,_=cv2.findContours(mask.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);r=[]
    for c in cs:
        c=c[:,0].astype(np.float32)
        if len(c)<mn:continue
        k=max(3,int(len(c)*.006)|1);k=min(k,15)|1;e=np.r_[c[-k:],c,c[:k]];e=np.c_[np.convolve(e[:,0],np.ones(k)/k,'same'),np.convolve(e[:,1],np.ones(k)/k,'same')][k:-k];r.append(np.r_[e,e[:1]])
    return r
def fio(c,cor,n,esp,f,peso=1.):
    global acc
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];m=max(8,int(u[-1]/3));t=np.linspace(0,u[-1],m);x=np.interp(t,u,c[:,0]);y=np.interp(t,u,c[:,1]);d=np.c_[np.gradient(x),np.gradient(y)];d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6;nn=np.c_[-d[:,1],d[:,0]]
    for i in range(n):
        a=rng.random(4)*6.28;L=u[-1];w=esp*(rng.random()**2)*(np.sin(t/ (60+80*rng.random())+a[0])*.6+np.sin(t/(23+30*rng.random())+a[1])*.4);q=np.c_[x,y]+nn*w[:,None];b=np.zeros((H,W),np.uint8);cv2.polylines(b,[np.int32(q*16)],False,int(255*rng.uniform(.35,1)),1,cv2.LINE_AA,4);acc+=(b/255.*f*peso)[...,None].astype(np.float32)*np.array(cor,np.float32)
O=(1.,.56,.17);B=(.62,.80,1.);BR=(1,.86,.62)
for g,(n,e) in {2:(9,9),1:(9,7),4:(9,6),5:(9,7),3:(4,3),6:(6,2),8:(8,6),7:(8,3)}.items():
    for c in curvas(p==g):fio(c,O if g not in(6,3) else BR,n,e,.42)
# pregas
for g in(1,2,5):
    ys,xs=np.nonzero(p==g);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    M=(p==g)
    for i in range(26):
        s=i/25;yy=np.arange(y0,y1,4.);lin=[]
        for y in yy.astype(int):
            r=np.nonzero(M[y])[0]
            lin.append((r[0]+(r[-1]-r[0])*(s+.02*np.sin(y/60+i)),y) if len(r)>4 else None)
        q=np.array([a for a in lin if a]);
        if len(q)>12:
            v=M[q[:,1].astype(int),np.clip(q[:,0].astype(int),0,W-1)]
            for seg in np.split(np.arange(len(q)),np.nonzero(~v)[0]):
                if len(seg)>12:fio(q[seg[1:]],O,1,3,.20)
for c in curvas(o>0):fio(c,B,10,8,.40)
for g in(12,13,15):
    for c in curvas(o==g):fio(c,B,4,3,.35)
for c in curvas(o==14,8):fio(c,(1,.9,.7),12,1.5,.8)
la=o==11;ys,xs=np.nonzero(la)
for _ in range(330):
    i=rng.integers(len(ys));u=np.linspace(0,rng.uniform(3,5.2)*np.pi,60);R=rng.uniform(13,30)*(u/u[-1])**.8;a0=rng.random()*6.28;q=np.c_[xs[i]+R*np.cos(u+a0),ys[i]+R*np.sin(u+a0)]
    j=q.astype(int);j=np.clip(j,0,[W-1,H-1])
    if la[j[:,1],j[:,0]].mean()>.9:fio(q,B,2,2,.33)
fg=acc.copy();dentro=((p>0)|(o>0)).astype(np.float32)[...,None]
# montanhas em linhas de luz
acc[:]=0;x=np.arange(0,W+4,4.);oc=np.full(W+8,9999.)
for i in range(15):
    f=np.random.default_rng(100+i//5);n=lambda k:np.interp(x/W*k,np.arange(k+3),f.random(k+3));y=1010+i%5*16+(i//5)*105-(420-90*(i//5))*np.clip(np.abs(x/W-.54)/.5,0,1)**1.1*(1-.08*(i%5))-150*(n(6)-.5)-70*(n(15)-.5)-24*(n(41)-.5);fio(np.c_[x,y],(.10,.25,.75),1,2,.42*(1-.15*(i%5)))
# luz: fios que descem
for i in range(210):
    s=rng.normal(0,1);x0=560+s*120;yy=np.linspace(-20,1440,160);q=np.c_[560+(x0-560)*(.35+1.1*((yy/1440)**2))+10*np.sin(yy/170+i),yy];fio(q,O,1,5,.060*np.exp(-s*s*.4)*2)
fundo=acc.copy();tot=fundo*(1-.80*dentro)+fg
# particulas
pt=np.zeros((H,W,3),np.float32)
for _ in range(900):
    bb=rng.uniform(.2,1);x_,y_=560+rng.normal(0,230),rng.uniform(100,1440);cv2.circle(pt,(int(x_*16),int(y_*16)),int(rng.uniform(.6,2.4)*16),tuple(float(v)*bb for v in O),-1,cv2.LINE_AA,4)
tot+=pt*(1-.7*dentro)
# reflexo
c0=1446;ref=np.zeros_like(tot);h=H-c0;src=tot[c0-h:c0][::-1];yy,xx=np.mgrid[0:h,0:W].astype(np.float32);ref[c0:]=cv2.remap(src,xx+(4+yy*.045)*np.sin(yy/5.5+3*np.sin(xx/140)),yy,cv2.INTER_LINEAR)*np.exp(-yy/260)[...,None]*.75
tot[c0:]=0;tot+=ref;g=0
for s,k in((3,.9),(12,.9),(45,.8),(150,.7)):
    q=cv2.resize(tot,(W//2,H//2),interpolation=cv2.INTER_AREA);g=g+k*cv2.resize(cv2.GaussianBlur(q,(0,0),s/2),(W,H))
out=tot*1.5+g*.62+np.array([.0015,.003,.010]);im=srgb(out);cv2.imwrite('../estilos/3_fios.png',texto(im,['porque tu','estás comigo;'],{'comigo'},9,0,.3,215,122))
