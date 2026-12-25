"""RIG da base unica. Pose = dicionario de controles; esqueleto() resolve os ossos (IK); desenhar() veste a ficha.
Unidades: chao y=0, y para cima e negativo, personagem olha para a direita (lado=-1 espelha)."""
import math,numpy as np,skia
from shapely.geometry import Polygon,LineString,MultiPoint,Point
from shapely.ops import unary_union
from tinta import *
from cabeca import *
MAOS=dict(solta=[.22,.28,.34,.4,.25,.15],aberta=[0,0,0,0,0,1],plana=[0,0,0,0,.35,0],punho=[1,1,1,1,1,0],segurar=[.86,.88,.9,.92,.9,0],apontar=[0,1,1,1,.8,0],bencao=[0,.04,.95,1,.75,.25],pegar=[.42,.45,.48,.5,.35,.3])
PADRAO=dict(x=0.,y=0.,rot=0.,lado=1.,vista=0.,quadril=(0.,-157.),tronco=0.,curva=0.,ombros=0.,cab=0.,cab_x=0.,cab_y=0.,giro=0.,inclina=0.,
 olhar=(.3,.1),piscar=0.,palp=1.,sob_alt=0.,sob_ang=0.,boca=0.,larg=1.,sorriso=.3,lagrima=0.,
 mao_f=(-60.,128.),mao_t=(64.,122.),ang_f=88.,ang_t=80.,dedos_f=MAOS['solta'],dedos_t=MAOS['solta'],cot_f=1.,cot_t=1.,cam_f=1.,cam_t=0.,
 pe_f=(-24.,0.,0.),pe_t=(26.,0.,0.),joe_f=-1.,joe_t=-1.,cabelo=0.,capa=0.,cinta=0.,vento=0.,fl=0.,obj_f=0.,obj_t=0.,t=0.,vel=0.)
CX=dict(coxa=68,canela=68,braco=52,ante=54,tronco=122)
def pose(**k):q=dict(PADRAO);q.update(k);return q
DISC={'cam_f','cam_t','lado','obj_f','obj_t','vista'}
def mistura(a,b,u):
    o={}
    for k in a:
        if k in DISC:o[k]=a[k] if u<.5 else b[k]
        elif isinstance(a[k],(tuple,list)):o[k]=tuple(np.array(a[k],float)*(1-u)+np.array(b[k],float)*u)
        else:o[k]=a[k]*(1-u)+b[k]*u
    return o
def rot(P,g,c=(0,0)):
    a=math.radians(g);P=np.asarray(P,float)-c;return np.stack([P[...,0]*math.cos(a)-P[...,1]*math.sin(a),P[...,0]*math.sin(a)+P[...,1]*math.cos(a)],-1)+c
def ik(a,b,l1,l2,dobra,estica=1.3):
    """IK de 2 ossos suave: perto do limite a junta desacelera em vez de estalar; o osso estica de leve para a mao chegar ao alvo"""
    a,b=np.array(a,float),np.array(b,float);d=b-a;D=np.linalg.norm(d)+1e-6;d=d/D;T=l1+l2;da=T*.86;ds=T-da-.5;S_=D if D<da else da+ds*(1-math.exp(-(D-da)/ds));S_=math.sqrt(S_*S_+18*18*math.exp(-(S_/26)**2));k=min(max(1,D/S_),estica);x=(S_*S_+l1*l1-l2*l2)/(2*S_);h=math.sqrt(max(l1*l1-x*x,0));m=min(1,D/S_) if D<S_ else 1;return a+(d*x*m+np.array([-d[1],d[0]])*h*dobra)*k,a+d*min(D,S_*k)
def esqueleto(q):
    """devolve a posicao de todas as juntas"""
    J={};H=np.array(q['quadril'],float);J['quadril']=H;L=CX['tronco'];g=q['tronco'];cv=q['curva']
    def T(P):# tronco (origem no pescoco, y 0..122) -> corpo, com a coluna curvando
        P=np.atleast_2d(np.asarray(P,float));u=np.clip(1-P[:,1]/L,-.2,1.15);o=[]
        for (x,y),k in zip(P,u):
            a=math.radians(g+cv*k);n=6;b=np.zeros(2)
            for i in range(n):f=math.radians(g+cv*k*(i+.5)/n);b+=np.array([math.sin(f),-math.cos(f)])*(L-y)/n
            o.append(H+b+np.array([math.cos(a),math.sin(a)])*x)
        return np.array(o)
    J['T']=T;J['peito'],J['pescoco']=T([(0,60),(0,0)]);J['ang']=g+cv;J['cabeca']=J['pescoco']+np.array([q['cab_x'],q['cab_y']]);oy=q['ombros']*-12
    for l,ox,hy in(('f',-44,34),('t',44,27)):
        J['ombro_'+l]=T([(ox,hy+oy)])[0];m_=T([q['mao_'+l]])[0];o_=m_-J['ombro_'+l];m_=m_+np.array([25*math.exp(-(o_[0]**2+o_[1]**2)/32**2),17*math.exp(-(o_[0]**2+o_[1]**2)/32**2)]);J['cotovelo_'+l],J['pulso_'+l]=ik(J['ombro_'+l],m_,CX['braco'],CX['ante'],q['cot_'+l])
        s=-14 if l=='f' else 14;J['coxa_'+l]=H+rot([(s,6)],g*.3)[0];p=q['pe_'+l];an=np.array([p[0],p[1]])+rot([(0,-16)],p[2])[0];J['joelho_'+l],J['tornozelo_'+l]=ik(J['coxa_'+l],an,CX['coxa'],CX['canela'],q['joe_'+l],1.12);J['ponta_'+l]=J['tornozelo_'+l]+rot([(34,14)],p[2])[0]
    return J
