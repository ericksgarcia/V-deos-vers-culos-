# Base unica dos personagens: um corpo articulado; a "ficha" troca pele, cabelo, barba, roupa e objeto
import numpy as np,skia,math
from tinta import *
from volta import *
from acessorios import *
from feicoes import *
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
def orelha_perto(p,F):
    """orelha do lado da camera, sempre por cima do cabelo: costura o rosto, a costeleta e a nuca"""
    k=1-suave(uf(p),.4,.85)
    if k<=.12:return
    w0=p.w;x,y=p.W([(-63-7*(1-k),-122)])[0];p.w=None;orelha(p,F,x,y,(.35+.65*k)*1.12);p.w=w0
def lado_cabelo(p,F,v,f):
    """o lado da cabeca, atras do rosto"""
    if p.psi<37:return
    C,L=F['cab'],F['cab_l'];x=rampa(p.psi,{35:-100,60:-52,90:-8,125:44});w0=p.w;p.w=None
    if F['cabelo']=='longo':p.forma([(-60,-236),(x+22,-240),(x+8,-190),(x,-130),(x-2,-70),(x-14,-34),(-84,-26),(-100,-70),(-104,-150),(-92,-204)],mix(C,(20,10,8),.2),0)
    elif F['cabelo']=='curto':
        p.forma([(-60,-246),(-44,-226),(-58,-190),(-62,-150),(-60,-112),(-58,-84),(-66,-78),(-78,-92),(-90,-150),(-86,-212)],C,2.6)
        for j,(y,w) in enumerate(((-214,28),(-180,30),(-146,28),(-112,24))):
            for i in range(5):
                a=x-6-i*(24+4*(j<3));
                if a>-72-(y<-170)*8 and x>-62:tufo(p,F,[(a+12,y-14),(a-2,y+6),(a-20,y+26+6*((i+j)%2))],w,C,3,L if (i+j)%3==0 else None,3,2.2,vento=v*.5,fase=f+i)
    p.w=w0
def sim(p,k):return None if getattr(p,'sim',None) is None else p.sim[k]
def flex(p,k,P,y0,y1,q=1.):
    P=np.asarray(P,float).copy();s=sim(p,k)
    if s is None:return P
    u=np.clip((P[:,1]-y0)/(y1-y0),0,1);return P+np.c_[np.interp(u,np.linspace(0,1,7),s[:,0]),np.interp(u,np.linspace(0,1,7),s[:,1])]*q
def flexb(p,P,cx=None):
    P=barba_forma(np.asarray(P,float).copy(),getattr(p,'barba_f',None),cx or getattr(p,'bx',24.))
    if sim(p,'b0') is None:return P
    B=np.array([p.sim['b%d'%i] for i in range(5)]);X=np.array([-50,-18,14,46,74.]);u=np.clip((P[:,1]+50)/104,0,1);o=np.zeros_like(P)
    for a in(0,1):
        col=np.array([np.interp(u,np.linspace(0,1,7),B[i,:,a]) for i in range(5)]);o[:,a]=[np.interp(x,X,col[:,j]) for j,x in enumerate(P[:,0])]
    return P+o
def cabelo_tras(p,F,v,f):
    c=mix(F['cab'],(20,10,8),.42)
    if F['cabelo'] in('curto','calvo'):
        u=uf(p)
        if u>.02:
            for s_ in(-1,1):
                k=(1-u)*26*(1 if s_>0 else .0);p.forma([(s_*(60-k),-200),(s_*(94-k),-196),(s_*(97-k),-150),(s_*(88-k),-104),(s_*(66-k),-98)],mix(F['cab'],(20,10,8),.2),2.6)
                if s_>0 or u>.5:P=[(72,-138),(84,-143),(91,-130),(88,-112),(78,-99),(70,-104)];p.forma([(s_*(x-k),y) for x,y in P],F['pele'],2.4);p.risco([(s_*(x-k),y) for x,y in((78,-134),(86,-130),(83,-118),(78,-112))],1.5,a=190)
                if s_>0 and F['cabelo']=='curto' and F.get('chapeu') not in COBRE:
                    for E_,w_ in(([(60,-150),(86,-138),(98,-112)],26),([(60,-180),(92,-168),(108,-144)],28),([(56,-205),(90,-206),(112,-188)],28),([(46,-222),(76,-240),(102,-232)],28)):tufo(p,F,[(x-k,y) for x,y in E_],w_,F['cab'],3,F['cab_l'],3,2.2,vento=0,fase=0 if w_<27 else 1.3)
        return
    if F['cabelo'] in('veu','lenco'):
        k=p.forma(flex(p,'v',[(-20,-240),(-86,-190),(-100,-100),(-92,-20),(-112,50),(-84,88),(-20,70),(40,60),(78,40),(84,-40),(86,-150),(60,-230)],-60,95),F['man_s'],3.2);p.dentro(k);[p.risco(flex(p,'v',E,-60,95),2.4,ponta=(.2,.2)) for E in([(-70,-150),(-74,-40),(-90,60)],[(-50,-60),(-54,10),(-60,80)],[(66,-60),(62,0),(66,50)])];p.fora();return
    if p.psi<34:p.forma([(40,-220),(86,-190),(98,-110),(94,-20),(98,40),(76,60),(36,40)],c,2.2)
    mechas_longas(p,F,v,f,False)
