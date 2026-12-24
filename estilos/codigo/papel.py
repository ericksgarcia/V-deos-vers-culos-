from comum import *
p,o=cena(440,1490);hx=lambda s:np.array([int(s[i:i+2],16)/255 for i in(0,2,4)])**2.2
cx,cy=600.,900.;r=np.hypot(XX-cx,YY-cy);g=np.clip(r/900,0,1)[...,None]
img=(hx('fff6d8')*(1-g)**2+hx('ffc45a')*2*g*(1-g)+hx('ef7d3a')*g**2)*1.55*(1-.35*g);img=img.astype(np.float32)
fib=lambda s:(fbm((H,W),7,s,3)-.5)*.16+(fbm((H,W),90,s+50,3)-.5)*.10
def camada(mask,cor,s,alt,luzb=.5):# mask 0..1
    global img
    m=cv2.GaussianBlur(mask.astype(np.float32),(0,0),.8)
    dx,dy=(0,alt*.5);sh=0
    for q,k in((alt*.35,.45),(alt*1.3,.40)):sh=sh+k*cv2.GaussianBlur(cv2.warpAffine(m,np.float32([[1,0,0],[0,1,-dy*.4]]),(W,H)),(0,0),q)
    img=img*(1-.72*np.clip(sh,0,1))[...,None]
    dd=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5);glow=np.exp(-dd/70)*np.exp(-(r/640)**2)
    c=hx(cor)*(1+fib(s))[...,None];c=c+hx('ffb066')*(glow*luzb*.55)[...,None];borda=np.clip(1-np.abs(dd-1.6)/1.6,0,1)*(m>.5);c=c*(1+borda*.9)[...,None]+hx('ffe2b0')*(borda*.12*np.exp(-(r/800)**2))[...,None]
    img=img*(1-m[...,None])+c*m[...,None];img=img.astype(np.float32)
# sol recortado em aneis
for i,(R,c) in enumerate(((560,'f6a04a'),(420,'fbb95f'),(300,'ffd384'))):
    w=R+16*np.sin(np.arctan2(YY-cy,XX-cx)*24);camada(r>w,['e8703a','f28c43','f9ab55'][i],i,14,.2)
def monte(base,amp,vale,s,det):
    x=np.linspace(0,1,W);n=lambda f,q:np.interp(x*f,np.arange(int(f)+3),np.random.default_rng(q).random(int(f)+3))
    y=base-amp*np.clip(np.abs(x-vale)/.55,0,1)**.9-det*(n(7,s)-.5)*1.6-det*.6*(n(17,s+1)-.5)-det*.25*(n(43,s+2)-.5);return YY>y[None]
camada(monte(1180,330,.55,1,190),'c4504a',10,18);camada(monte(1250,420,.56,7,180),'8c3a5c',11,22);camada(monte(1330,430,.54,14,170),'54306a',12,26,.4);camada(monte(1410,400,.57,22,150),'2f2a63',13,28,.35)
# agua em faixas recortadas
for i in range(5):
    y=1440+i*62+12*np.sin(XX/ (95+18*i)+i*1.7)+5*np.sin(XX/37+i);camada(YY>y,['27467f','1f3b75','1a3069','152659','101c48'][i],20+i,13,.25)
def fig(sel,cor,s,alt,lz=.9):camada(sel,cor,s,alt,lz)
P=p>0;camada(P,'5c2233',30,16,.6)
for g_,c in((2,'8e2f38'),(1,'f0dcb4'),(4,'fae9c6'),(5,'a83a34'),(3,'e0a13a'),(6,'c98a5c'),(8,'3c2320'),(7,'6b3f22')):camada(p==g_,c,31+g_,5,.35)
camada((o>0),'cfc3cf',50,16,.6);camada((o==15)|(o==16),'8d7787',51,4,.3);camada(o==11,'f7efe6',52,7,.3)
rng=np.random.default_rng(4);ys,xs=np.nonzero(cv2.erode((o==11).astype(np.uint8),np.ones((41,41))));pt=[]
for _ in range(4000):
    i=rng.integers(len(ys));q=(xs[i],ys[i])
    if all((q[0]-a)**2+(q[1]-b)**2>42**2 for a,b in pt):pt.append(q)
for t in (0,1):
    c=np.zeros((H,W),np.uint8)
    for j,(a,b) in enumerate(pt):
        if j%2==t:
            u=np.linspace(0,4.6*np.pi,60);R=23*(u/u[-1])**.8;a0=rng.random()*6.28;cv2.polylines(c,[np.int32(np.c_[a+R*np.cos(u+a0),b+R*np.sin(u+a0)]*16)],False,1,5,cv2.LINE_AA,4)
    camada(c,'fffaf0' if t else 'e9dcd6',60+t,4,.15)
camada(o==12,'f3dfcf',55,6,.3);camada(o==13,'dfae9c',56,7,.3);camada(o==14,'20131a',57,2,0)
# moldura frontal
cam=(((XX/W-.5)/.50)**4+((YY/H-.50)/.545)**6+(fbm((H,W),210,77,3)-.5)*.42)>1;camada(cam,'0b1236',70,42,.12)
out=brilho(img,lim=.8);L=(out@np.array([.3,.6,.1]))[...,None];im=srgb(L+(out-L)*1.1);cv2.imwrite('../estilos/2_papel.png',texto(im,['porque tu','estás comigo;'],{'comigo'},9,0,.3,245,112))