def cap(a,b,ra,rb):return MultiPoint([a,b]).convex_hull if False else unary_union([Point(*a).buffer(ra,8),Point(*b).buffer(rb,8)]).convex_hull
def suaviza(g,f=14,a=6):
    g=g.buffer(f).buffer(-f-a).buffer(a);return max(g.geoms,key=lambda k:k.area) if g.geom_type!='Polygon' else g
def anel(g,passo=5):
    L=g.exterior;n={6:150,5:84,7:90,2.2:96,2:44}.get(passo,80);return np.array([L.interpolate(i/n,True).coords[0] for i in range(n)])
def mao(p,x,y,F,ang,d,esc=1.,espelho=1):
    """5 dedos com 2 falanges cada: d=[ind,med,anel,min,polegar,abertura], 0 reto..1 fechado"""
    c=p.c;c.save();c.translate(float(x),float(y));c.rotate(float(ang));c.scale(esc,esc*espelho);palma=Polygon([(-5,-8),(3,-10),(14,-10),(17,-4),(16,8),(8,11),(-4,8)]).buffer(2.5).buffer(-.5);G=[palma];linhas=[]
    for i in range(4):
        b=np.array([15.5-abs(i-1.2)*.9,-7.6+i*5.1]);k=d[i];a0=math.radians((i-1.5)*14*d[5]+k*56);a1=a0+math.radians(k*92);a2=a1+math.radians(k*58);L=[11.5,13,12,9.5][i];z=lambda a:np.array([math.cos(a),math.sin(a)]);m=b+z(a0)*L*(1-.4*k);n=m+z(a1)*L*.5*(1-.25*k);e=n+z(a2)*L*.38*(1-.2*k);G.append(LineString([b-[4,0],b,m,n,e]).buffer(3.1,5));linhas.append((b,m,e))
    k=d[4];a0=math.radians(-68*(1-k)+30*k-12*d[5]);b=np.array([3.,-7.]);m=b+np.array([math.cos(a0),math.sin(a0)])*10;a1=a0+math.radians(18+34*k);n=m+np.array([math.cos(a1),math.sin(a1)])*5;a2=a1+math.radians(14+24*k);e=n+np.array([math.cos(a2),math.sin(a2)])*4;pol=LineString([b,m,n,e]).buffer(3.5,4)
    f=F['pele'];corpo=unary_union(G+[pol] if k<.6 else G);corpo=corpo.buffer(.8).buffer(-.8);corpo=max(corpo.geoms,key=lambda z:z.area) if corpo.geom_type!='Polygon' else corpo
    P=anel(corpo,2.2);K=p.forma(P,f,2.5,suave=False,trem=.12);p.dentro(K);p.mancha(2,9,18,5,F['pele_s'],130,4)
    for i,(b,m,e) in enumerate(linhas):
        if i:
            pb,pm,pe=linhas[i-1];p.risco([(pb+b)/2-[2,0],(pm+m)/2,(pe+e)/2*.7+(pm+m)/2*.3],1.3,a=200,ponta=(.4,.2),n=4)
        if d[i]>.6:p.risco([m+[1,-3],m+[2.5,0],m+[1,3]],1.1,a=170,n=3)
    p.fora()
    if k>=.6:p.forma(anel(pol,2),f,2,suave=False,trem=.1)
    c.restore()
def manga(p,O,Co,M,c,cs,larg=28,boca=32,vento=0):
    O,Co,M=map(np.array,(O,Co,M));u=(M-Co)/(np.linalg.norm(M-Co)+1e-6);W=M-u*7;n=np.array([-u[1],u[0]]);n=n if n[1]>=0 else -n;b=W+n*boca*.42;cai=np.array([vento*.2,abs(u[0])*13+3])
    g=suaviza(unary_union([cap(O,Co,larg*.56,larg*.5),cap(Co,W-u*4,larg*.5,boca*.34),Polygon([Co+n*larg*.3,W-n*9,W+n*9,b+cai,Co+n*larg*.48+cai*.3]).buffer(1.5)]),7,2);P=anel(g,5)
    k=p.forma(P,c,3,suave=False,sombra=(cs,tuple(O+[14,-16]),tuple(O+[-30,60])));p.dentro(k)
    for t in(.2,.5,.8):a=Co*(1-t)+W*t;p.risco([a-n*3,a+n*larg*.3+u*2,a+n*larg*.62+cai*.4],1.6,a=190,ponta=(.5,.1))
    for t in(.3,.7):a=O*(1-t)+Co*t;p.risco([a+[-larg*.4,2],a+[0,6],a+[larg*.25,3]],1.4,a=140,ponta=(.2,.5))
    p.hachura(tuple(Co+n*5),tuple(W+n*8),8,-3,12,1.1,130);p.fora()
    m=W+u*1.5;p.forma([m-n*9,m+u*2.5,m+n*9,b+cai*.9,b+cai*.6-u*3,m-u*2.5],mix(cs,(20,14,14),.35),1.8)