def olho(p,x,y,l,ab,olhar,F,lado):
    u=uf(p);s_=-1 if lado==0 else 1;a_,b_=chave(p,[(x-l*.5,y),(x+l*.5,y)],[(s_*31-23,-126),(s_*31+23,-126)]);x,y=(a_+b_)/2;l=max(1,(b_[0]-a_[0]))*(1-suave(p.psi,38,54)*lado);w_=p.w;p.w=None;x,y=ponto(x,y);inc=F.get('olho_i',0)*(1 if lado==0 else -1)
    with sem_molde():
        p.c.save();p.c.rotate(inc,x,y);_olho(p,x,y,l*F.get('olho_l',1.),ab,olhar,F,lado);p.c.restore()
    p.w=w_
COBRE=('turbante','elmo','mitra')
def uf(p):return min(1.,max(0.,1-p.psi/35))# 1 = de frente, 0 = tres-quartos em diante
def chave(p,A,B):
    """desenho-chave: A = tres-quartos, B = de frente (simetrico, centro em x=0). Devolve os pontos ja na tela"""
    u=uf(p);A=p.W(A)
    if u<=0:return A
    g=getattr(p,'g',None);B=np.asarray(B,float);return A*(1-u)+(g(B) if g else B)*u
def em(p,cx):
    """para pecas pequenas (boca, nariz): de frente so desloca para o centro, sem entortar"""
    w,u,g=p.w,uf(p),getattr(p,'g',None)
    if u<=0:return w
    def f(P):P=np.asarray(P,float);A=w(P) if w else P;B=P-[cx,0];return A*(1-u)+(g(B) if g else B)*u
    return f
def espelha(P):return [(-x,y) for x,y in P]
class livre:
    """with livre(p): os pontos ja estao na tela"""
    def __init__(s,p,w=None):s.p,s.n=p,w
    def __enter__(s):s.v=s.p.w;s.p.w=s.n
    def __exit__(s,*a):s.p.w=s.v
def fem(F):return F.get('fem',F['cabelo']=='veu')
def _olho(p,x,y,l,ab,olhar,F,lado):
    """olho grande e vivo: iris oval com brilho, palpebra grossa, sorriso que sobe a palpebra de baixo"""
    f=fem(F);riso=getattr(p,'riso',0.);Ps=F['pele_s'];ln=mix(Ps,(50,24,20),.6);o=-1 if lado==0 else 1;h=17.5*ab*min(1,.4+l/48)*F.get('olho_e',1.);p.mancha(x,y+1,l*.74,18,Ps,115,6)
    if l<11:return
    X=lambda u:x+o*u*l
    if ab<.12:
        c=-1 if riso>.5 else 1;p.risco([(X(-.52),y+5),(X(-.2),y+5+6*c),(X(.18),y+5+6*c),(X(.56),y+2)],4.6,ponta=(.3,.08))
        for u,d in ((.56,(9,-2)),(.42,(8,4)),(.26,(5,6))) if f else ():p.risco([(X(u),y+4+(3.5*c if u<.5 else -2)),(X(u)+o*d[0]*.6,y+5+d[1]*.4+(3.5*c if u<.5 else -2)),(X(u)+o*d[0],y+3+d[1]+(3.5*c if u<.5 else -2))],2,ponta=(0,.8))
        p.risco([(X(-.4),y-7),(X(0),y-10),(X(.5),y-7)],1.6,ln,130,(.3,.3));return
    b=.66*(1-.5*riso);P=[(X(-.54),y+4),(X(-.26),y-h*.74),(X(.08),y-h),(X(.38),y-h*.72),(X(.58),y-1.5),(X(.3),y+h*b*.95),(X(-.18),y+h*b)]
    k=p.forma(P,(250,243,228),0);p.dentro(k);e=F.get('olho_e',1.);ix=x+olhar[0]*l*.2;iy=y-h*.06+olhar[1]*5;rx=min(12.6,l*.31)*e;ry=13.6*e;C=F.get('olho',(122,72,34));pt=lambda c,a=255:skia.Paint(AntiAlias=True,Color=cor(c,a));el=lambda x_,y_,a_,b_,q:p.c.drawOval(skia.Rect.MakeLTRB(x_-a_,y_-b_,x_+a_,y_+b_),q)
    p.mancha(X(-.5),y,6,9,(214,150,130),120,3);el(ix,iy,rx,ry,pt(mix(C,(16,8,8),.78)));el(ix,iy+.8,rx-1.9,ry-2,pt(C));el(ix,iy+5,rx-3.6,ry-6.6,pt(mix(C,(255,214,140),.5),215));el(ix,iy+.2,rx*.46,ry*.48,pt((14,8,8)))
    p.risco([(a,b_+5) for a,b_ in P[:5]],8,(84,48,44),105,(.1,.1));el(ix+4,iy-5.4,3.9,4.5,pt((255,255,250)));el(ix-4.4,iy+5.6,1.9,2.2,pt((255,244,220),220));p.fora()
    p.risco(P[:5],5.4 if f else 4.7,ponta=(.32,.06));p.risco([P[4],P[5],P[6]],1.6,ln,200,(.15,.7))
    for u,d in (((.58,(10,-6)),(.47,(8,-8.5))) if f else ()):v_=np.interp(u,[.34,.47,.58],[-h*.78,-h*.45,-1.5]);p.risco([(X(u),y+v_),(X(u)+o*d[0]*.6,y+v_+d[1]*.4),(X(u)+o*d[0],y+v_+d[1])],3,ponta=(0,.85))
    p.risco([(X(-.36),y-h*.85-4),(X(.05),y-h-7),(X(.5),y-h*.6-6)],1.8,ln,190,(.35,.3))
    if riso>.25 or F.get('idade',0)>.3 or not f:p.risco([(X(-.3),y+h*b+6),(X(.05),y+h*b+8),(X(.4),y+h*b+4)],1.4,ln,int(60+90*max(riso,F.get('idade',0))),(.4,.4))
