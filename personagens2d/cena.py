"""Cena em 2.5D: camadas em distancias reais, camera que anda e luz que ilumina cada camada conforme a distancia.
Mundo: x para a direita, y para cima (chao=0), z para o fundo. A camera fica em (x,y,z) e olha para +z."""
from movimentos import *
class Camera:
    def __init__(s,W=1080,H=1920,foco=1500.):s.W,s.H,s.f=W,H,foco;s.x=0.;s.y=300.;s.z=-1500.;s.hor=.5
    def e(s,z):return s.f/max(60.,z-s.z)
    def t(s,x,y,z):k=s.e(z);return s.W/2+(x-s.x)*k,s.H*s.hor-(y-s.y)*k,k
def grad(c,W,H,P):c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,H)],[cor(q) for _,q in P],[u for u,_ in P])))
def aura(c,x,y,r,co,a,modo=skia.BlendMode.kPlus):
    c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,BlendMode=modo,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),r,[cor(co,a),cor(co,a*.36),cor(co,a*.1),cor(co,0)],[0,.28,.6,1])))
_IMG={}
def trigo(sem,n=26,larg=900,alt=300,tom=0.):
    """uma touceira larga de trigo a nanquim, em tres quadros de vento"""
    k=(sem,n,larg,alt)
    if k in _IMG:return _IMG[k]
    o=[]
    for v in range(1):
        s=skia.Surface(larg+240,alt+90);c=s.getCanvas();p=Pena(c,sem);r=np.random.default_rng(sem)
        for i in r.permutation(n):
            x=120+larg*(i+.5)/n+r.normal(0,8);h=alt*r.uniform(.72,1.);d=r.normal(8,16);y0=alt+88;c1=mix((214,166,82),(150,104,46),r.uniform(0,.8));P=curva([(x,y0),(x+d*.2,y0-h*.5),(x+d,y0-h)],n=8)
            p.risco(P,5.4,(26,18,12),suave=False,ponta=(0,0));p.risco(P,3,c1,suave=False,ponta=(0,0));t=P[-1];u=np.array([d*.012+.12,-1.]);u/=np.linalg.norm(u);w=np.array([-u[1],u[0]])
            if r.random()<.7:a=P[6]+0;s_=r.choice([-1,1]);p.forma([a,a+[s_*24,-26],a+[s_*50,-14],a+[s_*24,-16]],c1,1.8)
            for j in range(6):
                for s_ in(-1,1):b=t+u*(j*10-10);p.forma([b,b+w*s_*9+u*5,b+w*s_*7+u*16,b+u*14],mix(c1,(250,214,130),.35),1.8,n=4);p.risco([b+w*s_*7+u*14,b+w*s_*13+u*40],1.2,c1,n=3)
        c.drawRect(skia.Rect.MakeLTRB(0,alt-20,larg+240,alt+90),skia.Paint(BlendMode=skia.BlendMode.kDstIn,Shader=skia.GradientShader.MakeLinear([skia.Point(0,alt-20),skia.Point(0,alt+84)],[cor((0,0,0),255),cor((0,0,0),0)])))
        o.append(s.makeImageSnapshot())
    _IMG[k]=o;return o
def nuvem(sem,W=900,H=260):
    k=('n',sem)
    if k in _IMG:return _IMG[k]
    s=skia.Surface(W,H);c=s.getCanvas();r=np.random.default_rng(sem);p=Pena(c,sem);n=9;x=np.linspace(70,W-70,n);h=np.array([math.sin(math.pi*(i+.6)/(n+.4))*r.uniform(70,150) for i in range(n)]);P=[(20,H-50)]
    for a,b in zip(x,h):P+=[(a-34,H-60-b*.72),(a,H-60-b),(a+36,H-60-b*.75)]
    P+=[(W-20,H-50),(W*.7,H-36),(W*.4,H-30),(W*.2,H-38)];q=p.forma(P,(62,72,108),3,contorno=(16,18,36),sombra=((26,32,60),(0,H*.25),(0,H-30)));p.dentro(q)
    for a,b in zip(x,h):p.risco([(a-30,H-64-b*.6),(a-4,H-70-b*.86),(a+26,H-66-b*.62)],3.2,(150,164,206),150,(.4,.5));p.hachura((a-26,H-70-b*.3),(a+30,H-70-b*.3),5,8,22,1.4,110,(14,16,34))
    p.fora();_IMG[k]=s.makeImageSnapshot();return _IMG[k]
