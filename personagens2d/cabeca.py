# Base unica dos personagens: um corpo articulado; a "ficha" troca pele, cabelo, barba, roupa e objeto
import numpy as np,skia,math
from tinta import *
from volta import *
JESUS=dict(pele=(236,196,154),pele_s=(168,108,80),cab=(74,44,30),cab_l=(142,86,48),tunica=(226,208,172),tun_s=(150,122,96),manto=(150,48,38),man_s=(86,24,26),cinto=(98,62,36),objeto='lampada',cabelo='longo',barba=1)
MULHER=dict(pele=(228,180,138),pele_s=(158,98,74),cab=(44,28,24),cab_l=(96,60,42),tunica=(112,128,122),tun_s=(52,66,72),manto=(196,150,82),man_s=(118,78,40),cinto=(90,54,34),objeto='lampada',cabelo='veu',barba=0)
HOMEM=dict(pele=(206,152,108),pele_s=(134,80,56),cab=(34,24,22),cab_l=(84,60,48),tunica=(176,140,98),tun_s=(104,72,50),manto=(66,82,72),man_s=(30,42,42),cinto=(70,44,30),objeto='lampada',cabelo='curto',barba=.55)
def mecha(p,E,w,f,sway=0,luz=None,fios=2,contorno=2.3,ponta=1.35,vento=0,fase=0,raiz=.62,pontas=0,cad=None):
    E=[(x,y if y<-70 else -70+(y+70)*.74) for x,y in E] if pontas else E
    if pontas:
        for j in range(pontas):
            k=E[len(E)//2:];g=(-1)**j*(5+4*j);mecha(p,[(x+g*i/len(k)*2.2,y-i*7*(1+j*.5)) for i,(x,y) in enumerate(k)],w*.5,mix(f,(20,10,8),.12),sway,None,1,contorno*.8,ponta,vento*.8,fase,cad=None if cad is None else np.array([np.interp(np.linspace(.5,1,7),np.linspace(0,1,7),cad[:,z]) for z in(0,1)]).T*(1.12+.1*j))
    q=curva(p.W(E),n=9);m=len(q);u=np.linspace(0,1,m);q=q.copy()
    if cad is not None:q=q+np.c_[np.interp(u,np.linspace(0,1,7),cad[:,0]),np.interp(u,np.linspace(0,1,7),cad[:,1])]
    else:q[:,0]+=(vento+sway*np.sin(fase+u*2.6))*u**1.6
    d=np.gradient(q,axis=0);N=np.c_[-d[:,1],d[:,0]]/(np.linalg.norm(d,axis=1)[:,None]+1e-6)
    W=w/2*np.interp(u,[0,.15,.5,.8,1],[raiz,.9,1,.62,.0])**(1/ponta*1.2)
    A=q+N*W[:,None];B=q-N*W[:,None];P=np.vstack([A,B[::-1]]);p.nv+=len(P);p.nt+=len(P)-2
    if p.malha:p.forma(P,f,1,suave=False);return
    p.c.drawPath(caminho(P),skia.Paint(AntiAlias=True,Color=cor(f)))
    if luz is not None:
        h=(np.sin(np.pi*np.clip((u-.06)/.8,0,1))**.7)[:,None];g=np.vstack([q+N*W[:,None]*(.37-.27*h),(q+N*W[:,None]*(.37+.27*h))[::-1]]);p.c.drawPath(caminho(g),skia.Paint(AntiAlias=True,Color=cor(luz,120)))
    for i in range(fios):
        k=(i+1)/(fios+1)*2-1;s=q+N*(W*k*.85)[:,None];a=int(m*p.r.uniform(.04,.2));b=int(m*p.r.uniform(.72,.95));p.risco(s[a:b],contorno*.55,a=200,ponta=(.3,.5),suave=False,trem=.2)
    p.risco(A,contorno,suave=False,ponta=(.1,.1));p.risco(B,contorno*.9,suave=False,ponta=(.1,.1))
MT=[([(-40,-215),(-92,-170),(-108,-95),(-98,-30),(-122,38),(-112,74)],46),([(-20,-220),(-74,-170),(-88,-80),(-72,0),(-88,58),(-72,92)],50),([(20,-220),(-30,-140),(-46,-40),(-40,30),(-50,78),(-34,100)],54),([(50,-215),(84,-160),(88,-90),(84,-28),(100,18),(92,48)],34),([(40,-200),(66,-120),(66,-40),(66,24),(76,58),(62,78)],40)]
MF=[([(16,-240),(-40,-248),(-82,-204),(-94,-140),(-90,-90),(-104,-44)],40,0,0),
       ([(20,-242),(-30,-236),(-70,-190),(-78,-130),(-70,-70),(-88,-14),(-80,26)],36,1,1),
       ([(24,-240),(-14,-226),(-52,-184),(-64,-132),(-58,-82),(-74,-30),(-62,8),(-72,40)],27,1,1),
       ([(26,-238),(4,-222),(-30,-196),(-50,-164),(-52,-126)],17,1,1),
       ([(26,-240),(58,-240),(84,-206),(90,-160),(84,-112),(96,-64),(86,-26),(98,8)],27,1,1),
       ([(28,-238),(52,-226),(74,-196),(80,-160)],15,1,1),
       ([(20,-250),(50,-254),(82,-228),(98,-180),(98,-130),(108,-90)],22,0,1)]
def _res(E,comp):
    E=[(x,y if y<-70 or not comp else -70+(y+70)*.74) for x,y in E];q=curva(E,n=9);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];z=np.linspace(0,L[-1],7);return np.c_[np.interp(z,L,q[:,0]),np.interp(z,L,q[:,1])]