def lagrimas(p,L,pts):
    for x,y in pts:
        a=y+4;b=y+10+L*46;p.risco([(x,a),(x-1.5,(a+b)/2),(x,b)],4.6,(196,226,240),170,(.2,0));p.forma([(x,b-7),(x+4.4,b+2),(x,b+7),(x-4.4,b+2)],(206,234,246),1.3,contorno=(84,112,134));p.c.drawCircle(*map(float,p.W([(x+1.2,b+1)])[0]),1.5,skia.Paint(AntiAlias=True,Color=cor((255,255,255))))
def boca_frente(p,F,o,s,larg):
    """labios com volume; aberta mostra dentes curvos e lingua"""
    B_=F['barba'];f=fem(F);q=lambda P:[(31+(x-31)*larg*(.9 if f else 1),y) for x,y in P];lb=F.get('labio',(188,86,80) if f else mix((172,92,78),F['pele_s'],.35));cl=mix(lb,(255,196,176),.3);t=min(o*.22,3.5)
    if o>1.2:
        S_=min(s,3.6);D=lambda e:q([(31-24-e,-61.5-S_-e*.3),(31-13,-61.4-S_*.35-e),(31,-60.4-S_*.1-e),(31+13,-61.4-S_*.35-e),(31+24+e,-62-S_-e*.3),(31+20+e*.8,-57-S_*.3+o*.5),(31+11,-52+o*.9+e*.7),(31,-50+o+e),(31-11,-52+o*.9+e*.7),(31-20-e*.8,-57-S_*.3+o*.5)])
        p.forma(D(3.4 if f else 2),cl if f else lb,1.7,contorno=mix(lb,(40,14,14),.6));k=p.forma(D(0),(66,18,22),1.8);p.dentro(k)
        p.mancha(31,-47+o,15,8,(212,100,92),255,2);p.forma(q([(2,-80),(60,-80),(57,-60-S_),(45,-57+t-S_*.4),(31,-55.6+t),(17,-57+t-S_*.4),(5,-60-S_)]),(252,246,230),0);p.fora()
    elif f:
        p.forma(q([(11,-60-s),(20,-58.4),(31,-57.4),(42,-58.4),(51,-60-s),(43,-51),(31,-48.4),(19,-51)]),cl,0);p.forma(q([(8,-60.5-s),(18,-64),(27,-65.6),(31,-64.2),(35,-65.6),(44,-64),(54,-60.5-s),(43,-58.6),(31,-57.4),(19,-58.6)]),lb,0)
        p.mancha(33,-52.5,6,1.7,(255,226,210),150,1.4);p.risco(q([(6,-61-s*1.2),(18,-58.6),(27,-57.8),(31,-57),(35,-57.8),(44,-58.6),(56,-61-s*1.2)]),2.4,mix(lb,(24,8,8),.85),ponta=(.25,.25))
    else:
        p.forma(q([(12,-59-s),(31,-56.5),(50,-59-s),(42,-52),(31,-50),(20,-52)]),mix(cl,F['pele_s'],.25),0);p.risco(q([(5,-62-s*1.5),(17,-58.4),(31,-56.4),(45,-58.4),(57,-62-s*1.5)]),2.8,mix(lb,(24,8,8),.85),ponta=(.25,.25))
    if not B_:p.mancha(31,-41+o,13,3.4,F['pele_s'],150,3);p.risco(q([(24,-41+o),(31,-39.6+o),(38,-41+o)]),1.4,mix(F['pele_s'],(60,30,24),.4),160,(.4,.4))
