from comum import *
rng=np.random.default_rng(11);p,o=cena(440,1470);cx,cy=575.,880.
hx=lambda s:np.array([int(s[i:i+2],16)/255 for i in(0,2,4)])**2.2
wob=(fbm((H,W),160,1)-.5)*46;R=np.hypot(XX-cx,YY-cy)+wob*.5;A=np.arctan2(YY-cy,XX-cx)+(fbm((H,W),220,2)-.5)*.10
m1=1130-330*np.clip(np.abs(XX-560)/560,0,1)**1.2+(fbm((H,W),190,5)-.5)*260;m2=1230-170*np.clip(np.abs(XX-520)/560,0,1)**1.4+(fbm((H,W),150,6)-.5)*170;agua=1455
base=np.zeros((H,W),np.int32)
an=[0,150,235,340,470,620,800,1010,1260,1600];nd=[1,16,16,24,24,32,32,40,40,40]
lab=np.zeros((H,W),np.int64);ring=np.digitize(R,an)-1
for i in range(len(an)):
    k=ring==i;lab[k]=1000*(i+1)+np.floor((A[k]/(2*np.pi)+.5+.5*(i%2)/nd[i])*nd[i]).astype(int)%nd[i]
base[:]=1;base[YY>m1]=2;base[YY>m2]=3;base[YY>agua]=4
def voro(mask,n,off,sx=1.,sy=1.,it=6):
    ys,xs=np.nonzero(mask);P=np.c_[xs*sx,ys*sy].astype(np.float32);from_=P[rng.integers(0,len(P),n)]
    from scipy.spatial import cKDTree
    sub=P[::17]
    for _ in range(it):
        i=cKDTree(from_).query(sub)[1];from_=np.array([sub[i==j].mean(0) if (i==j).any() else from_[j] for j in range(n)])
    lab[ys,xs]=off+cKDTree(from_).query(P)[1]
voro(base==2,34,20000,1,.8);voro(base==3,34,30000,1,1.1);voro(base==4,64,40000,.45,1.7)
fig=np.where(o>0,o,p)
for g,n in {1:20,2:20,3:3,4:7,5:9,6:1,7:1,8:2,11:34,12:4,13:1,14:1,15:1,16:1}.items():
    mk=fig==g
    if mk.sum()<50:continue
    if n==1:lab[mk]=100000+g*1000
    else:voro(mk,n,100000+g*1000,1.0 if g not in(1,2,5) else 2.0,1 if g not in(1,2,5) else .55)
base[fig>0]=100+fig[fig>0]
_,lab=np.unique(lab*1000+base,return_inverse=True);lab=lab.reshape(H,W);N=lab.max()+1
first=np.zeros(N,int);first[lab.ravel()]=base.ravel();cnt=np.bincount(lab.ravel());mx=np.bincount(lab.ravel(),R.ravel())/cnt;my=np.bincount(lab.ravel(),YY.ravel())/cnt
C=np.zeros((N,3));pal=lambda L:np.array([hx(c) for c in L])
sky=[pal(['ffe79a']),pal(['ffd75e','ffe78f']),pal(['ffb52b','ffc94d','f79a1c']),pal(['f07a16','f7931e','e85d1a']),pal(['d8412f','e4572e','b8325e']),pal(['8e2f7c','a83279','6a2c91']),pal(['4a2f9e','3a3fb0','5b2a86']),pal(['1f3fae','2456c4','2a2f8f']),pal(['12307f','17469c','0f2a6b']),pal(['0c1f55','12307f','0a1a48'])]
F={2:pal(['28308a','3a2f8c','1c4796','4a2f86']),3:pal(['0f5a6e','12486b','167a78','1b3a72']),4:pal(['0e3f8c','1668a8','1b8aa8','123072','2aa0a8']),101:pal(['f6e7c1','fff3d6','ead29b']),102:pal(['b3202c','8f1626','cf3a2b']),103:pal(['f2b430']),104:pal(['fbeecb','f1dca9']),105:pal(['c9452a','a82a28','dd6a2f']),106:pal(['c9804a']),107:pal(['8a4b1f']),108:pal(['3b1d12']),111:pal(['ffffff','f3f6ff','e4ecfb','fff8ea']),112:pal(['f6e3cf','fbeee0']),113:pal(['e9b79c']),114:pal(['0a0508']),115:pal(['d9b79b']),116:pal(['2a1a16'])}
for i in range(N):
    b=first[i]
    if b==1:P=sky[min(int(np.digitize(mx[i],an)-1),9)]
    else:P=F[b]
    C[i]=P[rng.integers(len(P))]*rng.uniform(.78,1.2)
    if b==4 and abs(np.bincount(lab.ravel()==i,XX.ravel())[1]/cnt[i]-cx)<95+ (my[i]-1450)*.10:C[i]=hx(rng.choice(['ffc94d','ffe08a','f79a1c']))
img=C[lab].astype(np.float32)
ds=np.hypot(XX-cx,YY-cy);v=.62+.75*fbm((H,W),70,8,6)+.22*(fbm((H,W),26,9,3)-.5);luz=np.exp(-(ds/620)**1.5);ilum=np.where(fig>0,.62+.55*luz,.55+1.45*luz);ilum=np.where(base==1,np.minimum(ilum,.75+.75*np.clip(ds/300,0,1)),ilum)
e=np.zeros((H,W),np.uint8);e[:,1:]|=(lab[:,1:]!=lab[:,:-1]);e[1:]|=(lab[1:]!=lab[:-1]);b2=cv2.morphologyEx((fig>0).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))
dt=cv2.distanceTransform(1-e,cv2.DIST_L2,5);dt2=cv2.distanceTransform(1-b2,cv2.DIST_L2,5);w=np.where(fig>0,2.3,3.9);a=np.maximum(np.clip(w-dt+.7,0,1),np.clip(5.2-dt2,0,1));a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.7)
gx=cv2.Sobel(cv2.GaussianBlur(a,(0,0),1.6),cv2.CV_32F,0,1);bor=1-np.clip(1-dt/11,0,1)*.45;vin=1-.35*np.clip(((XX/W-.5)/.62)**2+((YY/H-.5)/.60)**2-.35,0,1)
mxx=np.bincount(lab.ravel(),XX.ravel())/cnt;dist=np.hypot(mxx-cx,my-cy)
np.savez('vit.npz',lab=lab.astype(np.int32),C=C.astype(np.float32),lum=(v*ilum*bor).astype(np.float32),a=a,rel=np.clip(-gx,0,1).astype(np.float32),vin=vin.astype(np.float32),first=first,dist=dist,mx=mxx,my=my)