def dedo_pe(ang,y):return -min(62,max(0,ang))*.85*max(0,1-max(0,-y)/16)
def pe(p,A,B,ang,F,esc,dp=0.):
    c=p.c;c.save();c.translate(*map(float,A));c.rotate(float(ang));f=mix(F['pele'],F['pele_s'],esc);v=B-A;v=rot([v],-ang)[0];v=v/(np.linalg.norm(v)+1e-6)*34;n=np.array([-v[1],v[0]])/34*9
    def z(P):
        P=np.asarray(P,float).copy()
        for i,q in enumerate(P):
            k=min(1,max(0,(q[0]-16)/8))
            if k:P[i]=rot([q],dp*k,(20,15))[0]
        return P
    p.forma(z(([v-n,v+n] if v[1]<0 else [v+n,v-n])+[np.array(q,float) for q in((9,-3),(18,2),(25,6),(32,8.5),(37,11.5),(33,16),(22,16),(8,16),(-9,16),(-12,3))]),f,2.6)
    p.forma(z([(-13,13),(8,13),(20,13),(26,13),(33,13),(39,17),(26,19),(20,19),(8,19),(-13,19)]),F['cinto'],2,suave=False);[p.risco(z(E),3.2,F['cinto'],ponta=(0,0)) for E in([(-6,13),(4,-1),(12,0)],[(12,14),(20,4),(27,14)],[(-10,-8),(0,-5),(10,-9)])]
    for i in range(4):p.risco(z([(33-i*3,9.4-i*.9),(33.4-i*3,12.6)]),1.2,n=3)
    c.restore()
def lampada(p,x,y,fl,ang=0):
    from cabeca import mix as _
    c=p.c;c.save();c.translate(float(x),float(y));c.rotate(float(ang));f=min(1,max(0,fl));p.risco([(0,0),(1,16),(0,26)],2.4,ponta=(0,0));p.risco([(-15,40),(-10,28),(0,24),(10,28),(15,40)],2.8,ponta=(0,0))
    if f>.03:c.drawCircle(0,58,60,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial(skia.Point(0,58),60,[cor((255,170,60),150*f),cor((255,120,30),0)])))
    p.forma([(-15,40),(15,40),(19,60),(14,80),(-14,80),(-19,60)],mix((92,84,76),(255,196,92),f),2.8,sombra=(mix((50,44,44),(214,104,30),f),(0,44),(0,84)),n=6);h=22*fl
    if f>.03:p.forma([(-6,76),(-7,66),(-2,76-h*.8),(1,74-h),(4,66),(7,70),(5,77)],(255,250,214),0)
    p.forma([(-18,36),(18,36),(15,43),(-15,43)],(92,62,38),2.4,suave=False);p.forma([(-17,78),(17,78),(20,87),(-20,87)],(92,62,38),2.4,suave=False)
    for a in(-8,8):p.risco([(a,42),(a*1.35,60),(a,79)],1.9,ponta=(0,0))
    c.restore()
def gira(g,h):
    def w(P):
        P=np.asarray(P,float).copy();u=np.clip((P[...,0]-5)/104,-1,1);v=np.clip((P[...,1]+125)/150,-1,1);k=np.sqrt(np.clip(1-u*u,0,1));kv=np.sqrt(np.clip(1-v*v,0,1));x=5+104*np.sin(np.clip(np.arcsin(u)+g*k,-math.pi/2,math.pi/2));P[...,0]=np.where(np.abs(P[...,0]-5)<104,x,P[...,0]);P[...,1]=P[...,1]+h*26*kv*k;return P
    return w
def costas_cabeca(p,F,v,f):
    C,L=F['cab'],F['cab_l']
    if F['cabelo']=='veu':
        k=p.forma(flex(p,'v',[(0,-268),(-60,-250),(-98,-190),(-102,-100),(-92,-20),(-104,60),(-60,92),(0,84),(56,90),(98,58),(88,-20),(98,-110),(92,-196),(52,-252)],-60,95),F['manto'],3.4,sombra=(F['man_s'],(40,-200),(-90,40)));p.dentro(k);[p.risco([(x*.35,-250),(x*.95,-140),(x*.85,-20),(x,80)],2.3,ponta=(.3,.1)) for x in(-74,-46,-16,14,44,72)];p.hachura((-90,-170),(-86,40),24,16,9,1.2,150);p.fora();return
    if F['cabelo']=='curto':
        p.forma([(-60,-90),(-76,-150),(-60,-220),(0,-250),(60,-220),(78,-150),(62,-90),(30,-50),(-30,-50)],C,3)
        for j,(y,w) in enumerate(((-228,30),(-190,34),(-150,34),(-112,30))):
            for i in range(6):x=(i-2.5)*(20+5*j if j<3 else 26);mecha(p,[(x*.7,y-16),(x*1.1,y+14),(x*1.32+3*math.sin(i*3+j),y+44+8*((i+j)%2))],w,C,3,L if (i+j)%3==0 else None,3,2.2,vento=v*.5,fase=f+i)
        return
    p.forma([(0,-264),(-58,-248),(-94,-190),(-98,-100),(-86,-10),(0,20),(88,-10),(100,-100),(94,-190),(56,-248)],C,3.2)
    for i,x in enumerate((-86,84,-62,60,-36,36,-10,14)):mecha(p,[(x*.12+4,-256),(x*.8,-214),(x*1.08,-130),(x*.98,-50),(x*1.14,30),(x*1.0,84+10*(i%2))],40,C if i>1 else mix(C,(20,10,8),.3),5,L if i%3 else None,4,2.6,vento=v,fase=f+i*.9,raiz=.3,pontas=2,cad=sim(p,'h%d'%i))