def tufos(p,F,base,foco,f,v,Bw):
    """mechas onduladas por cima da massa da barba"""
    C,L=F.get('barba_c',F['cab']),F.get('barba_l',F['cab_l']);d=mix(C,(20,10,8),.22);n=len(base);I=[int(x) for x in np.linspace(3,n-6,15)];I=sorted(I,key=lambda i:-abs(i/n-.5))
    for g,i in enumerate(I):
        b=base[i];u=i/n;c=math.sin(math.pi*min(1,max(0,u)));tip=b+np.array([(b[0]-foco[0])*.07+3*math.sin(i*1.7+f),4+13*c*min(1.3,Bw)]);a=foco+(b-foco)*np.array([.74,.30+.1*(g%3)]);m=(a*.45+tip*.55)+np.array([(5 if g%2 else -5),0]);mecha(p,flexb(p,[a,(a*.72+tip*.28)+np.array([(-4 if g%2 else 4),0]),m,tip]),15+9*c,C if g%2 else d,0,L if g%3!=1 else None,2,2.,raiz=.2,ponta=1.6)
def cabeca(p,F,piscar=0,olhar=(.35,.1),vento=0,fase=0,boca=0,sorriso=.35,palp=1,sob_alt=0,sob_ang=0,larg=1,giro=0,lagrima=0):
    Pl,Ps=F['pele'],F['pele_s'];C,L=F['cab'],F['cab_l'];f=fem(F);calvo=F['cabelo']=='calvo';id_=F.get('idade',0);p.riso=float(np.clip((sorriso-.5)*1.5,0,1));mdS=mix(Ps,(120,50,54),.3)
    p.barba_f=F.get('barba_f');p.bx=24.;rala=F.get('barba_e')=='rala'
    rosto=[(6,-232),(48,-222),(76,-186),(80,-152),(75,-132),(81,-108),(74,-66),(52,-26),(22,-10),(-18,-24),(-50,-60),(-66,-108),(-70,-160),(-46,-212)]
    if f or F.get('jovem'):rosto=[(6,-232),(48,-222),(76,-186),(80,-152),(76,-132),(81,-108),(71,-66),(49,-30),(25,-17),(-6,-25),(-42,-58),(-63,-106),(-70,-160),(-46,-212)]
    if calvo:rosto[0]=(4,-258);rosto[1]=(50,-244);rosto[2]=(80,-200);rosto[13]=(-52,-248);rosto[12]=(-90,-196);rosto.insert(12,(-86,-146))
    jw=(61,36,-17,-32,-66) if f or F.get('jovem') else (66,42,-9,-27,-62);D=[(42,-222),(68,-190),(75,-156),(75,-134),(72,-106),(jw[0],jw[4]),(jw[1],jw[3])]
    if calvo:D=[(50,-246),(86,-200),(83,-152),(76,-134),(73,-106),(jw[0],jw[4]),(jw[1],jw[3])];RF=[(0,-259)]+D+[(0,jw[2])]+espelha([D[6],D[5],D[4],D[2],D[1],D[0]])
    else:RF=[(0,-233)]+D+[(0,jw[2])]+espelha([D[6],D[5],D[4],D[2],D[0]])
    RT=chave(p,rosto,RF);p.rosto=RT
    kp=suave(p.psi,42,86);N0=np.array([(37,-140),(41,-124),(50,-103),(54,-94),(47,-86),(35,-85),(28,-89)],float);N1=np.array([(36,-136),(37,-120),(40,-104),(43,-95),(38,-86.5),(31,-85),(23,-88)],float)
    g=max(float(np.clip(-giro/.2,0,1)),1-p.psi/35 if p.psi<35 else 0);n=N0*(1-g)+N1*g;nt,nl=F.get('nariz',(1.,1.));n=np.array([34.,-128])+(n-[34.,-128])*[nl,nt]
    if kp>=.7:
        w0=p.w;R_=p.W(rosto);N_=p.W(N0)*(1-kp)+kp*NP;p.w=None;k=p.forma(np.vstack([R_[:4],N_[:6],R_[6:]]),Pl,3.2);p.w=w0
    else:
        with livre(p):k=p.forma(RT,Pl,3.2)
    p.dentro(k);w_m=p.w;w31=em(p,31)
    # volume suave e sombra recortada (cel)
    p.mancha(-58,-110,32,110,Ps,150,14);p.mancha(28,-136,9,16,Ps,95,6);p.mancha(30,-190,38,22,(255,238,208),100,12);p.mancha(20,-22,46,12,Ps,150,8);bc=(232,112,100) if f else (226,128,96)
    
    (xa,ya),(xb,yb)=chave(p,[(-20,-94),(63,-98)],[(-46,-94),(46,-94)]);u_=uf(p)
    with livre(p):p.mancha(xa,ya,20-3*u_,12,bc,105 if f else 80,8);p.mancha(xb,yb,13+4*u_,10+2*u_,bc,95 if f else 70,7)
    sm=lambda P,a,bl:p.c.drawPath(caminho(curva(p.W(P),True)),skia.Paint(AntiAlias=True,Color=cor(mdS,a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl)))
    if not p.malha:
        sm([(-90,-214),(-38,-212),(-54,-176),(-50,-140),(-56,-112),(-42,-82),(-26,-52),(4,-28),(10,-6),(-90,-10)],115,2.2)
        if not calvo:sm([(-90,-250),(100,-250),(92,-150),(76,-168),(62,-194),(30,-206),(-4,-198),(-32,-172),(-46,-128),(-90,-110)],105,2.6)
        p.w=w31;sm([(30,-92),(40,-84),(52,-88),(48,-79),(36,-77),(27,-83)],110,2)
    p.w=w31;p.mancha(48,-101,3.6,5,(255,246,226),150,2);p.w=w_m;p.hachura((-60,-170),(-54,-104),8,10,5,1.1,70);p.fora()
    ab=(1-piscar)*palp*(.86 if F['barba'] else .97);olho(p,-9,-125,50,ab,olhar,F,0);olho(p,55,-127,38,ab,olhar,F,1)
    # nariz: so a ponta, a asa e um toque do dorso, sem cortar o olho
    p.nariz=None;p.w=w31;w0=p.w;N=n
    if kp>0:N=p.W(n)*(1-kp)+kp*NP;p.w=None
    if kp<.7:p.risco(N[2:6],2.9 if not f else 2.5,ponta=(.6,.3))
    a_=N[4];e_=nl*(1. if kp<=0 else 1);p.risco([a_+[-13*e_,-1],a_+[-19*e_,-6*nt],a_+[-15*e_,-12*nt]],2,ponta=(.25,.5));p.risco([a_+[-9*e_,1],a_+[-5*e_,2.6],a_+[-1,1]],2.6,(70,26,24),ponta=(.3,.3))
    if F.get('dorso') and kp<.7:p.risco([N[0]+[-7*g-2,2],N[1]+[1-4*g,-2],N[2]+[1-1*g,1],N[3]],1.9,mix(Ps,(60,28,24),.5),215,(.6,.1))
    if nl>1.1:p.mancha(*((a_+[-8,-6]) if p.w is None else (a_+[-8,-6])),11,7,Ps,90,4)
    p.w=w_m
    if not f and .1<p.psi/35 and kp<.5:p.risco([(24,-150),(27,-140)],1.4,a=100)
    if id_:
        for E in([(-34,-104),(-24,-98),(-10,-98)],[(4,-92),(-6,-80),(-8,-70)],[(-40,-128),(-50,-124),(-56,-116)],[(-40,-124),(-49,-117),(-52,-110)]):p.risco(E,1.7,mix(Ps,(60,28,24),.5),int(210*id_),(.3,.5))
        for j in range(2):p.risco([(-16,-184-j*10),(18,-189-j*10),(50,-185-j*10)],1.6,mix(Ps,(60,28,24),.5),int(170*id_),(.3,.3))
    B_=0 if rala else F['barba'];s=sorriso*(5 if sorriso>0 else 11);o=boca*21;larg=larg*F.get('boca_l',1.);BC,BL=F.get('barba_c',C),F.get('barba_l',L)
    if rala and not p.malha:# barba por fazer: sombra e pontinhos no maxilar
        z=curva([(-70,-118),(-52,-84),(-26,-72),(4,-84),(30,-86),(58,-82),(74,-92),(82,-80),(74,-30),(24,6),(-40,-20),(-70,-70)],True);p.dentro(k)
        p.c.drawPath(caminho(p.W(z)),skia.Paint(AntiAlias=True,Color=cor(mix(BC,Ps,.35),120),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,6)))
        for i in range(150):
            a=p.r.uniform(0,6.283);ra=p.r.uniform(.45,1.);x0=8+72*ra*math.cos(a);y0=-52+46*ra*math.sin(a)
            if y0>-88+abs(x0-31)*.05 and not(4<x0<58 and -72<y0<-46):p.risco([(x0,y0),(x0+(x0-20)*.03,y0+4.5)],1.5,BC,150,(.1,.6),n=3)
        p.fora()
    if B_:
        cima=curva([(-70,-122),(-58,-92),(-34,-73),(-10,-72),(6,-82),(26,-83),(42,-81),(58,-80),(70,-72),(78,-88),(82,-62)],n=7);q=1-B_;base=curva([(82,-62),(76,-34),(63,-6-14*q),(46,14-30*q),(24,24-36*q),(0,16-36*q),(-24,-2-20*q),(-48,-30-8*q),(-66,-70),(-70,-122)],n=6)
        uu=uf(p);w_b=p.w
        if uu:
            xs=lambda P:np.c_[np.interp(P[:,0],[-70,-24,24,58,82],[-73,-44,0,44,75]),P[:,1]];cimaF=curva([(-74,-122),(-62,-90),(-40,-76),(-18,-78),(-6,-83),(0,-83),(6,-83),(18,-78),(40,-76),(62,-90),(75,-122)],n=7);cd=curva([(75,-122),(72,-64),(56,-22-6*q),(36,10-24*q),(14,23-34*q),(-14,23-34*q),(-36,10-24*q),(-56,-22-6*q),(-72,-64),(-74,-122)],n=6);W_=p.w;g_b=p.g
            def fb(P):P=np.asarray(P,float);return W_(P)*(1-uu)+g_b(xs(P))*uu
            massa=chave(p,flexb(p,np.vstack([cima,base])),flexb(p,np.vstack([cimaF,cd]),.001));p.w=fb
        else:massa=p.W(flexb(p,np.vstack([cima,base])))
        k=p.forma(massa,mix(BC,(20,10,8),.12),3,suave=False);tufos(p,F,base,np.array([26.,-70.]),fase*1.4,vento,B_);p.dentro(k);p.mancha(-52,-50,26,60,(22,12,9),120,12);p.fora()
        p.dentro(k)
        for i in range(26):x0=p.r.uniform(-48,70);y=p.r.uniform(-78,-40);p.risco(flexb(p,[(x0,y),(x0*.95+2,y+10),(x0*.86+5,y+22)]),p.r.uniform(1,1.8),mix(BC,(14,6,4),.7) if i%3 else mix(BC,BL,.6),210,(.2,.6),n=5)
        p.fora();p.w=w_b
    p.w=w31;boca_frente(p,F,o,s,larg);p.w=w_m
    if lagrima:
        P_=chave(p,[(-16,-108),(60,-110)],[(-38,-108),(38,-108)])
        with livre(p):lagrimas(p,lagrima,[tuple(a) for a in P_])
    BG=[([(32,-82),(12,-79),(-5,-68),(-18,-50)],[(1,-82),(-17,-79),(-31,-69),(-42,-51)],17),([(36,-82),(50,-78),(61,-67),(68,-51)],[(-1,-82),(17,-79),(31,-69),(42,-51)],15),([(31,-79),(18,-72),(5,-61)],[(-1,-79),(-13,-72),(-23,-61)],11),([(37,-79),(48,-72),(55,-62)],[(1,-79),(13,-72),(23,-61)],10)]
    for E,EF,w in BG if B_ else ():
        E=chave(p,E,EF)
        with livre(p):mecha(p,E,w*(.75+.25*min(1,B_)),BC,0,BL,2,2)
    e=F.get('sobr',.55 if f else .92);A=sob_ang*9;H=-sob_alt*11-7;cs=F.get('sobr_c',mix(C,(20,10,8),.35))
    Bd=[(11,-153+H-A),(25,-162+H-A*.4),(44,-161+H+A*.4),(62,-147+H+A)]
    for E,EF,w in(([(16,-153+H-A),(2,-161+H-A*.4),(-20,-161+H+A*.4),(-40,-147+H+A)],espelha(Bd),11*e),([(42,-154+H-A),(55,-163+H-A*.4),(69,-158+H+A*.4),(78,-146+H+A)],Bd,(9.5+1.5*uf(p))*e)):
        E=chave(p,E,EF)
        with livre(p):mecha(p,E,w,cs,0,None,2 if not f else 0,1.7)
    if sob_ang<-.4:p.risco([(24,-164),(22,-153),(25,-145)],2,a=190);p.risco([(33,-164),(35,-153),(33,-146)],2,a=190)
    if sob_alt>.5:[p.risco([(-14,-184-j*9),(20,-190-j*9),(52,-186-j*9)],1.5,mdS,170,(.3,.3)) for j in(0,1)]