def arvore(sem,W=420,H=520,cip=False):
    """oliveira (ou cipreste) a nanquim"""
    k=('a',sem,cip)
    if k in _IMG:return _IMG[k]
    s=skia.Surface(W,H);c=s.getCanvas();r=np.random.default_rng(sem);p=Pena(c,sem);b=(W/2,H-10)
    if cip:
        L=[(W/2-46,H-60),(W/2-60,H*.6),(W/2-42,H*.3),(W/2+4,20),(W/2+46,H*.32),(W/2+60,H*.62),(W/2+42,H-60)];p.risco([b,(W/2,H-90)],20,(40,28,26),ponta=(0,0));q=p.forma(L,(38,58,56),3.4,sombra=((16,26,34),(W/2+50,0),(W/2-50,0)));p.dentro(q)
        for i in range(60):x=r.uniform(W/2-60,W/2+60);y=r.uniform(40,H-60);p.risco([(x,y+26),(x+3,y+10),(x+(W/2-x)*.12,y-10)],2,(12,18,22) if i%3 else (86,112,92),200)
        p.fora()
    else:
        for d,w in((-70,26),(60,24),(-6,30)):p.risco([(b[0]+d*.1,b[1]),(b[0]+d*.05-8,H*.74),(b[0]+d*.7,H*.55),(b[0]+d*1.2,H*.4)],w,(24,16,14),ponta=(0,.2));p.risco([(b[0]+d*.1,b[1]),(b[0]+d*.05-8,H*.74),(b[0]+d*.7,H*.55)],w-7,(74,56,46),ponta=(0,.2))
        for i,(x,y,R) in enumerate([(130,210,86),(292,214,84),(210,130,98),(94,268,56),(330,268,54),(212,236,84)]):
            P=[(x+R*math.cos(a)*r.uniform(.86,1.12),y+R*.78*math.sin(a)*r.uniform(.86,1.12)) for a in np.linspace(0,6.283,13,endpoint=False)];q=p.forma(P,(66,88,66),3,sombra=((22,34,38),(x+R*.6,y-R*.6),(x-R*.5,y+R*.6)));p.dentro(q)
            for _ in range(34):
                a=r.uniform(0,6.283);u=r.uniform(0,.95)**.5*R;X=x+u*math.cos(a);Y=y+u*.78*math.sin(a);g=r.uniform(-.6,.6);p.forma([(X-9,Y+g*6),(X,Y-3.5),(X+9,Y-g*6),(X,Y+3)],(126,146,100) if r.random()<.45 else (44,62,52),1.1,n=4)
            p.fora()
    _IMG[k]=s.makeImageSnapshot();return _IMG[k]
def vila(W=1000,H=320):
    if 'v' in _IMG:return _IMG['v']
    s=skia.Surface(W,H);c=s.getCanvas();r=np.random.default_rng(3);p=Pena(c,3)
    for i in range(26):
        u=r.uniform(-1,1);x=W/2+u*400;y=H-26-(1-abs(u)**1.4)*r.uniform(20,150);w=r.uniform(46,84);h=r.uniform(36,66)
        q=p.forma([(x-w/2,y),(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y),(x+w/2,H),(x-w/2,H)],mix((74,72,96),(48,48,74),r.random()),2.6,suave=False,contorno=(14,14,28))
        p.hachura((x-w/2+3,y-h+6),(x-w/2+3,y),6,14,5,1.2,120,(14,14,28))
        if r.random()<.4:p.risco([(x-w/2-4,y-h),(x+w/2+4,y-h)],5,(20,18,34),suave=False,ponta=(0,0))
        if r.random()<.62:
            X=x+r.uniform(-w*.2,w*.24);Y=y-h*.5;aura(c,X,Y,26,(255,150,60),120);p.forma([(X-5,Y+8),(X-5,Y-4),(X,Y-9),(X+5,Y-4),(X+5,Y+8)],(255,206,116),1.6,suave=False)
    _IMG['v']=s.makeImageSnapshot();return _IMG['v']