def desenhar(c,q,F,semente=0,ossos=False,malha=False):
    p=Pena(c,semente);p.malha=malha;q=q if 'sim' in q else assenta(q);p.sim=q['sim'];J=esqueleto(q);T=J['T'];tr=q['vista']>.5;c.save();c.translate(q['x'],q['y']);c.scale(float(q['lado']),1);c.rotate(q['rot'])
    pele=F['pele'];dk=mix(F['tunica'],F['tun_s'],.35)
    def obj(l):
        if q['obj_'+l]>.5:M=J['pulso_'+l]+rot([(9,4)],q['ang_'+l]+J['ang'])[0];objeto(p,int(q['obj_'+l]),M,q,l,J)
    def braco(l):
        O,Co,M=J['ombro_'+l],J['cotovelo_'+l],J['pulso_'+l];colo=int(q['obj_'+l])==9;_=None if colo else obj(l);mao(p,M[0],M[1],F,q['ang_'+l]+J['ang'],q['dedos_'+l],1.,1 if l=='f' else 1);manga(p,O,Co,M,F['tunica'] if l=='t' else mix(F['tunica'],F['tun_s'],.12),F['tun_s'],28,32,q['vento']);_=obj(l) if colo else None
        if l=='t' and q['cam_t']>.5 and not alto(l):
            w0=T([(38,34)])[0];c.drawCircle(float(w0[0]),float(w0[1]),14,skia.Paint(AntiAlias=True,Color=cor(mix(F['tunica'],F['tun_s'],.05)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,2.5)))
    def cabelo_atras():
        c.save();c.translate(*map(float,J['cabeca']));c.rotate(float(q['cab']+J['ang']*.35));c.translate(-q['giro']*34,0);p.re(1);cabelo_tras(p,F,q['cabelo'],q['t']*2.2);c.restore()
    if not tr:cabelo_atras()
    if q['cam_t']<=.5:braco('t')
    if tr and q['cam_f']<=.5:braco('f')
    p.re(3)
    for l,e in(('t',.6),('f',.08)):pe(p,J['tornozelo_'+l],J['joelho_'+l],q['pe_'+l][2],F,e,dedo_pe(q['pe_'+l][2],q['pe_'+l][1]))
    # --- saia: tecido que envolve as duas pernas
    S={}
    for l in 'ft':A,K,Z=J['coxa_'+l],J['joelho_'+l],J['tornozelo_'+l];B=K+(Z-K)*.80+q['sim']['barra_'+l];S[l]=(A,K+q['sim']['barra_'+l]*.15,B)
    desl=np.zeros(2)
    ab=abs(S['f'][2][0]-S['t'][2][0]);coxas=unary_union([cap(S[l][0],S[l][1],36,31) for l in 'ft']).convex_hull;can=unary_union([cap(S[l][1],S[l][2]+desl*.5,31,23) for l in 'ft']);web=can.convex_hull if abs(S['f'][2][1]-S['t'][2][1])<46 else can
    tor=Polygon(curva(T([(-26,-4),(-54,8),(-64,40),(-54,84),(-56,122),(0,134),(54,122),(50,86),(56,48),(52,12),(26,-4)]),True,5)).buffer(0)
    g=suaviza(unary_union([tor,coxas,web]),13,4);P=anel(g,6)
    # barra ondulada
    Y=max(S['f'][2][1],S['t'][2][1])+8;P=P+np.c_[np.zeros(len(P)),np.where(P[:,1]>Y,(2.6+min(3.5,abs(q['vel'])*.012))*np.sin(P[:,0]*.16+q['t']*3.2+q['vel']*.0),0)]
    p.re(4);a,b=('f','t') if S['f'][1][0]+S['f'][2][0]<=S['t'][1][0]+S['t'][2][0] else ('t','f');cin=T([(-58,114),(56,114)]);R,Cc=18,25;w=np.linspace(-.12,1.12,Cc)[None,:,None];v=np.linspace(0,1,R)[:,None,None];ld=(w-.5)*2;ex=np.array([1.,0])
    Q0=cin[0]*(1-w)+cin[1]*w;K_=S[a][1]*(1-w)+S[b][1]*w+ld*30*ex;B_=S[a][2]*(1-w)+S[b][2]*w+ld*27*ex+np.array([0,30.]);C1=K_*1.5-(Q0+B_)*.25;G=Q0*(1-v)**2+C1*2*v*(1-v)+B_*v*v;G[...,0]+=(np.sin(w[...,0]*17+q['t']*4.1-v[...,0]*3)*v[...,0]**2*(1.5+min(5,abs(q['vel'])*.014)))
    k=caminho(P);p.forma(P,F['tunica'],0,suave=False,sombra=(F['tun_s'],(44,-200),(-90,-120)));p.pano(G,F['tunica'],F['tun_s'],9,q['t']*1.3,.95,0,True,k,.06)
    if not p.malha:p.risco(P,3.6,fecha=True,suave=False)
    p.dentro(k)
    for i in range(6):w_=(i+.4)/9;j=int((w_+.12)/1.24*24);p.hachura(tuple(G[6,j]),tuple(G[-2,j]),10,10,5,1.1,95)
    p.mancha(*(S[a][1]*.6+S[a][2]*.4-[34,0]),20,80,F['tun_s'],120,13);m=T([(48,60)])[0];p.mancha(m[0],m[1],14,60,(255,238,196),130,12)
    bz=anel(g.buffer(-7),7);bz=bz[bz[:,1]>Y-7]
    hx=[S[l][2][0] for l in 'ft']
    for x,y in bz[(bz[:,0]>min(hx)-34)&(bz[:,0]<max(hx)+34)]:p.risco([(x-2,y-2.5),(x+2,y+2.5)],1.9,F['manto'],210,n=3)
    p.re(5);w0=p.w;p.w=T
    if not tr:p.risco([(-20,2),(4,26),(26,2)],2.6);p.forma([(-22,-6),(24,-6),(16,14),(4,24),(-10,12)],F['pele_s'],2)
    p.forma([(-66,104),(0,112),(62,104),(62,118),(0,126),(-66,118)],F['cinto'],2.6);p.risco([(-56,111),(0,119),(56,111)],1.4,a=170);p.w=w0;p.fora()
    if not tr:
        for i,w in((0,5.4),(1,4.6)):E=q['sim']['cinto'][i];p.risco(E,w,F['cinto'],ponta=(0,0),n=4);p.risco(E-[2,0],1.2,a=180,n=4);p.risco([E[-1]-[3,1],E[-1]+[3,1]],3,F['cinto'],n=3)
    # --- manto: faixa presa no tronco + queda com fisica
    p.re(6)
    if tr:
        t0=T([(-50,4),(0,-6),(52,4),(62,40),(60,62),(-66,62),(-64,40)]);k=p.forma(t0,F['manto'],3.6,sombra=(F['man_s'],(40,-220),(-80,-60)));G=q['sim']['capa_c'];k=p.pano(G,F['manto'],F['man_s'],6,q['t'],1.,0);R,Cc=G.shape[:2]
        if not p.malha:p.risco(np.vstack([G[:,0],G[-1,1:],G[::-1,-1][1:]]),3.6,ponta=(0,0),n=3)
    else:
        G=q['sim']['capa'];k=p.pano(G,mix(F['manto'],F['man_s'],.25),F['man_s'],3,q['t'],1.,0);p.dentro(k);p.hachura(tuple(G[1,0]),tuple(G[-1,0]),16,13,6,1.2,140);p.fora()
        if not p.malha:p.risco(np.vstack([G[:,0],G[-1,1:],G[::-1,-1][1:]]),3.4,ponta=(0,0),n=3)
        p.w=T;k=p.forma([(-24,-10),(-58,4),(-74,40),(-70,84),(-50,104),(-26,110),(10,118),(48,112),(56,92),(34,72),(4,42),(-8,10)],F['manto'],3.6)
        p.dentro(k);p.mancha(-62,70,30,60,F['man_s'],220,12)
        for E in([(-34,-4),(-24,40),(12,84),(50,100)],[(-46,4),(-42,56),(-10,96),(30,112)],[(-50,60),(-40,92),(-20,108)]):p.risco(E,p.r.uniform(2.2,3.2),ponta=(.2,.35))
        p.hachura((-66,50),(-40,104),9,13,5,1.2,150);p.hachura((-30,30),(20,92),10,-9,11,1.1,130);p.fora();p.w=None
    p.re(7)
    alto=lambda l:q['mao_'+l][1]<18 and abs(J['pulso_'+l][0]-J['cabeca'][0])<100
    if q['cam_t']>.5 and not alto('t'):braco('t')
    if q['cam_f']>.5 and not alto('f'):braco('f')
    if not tr:
        p.w=lambda P:T(P)+(J['ombro_f']-T([(-44,34)])[0]);k=p.forma([(-20,-12),(-52,-2),(-76,30),(-78,62),(-62,70),(-44,62),(-28,46),(-14,20)],F['manto'],3.2);p.dentro(k);p.mancha(-74,44,20,40,F['man_s'],200,9);[p.risco(E,2,ponta=(.2,.4)) for E in([(-34,-4),(-52,24),(-56,66)],[(-26,0),(-38,30),(-40,60)],[(-46,2),(-66,30),(-70,62)])];p.fora();p.w=None
    p.re(8)
    c.save();c.translate(*map(float,J['cabeca']));c.rotate(float(q['cab']+J['ang']*.35))
    if tr:costas_cabeca(p,F,q['cabelo'],q['t']*2.2)
    else:
        p.w=gira(q['giro'],q['inclina']);cabeca(p,F,q['piscar'],q['olhar'],q['cabelo']*.5,q['t'],q['boca'],q['sorriso'],q['palp'],q['sob_alt'],q['sob_ang'],q['larg'],q['giro'],q['lagrima']);p.re(9);cabelo_frente(p,F,q['cabelo'],q['t']*2.2);p.w=None
    c.restore()
    for l in 'tf':
        if q['cam_'+l]>.5 and alto(l):braco(l)
    if ossos:desenha_ossos(c,J,q)
    c.restore();return p