def cacho(p,x,y,r,c,l,k=0):
    P=[(x+r*math.cos(a)*(1+.07*math.sin(3*a+k)),y+r*math.sin(a)*(1+.07*math.cos(2*a+k))) for a in np.linspace(0,6.283,10,endpoint=False)];p.forma(P,c,2.3)
    p.risco([(x-r*.1,y+r*.1),(x+r*.32,y-r*.1),(x+r*.1,y-r*.5),(x-r*.45,y-r*.32),(x-r*.6,y+r*.25),(x-r*.1,y+r*.66)],1.5,a=190,ponta=(.2,.5),n=5);p.risco([(x+r*.1,y-r*.74),(x+r*.55,y-r*.5),(x+r*.72,y-r*.05)],3.2,l,130,(.4,.4),n=4)
def tufo(p,F,E,w,c,sw,l,fi,ct,vento=0,fase=0):
    """um tufo do cabelo curto, no estilo da ficha: mecha (padrao), cacho ou liso"""
    L=F['cab_l'];b,t=np.array(E[0],float),np.array(E[-1],float);e=F.get('estilo')
    if e=='cacho':x,y=b*.3+t*.7+[vento*.4,0];cacho(p,x,y,w*.66,c if int(fase*3)%2 else mix(c,(20,10,8),.2),L,fase*2.1);return
    if e=='liso':c_=np.array([0.,-150.]);t=b+(t-b)*.62;v=(b-c_);v/=np.linalg.norm(v)+1e-6;m=(b+t)/2+v*3;E=[tuple(b),tuple(m),tuple(t)];w=w*1.05
    mecha(p,E,w,c,sw,l,fi,ct,vento=vento,fase=fase)