CADEIAS=[('t%d'%i,_res(E,1)) for i,(E,w) in enumerate(MT)]+[('f%d'%i,_res(m[0],m[0][-1][1]>-60)) for i,m in enumerate(MF)]+[('v',np.c_[np.full(7,-40.),np.linspace(-40,95,7)]),('w',np.c_[np.full(7,60.),np.linspace(-40,75,7)])]+[('b%d'%i,np.c_[np.linspace(x,24+(x-24)*.6,7),np.linspace(-50,56-abs(x-24)*.5,7)]) for i,x in enumerate((-50,-18,14,46,74))]+[('h%d'%i,np.array([(x*(.85+.1*k),-150+k*40) for k in range(7)],float)) for i,x in enumerate((-86,84,-62,60,-36,36,-10,14))]
# mechas do lado e de tras, que so aparecem quando a cabeca gira: (azimute, cadeia de fisica)
ML=[(-90,'t1',34,-4),(-101,'f1',28,10),(-112,'t0',34,-14),(-123,'t1',28,6),(-134,'t0',34,-6),(-146,'t1',28,12),(-158,'t0',34,-10),(-172,'t1',30,4),(98,'f4',30,0),(112,'t3',30,8),(128,'t3',30,-8)]
def _lado(az,dy=0,f=0.):
    a=math.radians(az);R=[(-240,10),(-216,58),(-168,97),(-108,103),(-52,93),(0,107),(44+dy*.6,94),(86+dy,105)];o=[(math.radians(6*math.sin(k*1.9+f)*(k>2))+a,q,y) for k,(y,q) in enumerate(R)]
    return [(q*math.sin(b),y) for b,q,y in o],np.array([q*math.cos(b)*.72 for b,q,y in o])