def objeto(p,k,M,q,l,J):
    c=p.c;p.re(20)
    if k==1:return lampada(p,M[0],M[1],q['fl'],-q['rot']+float(q['sim'].get('pend',0)))
    c.save();c.translate(float(M[0]),float(M[1]))
    if k==2:# cajado
        c.rotate(-q['rot']+float(q['sim'].get('pend',0))*.12);b=max(60,-M[1]);p.risco([(0,b-2),(1.5,b*.4),(-1,-40),(1,-116),(12,-146),(32,-146),(38,-128),(28,-116)],9.5,(24,14,10),ponta=(0,0));p.risco([(0,b-3),(1.5,b*.4),(-1,-40),(1,-116),(12,-146),(32,-146),(38,-128),(28,-117)],6,(132,86,48),ponta=(0,0));[p.risco([(-1.5,y),(-.5,y+18)],1.2,a=150) for y in range(-100,int(b)-20,30)]
    elif k==3:# pergaminho
        c.rotate(-8);p.forma([(-6,-34),(58,-38),(60,30),(-4,36)],(232,212,164),2.6,suave=False)
        for i in range(7):p.risco([(4,-24+i*8.4),(28,-25+i*8.4),(50-6*(i%3),-26+i*8.4)],1.7,(92,60,40),200)
        for x in(-6,59):p.forma([(x-5,-42),(x+5,-42),(x+5,40),(x-5,40)],(150,98,54),2.4,n=4)
    elif k==4:# pao
        p.forma([(-20,-4),(-12,-17),(6,-20),(24,-15),(30,-2),(20,8),(-10,9)],(214,150,78),2.6,sombra=((150,88,40),(0,-14),(0,10)));[p.risco([(x,-14),(x+6,-7)],2.2,(120,70,34)) for x in(-8,3,14)]
    elif k==5:# calice
        p.forma([(-13,-34),(13,-34),(11,-16),(4,-8),(4,2),(11,8),(-11,8),(-4,2),(-4,-8),(-11,-16)],(196,140,62),2.6,sombra=((120,72,30),(8,0),(-14,0)),n=4);p.risco([(-12,-33),(0,-30),(12,-33)],3,(110,24,30))
    elif k==6:# saco de sementes
        p.forma([(-14,0),(14,0),(24,26),(20,52),(-18,54),(-26,28)],(178,140,88),2.8,sombra=((110,76,44),(16,0),(-24,30)));p.risco([(-14,6),(0,10),(14,6)],2.4)
    elif k==7:# foice
        c.rotate(20);p.risco([(0,16),(2,-12)],8,(110,70,40),ponta=(0,0));p.forma([(-2,-12),(22,-44),(58,-46),(84,-20),(58,-32),(28,-28),(6,-8)],(190,194,196),2.4)
    elif k==8:# pedra/caixa
        p.forma([(-44,-34),(28,-40),(36,20),(-38,26)],(150,104,62),3,suave=False);[p.risco([(-42,y),(34,y-5)],1.8,a=180) for y in(-18,0,14)]
    elif k==9:# cordeiro no colo
        for i,(x,y,r_) in enumerate(((-34,2,20),(-14,-8,23),(10,-6,22),(-24,16,18),(4,16,18))):p.forma([(x+r_*math.cos(a)*(1+.12*(j%2)),y+r_*math.sin(a)*(1+.12*(j%2))) for j,a in enumerate(np.linspace(0,6.283,12,endpoint=False))],(238,228,206),2.4,sombra=((176,158,138),(x+10,y-14),(x-10,y+18)))
        for x in(-10,-24,-34):p.forma([(x,-8),(x+12,-4),(x+3,6),(x-7,8)],(238,228,206),0)
        p.forma([(20,-26),(38,-26),(52,-8),(50,4),(36,6),(20,-4)],(92,70,60),2.4);p.forma([(20,-24),(6,-20),(2,-10),(16,-14)],(92,70,60),2.2);p.risco([(34,-13),(39,-11),(43,-13)],2.2,(20,12,10));p.forma([(12,-32),(26,-36),(34,-27),(22,-20)],(238,228,206),2)
    c.restore()