def cabelo_frente(p,F,v,f):
    C,L=F['cab'],F['cab_l']
    w9=p.w
    if F['cabelo']=='curto':
        lado_cabelo(p,F,v,f);p.w=mapa('topo',p.psi);Q_=chave(p,[(74,-196),(66,-206),(40,-204),(10,-200),(-20,-192),(-40,-168),(-49,-138),(-54,-116),(-60,-108),(-61,-96),(-55,-80),(-64,-78),(-80,-104),(-90,-150),(-85,-200),(-56,-240),(-10,-258),(40,-254),(76,-230)],[(64,-184),(56,-199),(28,-207),(-2,-207),(-34,-203),(-58,-184),(-66,-144),(-69,-118),(-72,-112),(-75,-107),(-78,-103),(-81,-104),(-88,-118),(-95,-150),(-90,-202),(-56,-244),(0,-259),(56,-246),(90,-204)]);p.w=None;k=p.forma(Q_,C,3)
        for i,(E,w) in enumerate([([(-62,-150),(-82,-128),(-86,-102)],24),([(-60,-180),(-88,-162),(-100,-136)],27),([(-50,-205),(-86,-202),(-106,-182)],28),([(-40,-222),(-72,-244),(-104,-240)],28),([(-20,-235),(-44,-268),(-76,-276)],28),([(0,-236),(-8,-276),(-36,-292)],28),([(20,-236),(24,-278),(2,-298)],27),([(40,-232),(58,-268),(44,-290)],25),([(58,-222),(86,-246),(86,-268)],22),([(66,-212),(92,-216),(104,-232)],17),([(20,-240),(0,-214),(-30,-184)],24),([(30,-242),(36,-214),(20,-188)],22),([(50,-236),(62,-212),(56,-190)],19),([(-10,-236),(-40,-200),(-56,-150)],24)]):E=[E[0],((E[0][0]*.45+E[1][0]*.55),(E[0][1]*.45+E[1][1]*.55)),(E[1][0]*.82+E[2][0]*.18-7,E[1][1]*.85+E[2][1]*.15+3)];p.w=cabelo3(1,(p.psi-35)*.8);F.get('chapeu') in COBRE or tufo(p,F,E,w,C,4,L if i%2 else None,3,2.4,vento=v*.6,fase=f+i)
        p.w=mapa('topo',p.psi);orelha_perto(p,F);p.w=w9;return
    if F['cabelo']=='calvo':
        p.w=mapa('topo',p.psi);p.forma([(-50,-184),(-46,-150),(-54,-108),(-72,-88),(-90,-108),(-98,-150),(-90,-188)],C,2.6)
        for i,(x,y) in enumerate(((-72,-178),(-84,-152),(-66,-146),(-80,-122),(-64,-114))):tufo(p,dict(F,estilo=F.get('estilo','liso')),[(x+12,y-10),(x,y),(x-16,y+16)],24,C,3,L if i%2 else None,3,2.1,vento=v*.4,fase=f+i)
        p.w=mapa('topo',p.psi);orelha_perto(p,F);p.w=w9;return
    if F['cabelo']=='lenco':
        p.w=mapa('veu',p.psi);mecha(p,[(20,-226),(-20,-206),(-44,-166),(-52,-118)],22,C,2,L,3,2.4)
        kq=suave(p.psi,40,60);Q_=chave(p,flex(p,'w',[(24,-220),(-10,-212),(-40,-178),(-52,-120),(-56,-56),(-50,8),(-58,54),(-100,60),(-112,-10),(-106,-140),(-86,-214),(-36,-258),(24,-268),(74,-240),(96,-190),(100-14*kq,-100),(98-20*kq,-20),(92-20*kq,30),(80-8*kq,24),(82,-40),(80,-120),(78,-166),(62,-204)],-30,90,.55),flex(p,'w',[(0,-218),(-34,-208),(-58,-176),(-68,-120),(-68,-56),(-62,8),(-62,54),(-102,60),(-112,-10),(-106,-140),(-84,-214),(-44,-258),(0,-268),(60,-252),(96,-196),(108,-100),(112,-10),(102,60),(62,54),(64,-20),(68,-110),(62,-166),(36,-206)],-30,90,.55));w_v=p.w;p.w=None;k=p.forma(Q_,F['manto'],3.4,sombra=(F['man_s'],(30,-160),(-104,-40)));p.w=w_v;p.dentro(k)
        for i,x in enumerate(np.linspace(-1,1,17)) if F.get('listras_v') else ():p.risco([(20+x*66,-268),(8+x*104,-210),(x*112,-110),(x*114,64)],7,F['listras_v'],235,(0,0))
        for E in([(0,-262),(-52,-212),(-76,-130),(-80,-30),(-84,54)],[(-24,-258),(-80,-200),(-94,-110),(-98,30)],[(16,-250),(-34,-216),(-58,-160),(-64,-60),(-66,50)],[(50,-250),(84,-200),(90,-110),(88,10)]):p.dobra(E,2.2,F['man_s'],mix(F['manto'],(255,244,214),.5))
        p.fora();p.w=w9;return
    if F['cabelo']=='veu':
        p.w=mapa('veu',p.psi);
        for E,EF,w in(([(20,-226),(-20,-204),(-46,-160),(-54,-110)],[(2,-226),(-34,-206),(-59,-166),(-68,-112)],25),([(24,-226),(56,-212),(74,-180),(76,-150)],[(-2,-226),(34,-206),(59,-166),(68,-112)],20+5*uf(p))):
            if w>24 or p.psi<70:
                E=chave(p,E,EF)
                with livre(p):mecha(p,E,w,C,2,L,3,2.4)
        kq=suave(p.psi,52,84);Q_=chave(p,flex(p,'w',[(x+(72-x)*kq,y+(-226-y)*kq) if x>70 and -200<=y<=8 else (x,y) for x,y in filter(lambda P:kq<.97 or not(P[0]>70 and -200<=P[1]<=8), [(24,-222),(-10,-212),(-42,-176),(-56,-120),(-56,-60),(-44,-12),(-10,14),(30,20),(60,4),(76,14),(62,40),(20,54),(-40,48),(-88,20),(-100,-50),(-104,-140),(-84,-214),(-36,-258),(24,-268),(74,-240),(94,-190),(93,-110),(91,6),(72,-4),(82,-120),(72,-200)])],-30,90,.55),flex(p,'w',[(0,-217),(-33,-206),(-59,-172),(-70,-118),(-64,-58),(-42,-12),(-10,12),(28,14),(60,-4),(82,12),(62,40),(16,55),(-40,48),(-88,20),(-102,-50),(-104,-140),(-82,-214),(-42,-257),(0,-268),(58,-252),(95,-198),(104,-120),(94,2),(60,-16),(70,-118),(58,-174)],-30,90,.55)) if p.psi<35 else p.W(flex(p,'w',[(x+(72-x)*kq,y+(-226-y)*kq) if x>70 and -200<=y<=8 else (x,y) for x,y in filter(lambda P:kq<.97 or not(P[0]>70 and -200<=P[1]<=8), [(24,-222),(-10,-212),(-42,-176),(-56,-120),(-56,-60),(-44,-12),(-10,14),(30,20),(60,4),(76,14),(62,40),(20,54),(-40,48),(-88,20),(-100,-50),(-104,-140),(-84,-214),(-36,-258),(24,-268),(74,-240),(94,-190),(93,-110),(91,6),(72,-4),(82,-120),(72,-200)])],-30,90,.55));w_v=p.w;p.w=None;k=p.forma(Q_,F['manto'],3.4,sombra=(F['man_s'],(30,-160),(-100,-60)));p.w=w_v;p.dentro(k)
        for E in([(0,-250),(-52,-206),(-74,-130),(-70,-40),(-30,20)],[(-20,-256),(-76,-200),(-90,-110),(-86,-20),(-50,34)],[(40+(-10)*uf(p),-254),(78+4*uf(p),-214),(86+8*uf(p),-140+30*uf(p))] if kq<.2 else [(20,-256),(30,-250),(40,-246)],[(-50,-20),(0,28),(50,20)],[(-64,0),(-10,40),(40,38)]):p.dobra(E,2.3,F['man_s'],mix(F['manto'],(255,244,214),.5))
        ou=F.get('ouro',(204,158,84));u=uf(p);p.hachura((-94,-170),(-92,-30),14,14,7,1.1,110);p.w=None
        if p.psi<58:# a volta do pano no pescoco passa por cima do lado direito
            k2=p.forma(np.vstack([Q_[5:13],[[Q_[5][0]-10,Q_[5][1]+22]]]),F['manto'],0,sombra=(F['man_s'],(30,-160),(-100,-60)),suave=True);p.dentro(k2)
            for E in([(-60,-30),(-20,22),(30,30),(66,8)],[(-74,-10),(-30,36),(20,42),(58,28)]):p.dobra(p.g(E) if u>.5 else E,2.2,F['man_s'],mix(F['manto'],(255,244,214),.5))
            p.fora();p.risco(np.vstack([Q_[4:12]]),3.,ponta=(.2,.1))
        O_=np.vstack([Q_[25:26],Q_[:9]])+[-1.2,-2.6];p.risco(O_,2.2,ou,210,(0,.1));p.w=w_v
        if u>.35:p.w=None;p.risco(Q_[23:26]+[2.4,-1],2.2,ou,int(210*u),(.2,0))
        p.fora();p.w=w9;return
    lado_cabelo(p,F,v,f);p.w=mapa('topo',p.psi)
    topo=[(22,-226),(38,-246),(20,-262),(-22,-262),(-62,-240),(-88,-196),(-94,-140),(-84,-110),(-68,-130),(-60,-176),(-30,-210)]
    p.forma(topo,C,3.2);d=mix(C,(20,10,8),.25)
    mechas_longas(p,F,v,f,True)
    p.risco([(30,-262),(25,-248),(22,-226)],2.4,ponta=(.5,.3))
    for E in([(-20,-258),(-52,-262),(-78,-240)],[(8,-262),(-10,-274),(-34,-272)],[(40,-250),(66,-250),(88,-226)]):p.risco(E,2,ponta=(.1,.7))
    p.w=w9