def poe(cv,im,x,y,e,M=None,a=255):
    pt=skia.Paint(AntiAlias=True,Alpha=int(a))
    if M is not None:pt.setColorFilter(skia.ColorFilters.Matrix(M))
    cv.save();cv.translate(x,y);cv.scale(e,e);cv.drawImage(im,-im.width()/2,-im.height(),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),pt);cv.restore()
def tinge(r,g,b,nev=0.,cn=(46,50,74)):return [r*(1-nev),0,0,0,cn[0]/255*nev,0,g*(1-nev),0,0,cn[1]/255*nev,0,0,b*(1-nev),0,cn[2]/255*nev,0,0,0,1,0]
_N=np.random.default_rng(8).normal(0,1,(480,270))
class Cena:
    """d['atores']=[(x,z,q,ficha,escala)]; luzes saem das lampadas dos atores"""
    def __init__(s,cam,sem=5):
        s.c=cam;r=np.random.default_rng(sem);s.est=[(r.uniform(-.1,1.1),r.uniform(0,.46)**1.0,r.uniform(.6,2.3),r.uniform(0,6)) for _ in range(170)]
        s.tufos=[]
        for z in(-430,130,250,400,600,850,1150,1500,2050,2800,3800):
            L=820 if z<2000 else 1300;n=int(10000/L)
            for i in range(-n//2,n//2+1):s.tufos.append((i*L*.74+r.uniform(-60,60)+(z%7)*50,z+r.uniform(-20,20),int(r.integers(0,4)),L,r.uniform(.9,1.1)*(.34 if z<0 else 1),r.uniform(0,6)))
        s.vag=[(r.uniform(-900,900),r.uniform(60,620),r.uniform(-700,900),r.uniform(0,6)) for _ in range(34)]
    def pinta(s,cv,atores,t):
        C=s.c;W,H=C.W,C.H;hz=C.t(0,0,60000)[1];u=hz/H
        grad(cv,W,H,[(0,(10,14,34)),(u*.6,(26,36,66)),(u,(74,72,88)),(min(1,u+.12),(26,24,26)),(1,(14,11,10))])
        for x,y,b,f in s.est:
            X=(x*W-C.x*.012);cv.drawCircle(X,y*hz/.46,b*(W/1080),skia.Paint(AntiAlias=True,Color=cor((236,232,214),130+90*math.sin(t*1.7+f))))
        mx,my=W*.74-C.x*.03,hz*.36;aura(cv,mx,my,W*.62,(120,144,205),105);R=W*.085;pl=Pena(cv,2);q=pl.forma([(mx+R*math.cos(a),my+R*math.sin(a)) for a in np.linspace(0,6.283,16,endpoint=False)],(244,238,214),2.4,contorno=(60,60,84),sombra=((196,192,184),(mx-R*.3,my-R*.4),(mx+R,my+R)));pl.dentro(q)
        for x,y,s_ in((-.35,-.25,.24),(.3,.1,.3),(-.1,.45,.17),(.12,-.5,.13),(-.55,.25,.12)):pl.mancha(mx+x*R,my+y*R,s_*R,s_*R*.8,(168,166,166),150,3)
        pl.fora()
        for i,(x,y,e_,v,a) in enumerate(((.2,.30,1.05,9,215),(.86,.50,1.2,6,235),(.42,.66,.95,13,220),(-.12,.72,1.25,8,235),(.98,.17,.62,12,190))):poe(cv,nuvem(i),x*W+t*v*.8-C.x*(.03+.02*i),y*hz+120,e_*W/1080,None,a)
        X_,Y_,k_=None,None,None
        for z,h,co,f in((26000,2600,(40,46,72),1.),(15000,1250,(30,34,54),2.3),(8500,520,(22,24,38),4.1)):
            xs=np.linspace(-W*.1,W*1.1,46);k=C.e(z);wx=(xs-W/2)/k+C.x;y=h*(.55+.25*np.sin(wx/(z*.21)+f)+.2*np.sin(wx/(z*.083)+f*2));Y=H*C.hor-(y-C.y)*k;P=np.vstack([np.c_[xs,Y],[[W*1.1,H],[-W*.1,H]]]);cv.drawPath(caminho(P),skia.Paint(AntiAlias=True,Color=cor(co)));Pena(cv,3).risco(np.c_[xs,Y],4*W/1080,(12,12,22),suave=False,trem=.6,ponta=(0,0))
            if z==15000:X_,Y_,k_=C.t(1500,900,z);poe(cv,vila(),X_,Y_,k_*3.4,tinge(.9,.9,1.05,.22))
        r=np.random.default_rng(9);pc=Pena(cv,4)# chao batido do caminho
        cv.drawRect(skia.Rect.MakeLTRB(0,C.t(0,0,3800)[1],W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,hz),skia.Point(0,H)],[cor((38,34,46)),cor((30,24,26))])))
        for x,z,cip,sm,e_ in((-1500,5200,1,1,1.5),(-900,5000,1,2,1.2),(2100,5600,1,3,1.6),(-2700,4600,0,4,1.7),(1050,4300,0,5,1.5),(3100,4700,0,6,1.7),(-260,6000,1,7,1.2)):
            X,Y,k=C.t(x,-60,z);poe(cv,arvore(sm,cip=bool(cip)),X,Y,k*e_,tinge(.50,.60,.95,.42))
        # luzes no mundo
        L=[]
        for x,z,q,F,e_ in atores:
            if int(q['obj_t'])==1:J=esqueleto(q);P=J['pulso_t'];la=q['lado']*J['lado'];L.append((x+(P[0]+q['x'])*la*e_,-(P[1]+q['y']-46)*e_,z-40,1+.05*math.sin(t*11)+.035*math.sin(t*17.3)))
        for lx,ly,lz,b in L:
            A,B_,k=C.t(lx,0,lz);cv.save();cv.translate(A,B_);cv.scale(1,.3);aura(cv,0,0,760*k*b,(214,132,62),190);cv.restore()
        for i in range(150):
            x=r.uniform(-1500,1500);z=r.uniform(-620,120);w=r.uniform(14,60);X,Y,k=C.t(x,0,z);g=sum(1/(1+((x-lx)/380)**2+((z-lz)/300)**2) for lx,ly,lz,b in L)
            if -80<X<W+80 and Y<H+20:pc.risco([(X,Y),(X+w*k*.5,Y-3*k),(X+w*k,Y+1*k)],2.2*k,mix((14,11,14),(120,72,40),min(.9,g*.25)) if i%3 else (12,9,10),200,n=3)
        it=[(z,'t',(x,i,l,k,f)) for x,z,i,l,k,f in s.tufos if z>C.z+130]+[(z,'a',(x,q,F,e_)) for x,z,q,F,e_ in atores]
        for z,ty,d in sorted(it,key=lambda o:-o[0]):
            fog=float(np.clip((z-300)/5200,0,.86))
            if ty=='t':
                x,i,l,k,f=d;X,Y,e=C.t(x,0,z)
                if X+l*e<-50 or X-l*e*1.0>W+50:continue
                im=trigo(i,int(l/30),l,300)[0];amb=np.array([.20,.24,.40])*(1-fog)+np.array([.30,.34,.50])*fog;g=0.
                for lx,ly,lz,b in L:g+=b*1.25/(1+((x-lx)/430)**2+((z-lz)/430)**2)*(1.25 if z>lz else .5)
                M=amb+np.array([1.05,.74,.40])*min(g,1.15);cm=[0]*20
                for a in range(3):cm[a*6]=float(M[a]*(1-fog*.6));cm[a*5+4]=float(np.array([46,50,70])[a]*fog*.7/255)
                cm[18]=1;cv.save();cv.translate(X,Y+30*e);cv.scale(e*k,e*k);cv.skew(math.sin(t*1.5+f+x*.0016)*.055+math.sin(t*2.7+f*2)*.02,0);cv.translate(-(l+240)/2,-(390));pt=skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Matrix(cm))
                b=max(0,(-250-z)/75)*W/1080
                if b>.6:pt.setImageFilter(skia.ImageFilters.Blur(b/(e*k),b/(e*k)))
                cv.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),pt);cv.restore()
            else:
                x,q,F,e_=d;X,Y,e=C.t(x,0,z);e*=e_
                aura(cv,X,Y,190*e,(0,0,0),150,skia.BlendMode.kSrcOver) if 0 else cv.drawOval(skia.Rect.MakeLTRB(X-90*e,Y-14*e,X+90*e,Y+16*e),skia.Paint(AntiAlias=True,Color=cor((6,5,8),150),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9*e)))
                sf=skia.Surface(W,H);d=sf.getCanvas();d.translate(X,Y);d.scale(e,e);desenhar(d,q,F,1,luz=None);im=sf.makeImageSnapshot();d=None
                lu=min(L,key=lambda l:abs(l[0]-x)+abs(l[2]-z)) if L else None;sf=skia.Surface(W,H);d=sf.getCanvas();d.drawImage(im,0,0)
                AT=skia.BlendMode.kSrcATop;m=skia.Surface(W,H);mc=m.getCanvas();mc.drawColor(cor((74,84,140)))
                for lx,ly,lz,b in L:A,B_,k=C.t(lx,ly,lz);dz=abs(lz-z);aura(mc,A,B_,780*k*b,(255,212,150),255/(1+(max(0,dz-60)/330)**2))
                # volume: o contorno borrado vira relevo e recebe a luz de lado
                dx=1 if lu is None or C.t(*lu[:3])[0]>=X else -1;bl=lambda s_:skia.ImageFilters.Blur(s_*e,s_*e)
                d.drawImage(m.makeImageSnapshot(),0,0,skia.SamplingOptions(),skia.Paint(BlendMode=skia.BlendMode.kModulate))
                def borda(ox,oy,s_,co,a,modo):# faixa junto a borda voltada para a luz
                    B=skia.Surface(W,H);b=B.getCanvas();b.drawImage(im,0,0,skia.SamplingOptions(),skia.Paint(ColorFilter=skia.ColorFilters.Blend(cor(co),skia.BlendMode.kSrcIn)));b.drawImage(im,ox*e,oy*e,skia.SamplingOptions(),skia.Paint(BlendMode=skia.BlendMode.kDstOut,ImageFilter=bl(s_)));B=B.makeImageSnapshot()
                    d.drawImage(B,0,0,skia.SamplingOptions(),skia.Paint(BlendMode=modo,Alpha=int(a)))
                borda(26*dx,-10,13,(10,8,34),150,AT);borda(-7*dx,5,3.2,(255,176,84),235 if lu and abs(lu[2]-z)<260 else 110,skia.BlendMode.kPlus);borda(5*dx,7,2.4,(120,156,230),150,skia.BlendMode.kPlus)
                cv.drawImage(sf.makeImageSnapshot(),0,0)
        for lx,ly,lz,b in L:A,B_,k=C.t(lx,ly,lz);aura(cv,A,B_,520*k*b,(255,150,60),70);aura(cv,A,B_,120*k*b,(255,210,130),120)
        for x,y,z,f in s.vag:
            X,Y,e=C.t(x+math.sin(t*.7+f)*40,y+math.sin(t*.9+f*2)*30,z);aura(cv,X,Y,15*e,(255,214,120),max(0,200*math.sin(t*1.3+f*3)))
        # brilho que vaza das partes claras + grao de papel
        im=cv.getSurface().makeImageSnapshot();pq=skia.Surface(W//6,H//6);g=pq.getCanvas();g.scale(1/6,1/6);g.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(ColorFilter=skia.ColorFilters.Matrix([1.7,0,0,0,-.80,0,1.7,0,0,-.80,0,0,1.7,0,-.80,0,0,0,1,0]),ImageFilter=skia.ImageFilters.Blur(26,26)))
        cv.save();cv.scale(6,6);cv.drawImage(pq.makeImageSnapshot(),0,0,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kPlus,Alphaf=.55));cv.restore()
        if 'g' not in _IMG:n_=np.clip(128+_N*17,0,255).astype(np.uint8);_IMG['g']=skia.Image.fromarray(np.dstack([n_,n_,n_,np.full_like(n_,255)]).copy(order='C'))
        cv.save();cv.scale(W/270,W/270);cv.drawImage(_IMG['g'],0,0,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Alphaf=.55));cv.restore()
        cv.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(W/2,H*.52),H*.66,[cor((0,0,0),0),cor((0,0,0),0),cor((4,3,8),205)],[0,.55,1])))