# ================= FISICA =================
class Pano:
    """malha massa-mola (verlet): linhas x colunas, fileira 0 presa ao corpo"""
    def __init__(s,X,massa=1.):s.X=X.copy();s.O=X.copy();s.dv=np.linalg.norm(np.diff(X,axis=0),axis=2);s.dh=np.linalg.norm(np.diff(X,axis=1),axis=2) if X.shape[1]>1 else None
    def passo(s,topo,h,vento,t,chao,arr=2.3,rig=.0,forma=None,gr=0.):
        R,C=s.X.shape[:2];v=(s.X-s.O)/h;i=np.arange(R)[:,None]/R;j=np.arange(C)[None,:];f=np.zeros_like(s.X);gx,gy=1500*math.sin(math.radians(gr)),1500*math.cos(math.radians(gr));f[...,1]=gy;turb=np.sin(t*9.5-i*5.5+j*.7)*.6+np.sin(t*5.3-i*3+j*.4)*.5;f[...,0]=gx-(v[...,0]-vento*(1+.42*turb))*arr;f[...,1]-=v[...,1]*arr*.7
        n=s.X+(s.X-s.O)*.992+f*h*h;s.O=s.X;s.X=n;s.X[0]=topo
        if forma is not None and rig:s.X[1:]+=(forma[1:]-s.X[1:])*rig
        for _ in range(3):
            for a in range(R-1):
                d=s.X[a+1]-s.X[a];L=np.linalg.norm(d,axis=1)+1e-6;q=d*((L-s.dv[a])/L)[:,None]
                if a:s.X[a]+=q*.35;s.X[a+1]-=q*.65
                else:s.X[1]-=q
            d=s.X[2:]-s.X[:-2];L=np.linalg.norm(d,axis=2)+1e-6;mn=(s.dv[1:]+s.dv[:-1])*.93;q=d*(np.minimum(L-mn,0)/L)[...,None]*.5;s.X[2:]-=q;s.X[1:-2]+=q[1:]*.5
            if C>1:d=s.X[1:,1:]-s.X[1:,:-1];L=np.linalg.norm(d,axis=2)+1e-6;q=d*((L-s.dh[1:])/L)[...,None]*.4;s.X[1:,:-1]+=q;s.X[1:,1:]-=q
        s.X[...,1]=np.minimum(s.X[...,1],chao)
def _topo(J,k):
    T=J['T'];return T([(x,44+abs(i-2)*0) for i,x in enumerate(np.linspace(-74,-34,5))]) if k=='capa' else T([(x,58) for x in np.linspace(-64,60,11)]) if k=='capa_c' else T([(24,121),(33,121)])
def _novo(J,k):
    t=_topo(J,k);R,L,ab={'capa':(14,158,1.25),'capa_c':(14,170,1.12),'cinto':(7,62,1.)}[k];m=t.mean(0);return np.array([np.c_[m[0]+(t[:,0]-m[0])*(1+(ab-1)*i/(R-1)),t[:,1]+L*i/(R-1)*(1 if k!='cinto' else np.array([1,.8]))] for i in range(R)])