def mechas_longas(p,F,v,f,frente):
    """cabelo longo em volta de toda a cabeca; frente=False desenha o que fica atras do rosto, True o que fica na frente"""
    C,L=F['cab'],F['cab_l'];d=mix(C,(20,10,8),.25);e=mix(C,(20,10,8),.42);g=p.psi-35;I=[]
    for i,(E,w) in enumerate(MT):I.append((E,casca(E,-1),dict(w=w*(.9-.3*min(1,abs(g)/40)),c=e,sw=5,l=None,fi=4,fa=f+i,po=2,k='t%d'%i,rz=.62)))
    for i,(az,k,w_,dy) in enumerate(ML):
        E,z=_lado(az,dy,i*1.3);I.append((E,z,dict(w=w_,c=C if i%2 else d,sw=4,l=L if i%2==0 else None,fi=3,fa=f+i*1.3,po=2,k=k,rz=.3)))
    for i,(E,w,c,l) in enumerate(MF):I.append((E,casca(E,1),dict(w=w*.92,c=C if c else d,sw=4+i%3,l=L if l else None,fi=4 if w>20 else 2,fa=f+i*.8,po=2 if E[-1][1]>-60 else 0,k='f%d'%i,rz=.3)))
    O=[]
    for n,(E,z,a) in enumerate(I):
        Q,zz=gira3(E,z*(.74 if len(MT)+len(ML)<=n and g>0 else 1),g)
        if g<0:# de frente: as mechas da direita abrem e emolduram o rosto, sem cobrir o olho
            u=min(1,-g/35);X=np.array([a_[0] for a_ in E]);Y=np.array([a_[1] for a_ in E]);Q[:,0]+=u*np.where((X>40)&(z>0),(84-Q[:,0]).clip(0)*np.clip((Y+246)/60,0,1),0)
        m=float(np.mean(zz[len(zz)//2:]))
        if (m>=0)==frente:
            if frente and n<len(MT)+len(ML):a=dict(a,c=C if n%2 else d)
            O.append((m if abs(g)>.05 else 0,n,E,z,Q,a))
    w0=p.w
    for m,n,E,z,Q,a in sorted(O,key=lambda o:(round(o[0]/30) if frente else o[0],o[1])):
        p.w=None;E2=[tuple(x) for x in Q];mecha(p,E2,a['w'],a['c'],a['sw'],a['l'],a['fi'],2.6 if a['rz']==.3 else 2.3,vento=v,fase=a['fa'],raiz=a['rz'],pontas=a['po'],cad=sim(p,a['k']))
    p.w=w0
NP=np.array([(76,-150),(80,-130),(92,-106),(98,-95),(92,-87),(81,-84),(74,-86)],float)
def nariz_perfil(p):
    if p.nariz is None:return
    N,Pl=p.nariz;w0=p.w;p.w=None;b=min(N[0][0],N[-1][0]);p.c.drawPath(caminho(curva(np.vstack([N,[[b-1,-92]],[[b-1,-140]]]),True)),skia.Paint(AntiAlias=True,Color=cor(Pl)));p.risco(N[:6],3,ponta=(.25,.2));p.risco([N[4]+[-9,1],N[4]+[-13,-5],N[4]+[-8,-9]],1.8,ponta=(.3,.3));p.w=w0
def orelha(p,F,x,y=-122,e=1.):
    p.forma([(x+12*e,y-14),(x-2*e,y-20),(x-13*e,y-10),(x-9*e,y+8),(x+1*e,y+20),(x+9*e,y+12)],F['pele'],2.6);p.risco([(x+7*e,y-9),(x-4*e,y-11),(x-5*e,y),(x+2*e,y+9)],1.7,a=190)
def lado_cabelo(p,F,v,f):
    """o lado da cabeca, atras do rosto"""
    if p.psi<37:return
    C,L=F['cab'],F['cab_l'];x=rampa(p.psi,{35:-100,60:-52,90:-8,125:44});w0=p.w;p.w=None
    if F['cabelo']=='longo':p.forma([(-60,-236),(x+22,-240),(x+8,-190),(x,-130),(x-2,-70),(x-14,-34),(-84,-26),(-100,-70),(-104,-150),(-92,-204)],mix(C,(20,10,8),.2),0)
    elif F['cabelo']=='curto':
        p.forma([(-60,-246),(-44,-226),(-58,-190),(-62,-150),(-60,-112),(-58,-78),(-68,-74),(-82,-100),(-92,-150),(-86,-212)],C,2.6)
        for j,(y,w) in enumerate(((-214,28),(-180,30),(-146,28),(-112,24))):
            for i in range(5):
                a=x-6-i*(24+4*(j<3));
                if a>-72-(y<-170)*8 and x>-62:mecha(p,[(a+12,y-14),(a-2,y+6),(a-20,y+26+6*((i+j)%2))],w,C,3,L if (i+j)%3==0 else None,3,2.2,vento=v*.5,fase=f+i)
        if x>-60:orelha(p,F,x+2)
    p.w=w0
def sim(p,k):return None if getattr(p,'sim',None) is None else p.sim[k]
def flex(p,k,P,y0,y1,q=1.):
    P=np.asarray(P,float).copy();s=sim(p,k)
    if s is None:return P
    u=np.clip((P[:,1]-y0)/(y1-y0),0,1);return P+np.c_[np.interp(u,np.linspace(0,1,7),s[:,0]),np.interp(u,np.linspace(0,1,7),s[:,1])]*q
def flexb(p,P):
    P=np.asarray(P,float).copy()
    if sim(p,'b0') is None:return P
    B=np.array([p.sim['b%d'%i] for i in range(5)]);X=np.array([-50,-18,14,46,74.]);u=np.clip((P[:,1]+50)/104,0,1);o=np.zeros_like(P)
    for a in(0,1):
        col=np.array([np.interp(u,np.linspace(0,1,7),B[i,:,a]) for i in range(5)]);o[:,a]=[np.interp(x,X,col[:,j]) for j,x in enumerate(P[:,0])]
    return P+o
def cabelo_tras(p,F,v,f):
    c=mix(F['cab'],(20,10,8),.42)
    if F['cabelo']=='curto':return
    if F['cabelo']=='veu':
        k=p.forma(flex(p,'v',[(-20,-240),(-86,-190),(-100,-100),(-92,-20),(-112,50),(-84,88),(-20,70),(40,60),(78,40),(84,-40),(86,-150),(60,-230)],-60,95),F['man_s'],3.2);p.dentro(k);[p.risco(flex(p,'v',E,-60,95),2.4,ponta=(.2,.2)) for E in([(-70,-150),(-74,-40),(-90,60)],[(-50,-60),(-54,10),(-60,80)],[(66,-60),(62,0),(66,50)])];p.fora();return
    if p.psi<34:p.forma([(40,-220),(86,-190),(98,-110),(94,-20),(98,40),(76,60),(36,40)],c,2.2)
    mechas_longas(p,F,v,f,False)
def olho(p,x,y,l,ab,olhar,F,lado):
    a_,b_=p.W([(x-l*.5,y),(x+l*.5,y)]);x,y=(a_+b_)/2;l=max(1,(b_[0]-a_[0]))*(1-suave(p.psi,44,64)*lado);w_=p.w;p.w=None
    try:_olho(p,x,y,l,ab,olhar,F,lado)
    finally:p.w=w_
def _olho(p,x,y,l,ab,olhar,F,lado):
    h=13.5*ab*min(1,.4+l/42);p.mancha(x,y+3,l*.78,15,F['pele_s'],120,5)
    if l<11:return
    if ab<.12:
        p.risco([(x-l*.55,y+2),(x,y+8),(x+l*.55,y+2)],3.4);[p.risco([(x+k*l*.4,y+5-abs(k)*2),(x+k*l*.55,y+10-abs(k)*2)],1.4) for k in(-1,-.3,.4,1)];return
    P=[(x-l*.56,y+1),(x-l*.2,y-h*.82),(x+l*.24,y-h*.78),(x+l*.56,y+2),(x+l*.2,y+h*.62),(x-l*.24,y+h*.6)]
    k=p.forma(P,(247,236,214),0);p.dentro(k);ix=x+olhar[0]*l*.2;iy=y+olhar[1]*5
    p.c.drawCircle(ix,iy,10.5,skia.Paint(AntiAlias=True,Color=cor((44,24,16))));p.c.drawCircle(ix,iy+1,8.6,skia.Paint(AntiAlias=True,Color=cor((118,70,34))));p.c.drawCircle(ix,iy+3.6,5.2,skia.Paint(AntiAlias=True,Color=cor((176,112,54),190)));p.c.drawCircle(ix,iy,4.6,skia.Paint(AntiAlias=True,Color=cor((18,10,8))))
    p.c.drawRect(skia.Rect.MakeLTRB(x-l,y-h-6,x+l,y-h*.35),skia.Paint(AntiAlias=True,Color=cor((90,50,36),95)));p.c.drawCircle(ix+3.6,iy-3.8,3.1,skia.Paint(AntiAlias=True,Color=cor((255,252,242))));p.c.drawCircle(ix-3.4,iy+4,1.5,skia.Paint(AntiAlias=True,Color=cor((255,236,200),190)));p.fora()
    p.risco(P[:4],4.2,ponta=(.12,.12));p.risco([P[3],P[4],P[5],P[0]],1.5,a=190,ponta=(.3,.3))
    p.risco([(x-l*.5,y-h*.75-4),(x,y-h-7),(x+l*.5,y-h*.7-3)],1.6,a=190,ponta=(.3,.3));p.risco([(x-l*.32,y+h+3),(x,y+h+6),(x+l*.36,y+h+2)],1.3,a=130,ponta=(.4,.4))
def cabeca(p,F,piscar=0,olhar=(.35,.1),vento=0,fase=0,boca=0,sorriso=.35,palp=1,sob_alt=0,sob_ang=0,larg=1,giro=0,lagrima=0):
    Pl,Ps=F['pele'],F['pele_s'];C,L=F['cab'],F['cab_l']
    # pescoco e orelha
    rosto=[(6,-232),(48,-222),(76,-186),(80,-152),(75,-132),(81,-108),(74,-66),(52,-26),(22,-10),(-18,-24),(-50,-60),(-66,-108),(-70,-160),(-46,-212)]
    if p.psi<35:u=1-p.psi/35;rosto=[(x+u*a,y) for (x,y),a in zip(rosto,(0,0,4,5,9,1,-8,-10,-22,-12,0,0,0,0))]
    kp=suave(p.psi,42,86);g_n=max(float(np.clip(-giro/.2,0,1)),1-p.psi/35 if p.psi<35 else 0);NA=np.array([(33,-146),(38,-126),(49,-102),(53,-93),(46,-86),(34,-86),(27,-89)],float)
    if kp>=.7:
        w0=p.w;R_=p.W(rosto);N_=p.W(NA)*(1-kp)+kp*NP;p.w=None;k=p.forma(np.vstack([R_[:4],N_[:6],R_[6:]]),Pl,3.2);p.w=w0
    else:k=p.forma(rosto,Pl,3.2)
    p.dentro(k)
    p.mancha(-60,-110,34,110,Ps,170,14);p.mancha(20,-214,70,20,Ps,120,8);p.mancha(27,-134,9,16,Ps,110,5);p.mancha(58,-104,17,9,(226,128,96),75,7);p.mancha(-14,-98,20,11,(226,128,96),85,8);p.mancha(64,-176,16,26,(255,232,190),110,9)
    p.c.drawPath(caminho(curva(p.W([(-80,-220),(-34,-214),(-50,-178),(-44,-140),(-50,-112),(-34,-86),(-30,-60),(-90,-50)]),True)),skia.Paint(AntiAlias=True,Color=cor(mix(Ps,(120,50,44),.3),120),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5)))
    p.mancha(-6,-146,26,9,Ps,95,6);p.mancha(54,-147,18,8,Ps,95,6);p.mancha(20,-26,44,12,Ps,150,8);p.mancha(30,-190,34,20,(255,236,204),85,12);p.mancha(-12,-92,17,9,(255,226,190),70,7);p.mancha(28,-46,16,5,Ps,120,4)
    p.hachura((-58,-184),(-52,-96),13,12,6,1.2,95);p.hachura((-30,-205),(40,-212),10,5,15,1.1,110);p.fora()
    # olhos
    ab=(1-piscar)*palp*(.84 if F['barba'] else .95);olho(p,-6,-126,42,ab,olhar,F,0);olho(p,52,-128,32,ab,olhar,F,1)
    # nariz
    g=float(np.clip(-giro/.2,0,1));n=np.array([(33,-146),(38,-126),(49,-102),(53,-93),(46,-86),(34,-86),(27,-89)])*(1-g)+np.array([(31,-140),(32,-122),(36,-106),(41,-94),(36,-87),(29,-85),(23,-87)])*g
    g=max(g,1-p.psi/35 if p.psi<35 else 0);n=np.array([(33,-146),(38,-126),(49,-102),(53,-93),(46,-86),(34,-86),(27,-89)])*(1-g)+np.array([(31,-140),(32,-122),(36,-106),(41,-94),(36,-87),(29,-85),(23,-87)])*g;kp=suave(p.psi,42,86);p.nariz=None
    if kp>0:
        N=p.W(n)*(1-kp)+kp*NP;w0=p.w;p.w=None
        if kp<.7:p.risco(N[1 if p.psi>38 else 0:6],2.8,ponta=(.5,.25))
        p.mancha(N[3][0]-15,N[3][1]-4,7,12,Ps,110,4);p.risco([N[4]+[-8,1],N[4]+[-12,-5],N[4]+[-7,-9]],1.8,ponta=(.3,.3));p.w=w0
    else:p.mancha(31,-98,8,13,Ps,120,4);p.risco(n[1:6],2.8,ponta=(.5,.25));p.risco([(22-6*g,-96),(17-3*g,-89),(24-3*g,-85)],1.8,ponta=(.3,.3));p.risco([(43,-87),(39,-85),(35,-87)],2.6)
    if kp<.4:p.hachura((25,-116),(31,-96),5,6,3,1,110)
    # barba
    B_=F['barba']
    if B_:
        b=[(-70,-122),(-58,-92),(-34,-73),(-10,-72),(6,-82),(26,-83),(42,-81),(58,-80),(70,-72),(78,-88),(82,-62)]
        cima=curva(b,n=7);base=curva([(82,-62),(75,-34),(62,-8-14*(1-B_)),(44,14-26*(1-B_)),(24,24-32*(1-B_)),(0,16-32*(1-B_)),(-24,0-20*(1-B_)),(-48,-28-8*(1-B_)),(-66,-70),(-70,-122)],n=6);m=len(base);e=[]
        for i in range(0,m-4,4):
            A,B=base[i],base[i+4];u=i/m;q=(A+B)/2;alvo=np.array([20.,62.]);d=(alvo-q);d=d/np.linalg.norm(d);d=d*.45+np.array([(q[0]-20)/110,.75]);z=B_*(9+17*math.sin(math.pi*min(1,u*1.12))**1.5)*(1+.35*((i//4)%2));tip=q+d*z+np.array([3*math.sin(i*2.1+fase*1.4)+vento*.2,0]);e+=[A,A*.45+tip*.55+np.array([2.5,0]),tip,B*.6+tip*.4+np.array([1.5,-2])]
        k=p.forma(p.W(flexb(p,np.vstack([cima,e]))),C,3,suave=False);p.dentro(k);p.mancha(-50,-34,30,60,(22,12,9),190,11);p.mancha(54,-36,20,38,L,130,10)
        for i in range(58):
            t=p.r.uniform(0,1);y=p.r.uniform(-74,14);x0=-52+t*122;x1=x0+(26-x0)*.32;y1=y+p.r.uniform(18,32);p.risco(flexb(p,[(x0,y),((x0*.6+x1*.4)+3,y+11),(x1,y1)]),p.r.uniform(1,2),mix(C,(14,6,4),.7) if i%3 else mix(C,L,.85),225,(.2,.6),n=5)
        p.fora()
    # bigode e boca
    s=sorriso*5;o=boca*20;q=lambda P:[(30+(x-30)*larg,y) for x,y in P]
    p.forma(q([(6,-60-s),(18,-60),(31,-58.5),(44,-60),(54,-61-s),(45,-50+o),(30,-46+o),(15,-50+o)]),(176,92,76),0)
    if o>1.2:
        k=p.forma(q([(9,-60-s*.9),(20,-58),(31,-57),(42,-58),(52,-61-s*.9),(43,-53+o),(30,-50+o),(17,-53+o)]),(54,16,18),2);p.dentro(k);p.mancha(30,-46+o,14,7,(196,86,80),255,2);p.forma(p.W(q([(4,-70),(58,-70),(49,-56-s*.5+min(o*.25,4)),(31,-53.5+min(o*.25,4)),(12,-56-s*.5+min(o*.25,4))])),(244,234,212),1,suave=False);p.fora()
    else:p.risco(q([(5,-60-s),(19,-57),(30,-55.5),(41,-57),(55,-61-s)]),2.6,ponta=(.2,.2))
    p.risco(q([(20,-43+o),(29,-41+o),(38,-43+o)]),1.6,mix(C,(14,6,4),.6) if B_ else mix(Ps,(60,30,24),.4))
    if lagrima:
        for x,y in((-8,-104),(58,-106)):yy=y+lagrima*26;p.forma([(x,yy-9),(x+4,yy),(x,yy+5),(x-4,yy)],(176,214,226),1.5)
    for E,w in () if not B_ else (([(32,-80),(12,-76),(-4,-64),(-16,-48)],17),([(36,-80),(50,-76),(60,-64),(66,-50)],15),([(31,-78),(18,-70),(6,-60)],12),([(37,-78),(48,-70),(54,-61)],11)):mecha(p,E,w,C,0,L,2,2)
    # sobrancelhas serenas (pontas de dentro levemente erguidas)
    e=.62 if F['cabelo']=='veu' else 1;A=sob_ang*9;H=-sob_alt*11
    for E,w in(([(17,-153+H-A),(2,-159+H-A*.4),(-18,-158+H+A*.4),(-34,-146+H+A)],11*e),([(40,-154+H-A),(54,-161+H-A*.4),(68,-156+H+A*.4),(76,-146+H+A)],9.5*e)):mecha(p,E,w,mix(C,(20,10,8),.35),0,None,2,1.8)
    if sob_ang<-.4:p.risco([(25,-160),(23,-150),(26,-142)],2,a=200);p.risco([(33,-160),(35,-150),(33,-143)],2,a=200)
    if sob_alt>.5:[p.risco([(-14,-178-j*9),(20,-184-j*9),(52,-180-j*9)],1.5,a=130,ponta=(.3,.3)) for j in(0,1)]
    p.risco([(24,-152),(26,-144)],1.3,a=110)
def cabelo_frente(p,F,v,f):
    C,L=F['cab'],F['cab_l']
    w9=p.w
    if F['cabelo']=='curto':
        lado_cabelo(p,F,v,f);p.w=mapa('topo',p.psi);k=p.forma([(74,-196),(66,-206),(40,-204),(10,-200),(-20,-192),(-40,-168),(-50,-134),(-58,-112),(-74,-108),(-88,-150),(-84,-200),(-56,-240),(-10,-258),(40,-254),(76,-230)],C,3)
        for i,(E,w) in enumerate([([(-60,-150),(-86,-130),(-98,-100)],26),([(-60,-180),(-94,-164),(-112,-140)],28),([(-50,-205),(-90,-206),(-116,-190)],28),([(-40,-222),(-72,-244),(-104,-240)],28),([(-20,-235),(-44,-268),(-76,-276)],28),([(0,-236),(-8,-276),(-36,-292)],28),([(20,-236),(24,-278),(2,-298)],27),([(40,-232),(58,-268),(44,-290)],25),([(58,-222),(86,-246),(86,-268)],22),([(66,-212),(92,-216),(104,-232)],17),([(20,-240),(0,-214),(-30,-184)],24),([(30,-242),(36,-214),(20,-188)],22),([(50,-236),(62,-212),(56,-190)],19),([(-10,-236),(-40,-200),(-56,-150)],24)]):E=[E[0],((E[0][0]*.45+E[1][0]*.55),(E[0][1]*.45+E[1][1]*.55)),(E[1][0]*.82+E[2][0]*.18-7,E[1][1]*.85+E[2][1]*.15+3)];p.w=cabelo3(1,(p.psi-35)*.8);mecha(p,E,w,C,4,L if i%2 else None,3,2.4,vento=v*.6,fase=f+i)
        p.w=w9;return
    if F['cabelo']=='veu':
        p.w=mapa('veu',p.psi);mecha(p,[(20,-226),(-20,-204),(-46,-160),(-54,-110)],26,C,2,L,3,2.4);p.psi<70 and mecha(p,[(24,-226),(56,-212),(74,-180),(76,-150)],20,C,2,L,3,2.4)
        kq=suave(p.psi,52,84);k=p.forma(flex(p,'w',[(x+(72-x)*kq,y+(-226-y)*kq) if x>70 and -200<=y<=-60 else (x,y) for x,y in filter(lambda P:kq<.97 or not(P[0]>70 and -200<=P[1]<=-60), [(24,-222),(-10,-212),(-42,-176),(-56,-120),(-56,-60),(-44,-12),(-10,14),(30,20),(60,4),(76,14),(62,40),(20,54),(-40,48),(-88,20),(-100,-50),(-104,-140),(-84,-214),(-36,-258),(24,-268),(74,-240),(94,-190),(92,-110),(86,-60),(78,-90),(82,-150),(72,-200)])],-30,90,.55),F['manto'],3.4,sombra=(F['man_s'],(30,-160),(-100,-60)));p.dentro(k)
        for E in([(0,-250),(-52,-206),(-74,-130),(-70,-40),(-30,20)],[(-20,-256),(-76,-200),(-90,-110),(-86,-20),(-50,34)],[(40,-254),(78,-214),(86,-140)] if kq<.2 else [(20,-256),(30,-250),(40,-246)],[(-50,-20),(0,28),(50,20)],[(-64,0),(-10,40),(40,38)]):p.risco(E,2.3,ponta=(.2,.3))
        p.hachura((-92,-170),(-90,-30),22,16,8,1.2,150);p.hachura((-30,-240),(40,-252),9,-4,13,1.1,130);p.fora();p.w=w9;return
    lado_cabelo(p,F,v,f);p.w=mapa('topo',p.psi)
    topo=[(22,-226),(38,-246),(20,-262),(-22,-262),(-62,-240),(-88,-196),(-94,-140),(-84,-110),(-68,-130),(-60,-176),(-30,-210)]
    p.forma(topo,C,3.2);d=mix(C,(20,10,8),.25)
    mechas_longas(p,F,v,f,True)
    p.risco([(30,-262),(25,-248),(22,-226)],3.4,ponta=(.3,.1))
    for E in([(-20,-258),(-52,-262),(-78,-240)],[(8,-262),(-10,-274),(-34,-272)],[(40,-250),(66,-250),(88,-226)]):p.risco(E,2,ponta=(.1,.7))
    p.w=w9