_K=[k for k,_ in CADEIAS];_R=np.array([v for _,v in CADEIAS]);_u=np.linspace(0,1,7)[None,:]*np.ones((len(_K),1));_fixo=np.array([k[0] in 'tf' for k in _K])[:,None]
_rig=np.where(_fixo,np.where(_R[...,1]<-150,4000,np.interp(_R[...,1],[-150,90],[900,60])),np.interp(_u,[0,1],[1500,80]));_rig=np.where(np.array([k[0]=='b' for k in _K])[:,None],np.interp(_u,[0,1],[2600,260]),_rig);_solto=np.clip(1-_rig/1500,0,1)
def _cab(J,q):g=math.radians(q['cab']+J['ang']*.35);M=np.array([[math.cos(g),-math.sin(g)],[math.sin(g),math.cos(g)]]);return M,J['cabeca']
def simula(Q,fps=60,sub=4,assentar=30):
    """fisica de toda a sequencia: 27 cadeias de cabelo/barba/veu, 2 mantos, cinto, barra da tunica, pendulo do objeto"""
    D=np.zeros_like(_R);V=np.zeros_like(_R);h=1/(fps*sub);pan={};ant=None;b={l:[np.zeros(2),np.zeros(2)] for l in 'ft'};pe_=[0.,0.];o=[]
    for n,q in enumerate([Q[0]]*assentar+list(Q)):
        J=esqueleto(q);M,O=_cab(J,q);W=_R@M.T+O;e=np.array([q['x'],q['y']]);t=q['t'];Bt={l:J['joelho_'+l]*.2+J['tornozelo_'+l]*.8 for l in 'ft'};Tp={k:_topo(J,k) for k in('capa','capa_c','cinto')}
        if ant is None:ant=(W,e,Bt,Tp,J['pulso_t'],W*0,{l:np.zeros(2) for l in 'ft'});pan={k:Pano(_novo(J,k)) for k in Tp}
        W0,e0,B0,T0,P0,vW,vB=ant;vw=(W+e-W0-e0)*fps;aw=np.clip((vw-vW)*fps,-26000,26000);ve=(e-e0)*fps;ar=-q['vel']+q['vento']*14
        for i in range(sub):
            tt=t+i*h;tur=np.sin(tt*6.3-_u*4+np.arange(len(_K))[:,None]*.9)*.6+np.sin(tt*3.1-_u*2+np.arange(len(_K))[:,None]*1.7)*.5;viz=np.zeros_like(D);viz[:,1:]=D[:,:-1]-D[:,1:]
            F=-_rig[...,None]*D-(2*.24*np.sqrt(_rig))[...,None]*V+viz*220-aw*_solto[...,None]*.9;F[...,0]+=(ar*4.6*(1+.5*tur)+tur*150)*_solto;F[...,1]-=abs(ar)*1.0*_solto*(1+tur*.5);V+=F*h;D+=V*h
            z=(i+1)/sub;ch=-3-q['y'] if abs(q['rot'])<30 else 400
            for k,p in pan.items():p.X-=ve*h;p.O-=ve*h;p.passo(T0[k]*(1-z)+Tp[k]*z,h,ar*.8+math.sin(tt*1.3)*14,tt,ch if k!='cinto' else min(ch,J['coxa_f'][1]+34+max(0,min(60,(J['joelho_t'][1]-J['coxa_t'][1])))),(1.9 if k!='cinto' else 1.2),gr=q['rot'],rig=.0007 if k!='cinto' else 0.,forma=_novo(J,k) if i==0 else p.forma);p.forma=_novo(J,k) if i==0 else p.forma
        lim=np.interp(_R[...,1],[-150,90],[4,46]);lim=np.where(_fixo,lim,_u*40);lim=np.where(np.array([k[0]=='b' for k in _K])[:,None],_u*15,lim);nrm=np.linalg.norm(D,axis=2)+1e-6;D=D*(np.tanh(nrm/(lim+1e-3))*(lim+1e-3)/nrm)[...,None]
        for l in 'ft':
            vb=(Bt[l]-B0[l])*fps;ab=np.clip((vb-vB[l])*fps,-9000,9000);x,v=b[l]
            for i in range(sub):v=v+(-x*420-v*19-ab*.55+np.array([ar*2.4,0]))*h;x=x+v*h
            x=np.clip(x,-22,22);x[1]=min(x[1],max(0,-14-Bt[l][1]-24));b[l]=[x,v]
        ap=(J['pulso_t']+e-P0-e0)[0]*fps
        for i in range(sub):pe_[1]+=(-60*pe_[0]-3.2*pe_[1]-(ap-0)*.9)*h;pe_[0]+=pe_[1]*h
        ant=(W,e,Bt,Tp,J['pulso_t'],vw,{l:(Bt[l]-B0[l])*fps for l in 'ft'})
        if n>=assentar:
            s={k:D[i]@M for i,k in enumerate(_K)};s.update(capa=pan['capa'].X.copy(),capa_c=pan['capa_c'].X.copy(),cinto=[pan['cinto'].X[:,i].copy() for i in(0,1)],barra_f=b['f'][0],barra_t=b['t'][0],pend=float(np.clip(pe_[0],-28,28)));q=dict(q);q['sim']=s;q['cabelo']=float(np.mean([s['f1'][-1,0],s['t2'][-1,0]]));o.append(q)
    return o
def assenta(q):return simula([q],assentar=40)[0]
INERCIA=dict(cot_f=(3.6,.9),cot_t=(3.6,.9),quadril=(8,.75),tronco=(5.5,.62),curva=(4.6,.55),ombros=(5,.6),cab=(4.2,.5),cab_x=(5,.6),cab_y=(6,.6),giro=(4.6,.68),inclina=(4.6,.68),mao_f=(6.2,.62),mao_t=(6.2,.62),ang_f=(5,.5),ang_t=(5,.5),dedos_f=(np.array([6.5,6,5.5,5,6,5.5]),.6),dedos_t=(np.array([6.5,6,5.5,5,6,5.5]),.6),sob_alt=(8,.7),sob_ang=(8,.7),sorriso=(7,.8),palp=(8,.8),olhar=(12,.9))
def inercia(Q,fps=60,sub=4):
    """cada junta e uma mola de 2a ordem: arranca, passa do ponto e assenta (sobreposicao e follow-through)"""
    h=1/(fps*sub);st={k:[np.array(Q[0][k],float),0.] for k in INERCIA};ant=Q[0];o=[]
    for q in Q:
        n=dict(q)
        for k,(f,z) in INERCIA.items():
            x,v=st[k];w=2*math.pi*f;a=np.array(ant[k],float);b=np.array(q[k],float);va=(b-a)*fps
            for i in range(sub):alvo=a+(b-a)*(i+1)/sub;v=v+(w*w*(alvo-x)-2*z*w*(v-va*.8))*h;x=x+v*h
            st[k]=[x,v];n[k]=tuple(np.clip(x,-.1,1.1)) if k[:5]=='dedos' else tuple(x) if x.ndim else float(x)
        ant=q;o.append(n)
    return o
def ossos(q):
    """lista (grupo,a,b) de TODOS os ossos do personagem na pose"""
    q=q if 'sim' in q else assenta(q);J=esqueleto(q);T=J['T'];B=[];add=lambda g,P:B.extend((g,np.array(a,float),np.array(b,float)) for a,b in zip(P,P[1:]))
    add('coluna',T([(0,122),(0,100),(0,78),(0,56),(0,34),(0,14),(0,0)]));M,O=_cab(J,q);H=lambda P:np.asarray(P,float)@M.T+O;add('coluna',[J['pescoco'],H([(4,-30)])[0],H([(6,-130)])[0],H([(6,-245)])[0]])
    for l in 'ft':
        add('braco',[T([(0,14)])[0],T([(-22 if l=='f' else 22,18)])[0],J['ombro_'+l],J['cotovelo_'+l],J['cotovelo_'+l]*.5+J['pulso_'+l]*.5,J['pulso_'+l]]);an=q['ang_'+l]+J['ang'];d=q['dedos_'+l];W=lambda P:rot(P,an)+J['pulso_'+l];z=lambda a:np.array([math.cos(a),math.sin(a)])
        for i in range(4):b=np.array([15.5-abs(i-1.2)*.9,-7.6+i*5.1]);k=d[i];a0=math.radians((i-1.5)*14*d[5]+k*56);a1=a0+math.radians(k*92);a2=a1+math.radians(k*58);L=[11.5,13,12,9.5][i];m=b+z(a0)*L*(1-.4*k);n=m+z(a1)*L*.5;e=n+z(a2)*L*.38;add('mao',W([(0,0),b,m,n,e]))
        k=d[4];a0=math.radians(-68*(1-k)+30*k-12*d[5]);b=np.array([3.,-7]);m=b+z(a0)*10;n=m+z(a0+.4)*5;add('mao',W([(0,0),b,m,n,n+z(a0+.8)*4]))
        A=J['tornozelo_'+l];g=q['pe_'+l][2];add('perna',[J['quadril'],J['coxa_'+l],J['joelho_'+l],A,A+rot([(20,14)],g)[0],A+rot([(20,14)],g)[0]+rot([(16,0)],g+dedo_pe(g,q['pe_'+l][1]))[0]]);add('perna',[A,A+rot([(-10,14)],g)[0]])
    tr=q['vista']>.5
    for k,R in CADEIAS:
        if (k[0]=='h')!=tr and k[0] in 'htfb':continue
        if k[0] in 'vw':continue
        add('cabelo' if k[0]!='b' else 'barba',H(R+q['sim'][k]))
    for j in range(0,q['sim']['capa'].shape[1]):add('manto',q['sim']['capa_c' if tr else 'capa'][:,j*(2 if tr else 1)])
    for i in(0,1):add('cinto',q['sim']['cinto'][i])
    if not tr:
        w=gira(q['giro'],q['inclina']);f=lambda P:H(w(np.array(P,float)));A=q['sob_ang']*9;h=-q['sob_alt']*11;o=q['boca']*20;s=q['sorriso']*5
        for P in([(17,-153+h-A),(2,-159+h-A*.4),(-18,-158+h+A*.4),(-34,-146+h+A)],[(40,-154+h-A),(54,-161+h-A*.4),(68,-156+h+A*.4),(76,-146+h+A)],[(-28,-126),(-6,-137),(16,-126),(-6,-118),(-28,-126)],[(37,-128),(52,-138),(68,-127),(52,-120),(37,-128)],[(33,-146),(40,-120),(52,-93),(30,-87)],[(6,-60-s),(18,-60),(31,-58),(44,-60),(54,-61-s),(45,-50+o),(30,-46+o),(15,-50+o),(6,-60-s)],[(-60,-90),(-40,-40),(20,-12+o*.6),(58,-34),(76,-90)]):add('rosto',f(P))
    return B
COR=dict(coluna=(255,214,64),braco=(80,220,255),mao=(120,255,170),perna=(255,140,90),cabelo=(214,140,255),barba=(255,150,210),manto=(255,92,92),cinto=(255,230,170),rosto=(255,255,255))
def desenha_ossos(c,J,q):
    for g,a,b in ossos(q):
        d=b-a;L=np.linalg.norm(d)
        if L<.8:continue
        n=np.array([-d[1],d[0]])/L*min(6,max(1.1,L*.13));P=caminho([a,a+d*.2+n,b,a+d*.2-n]);c.drawPath(P,skia.Paint(AntiAlias=True,Color=cor(COR[g],225)));c.drawPath(P,skia.Paint(AntiAlias=True,Color=cor((10,16,24)),Style=skia.Paint.kStroke_Style,StrokeWidth=.6))
        c.drawCircle(float(a[0]),float(a[1]),min(3.6,1+L*.06),skia.Paint(AntiAlias=True,Color=cor((255,255,255),230)))
