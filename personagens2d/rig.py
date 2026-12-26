"""RIG da base unica. Pose = dicionario de controles; esqueleto() resolve os ossos (IK); desenhar() veste a ficha.
Unidades: chao y=0, y para cima e negativo, personagem olha para a direita (lado=-1 espelha)."""
import math,numpy as np,skia
from shapely.geometry import Polygon,LineString,MultiPoint,Point
from shapely.ops import unary_union
from tinta import *
from cabeca import *
from perfil import *
from scipy.ndimage import gaussian_filter1d
from volta import *
MAOS=dict(solta=[.22,.28,.34,.4,.25,.15],aberta=[0,0,0,0,0,1],plana=[0,0,0,0,.35,0],punho=[1,1,1,1,1,0],segurar=[.86,.88,.9,.92,.9,0],apontar=[0,1,1,1,.8,0],bencao=[0,.04,.95,1,.75,.25],pegar=[.42,.45,.48,.5,.35,.3])
PADRAO=dict(x=0.,y=0.,rot=0.,lado=1.,volta=35.,torce=0.,vista=0.,asa=.62,quadril=(0.,-158.),tronco=0.,curva=0.,ombros=0.,cab=0.,cab_x=0.,cab_y=0.,giro=0.,inclina=0.,
 olhar=(.3,.1),piscar=0.,palp=1.,sob_alt=0.,sob_ang=0.,boca=0.,larg=1.,sorriso=.3,lagrima=0.,
 mao_f=(-60.,128.),mao_t=(64.,122.),ang_f=88.,ang_t=80.,dedos_f=MAOS['solta'],dedos_t=MAOS['solta'],cot_f=1.,cot_t=1.,cam_f=1.,cam_t=0.,
 pe_f=(-24.,0.,0.),pe_t=(26.,0.,0.),joe_f=-1.,joe_t=-1.,cabelo=0.,capa=0.,cinta=0.,vento=0.,fl=0.,obj_f=0.,obj_t=0.,t=0.,vel=0.)
ESC=.87# tamanho da cabeca
CX=dict(coxa=68,canela=68,braco=58,ante=57,tronco=122)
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
    a,b=np.array(a,float),np.array(b,float);d=b-a;D=np.linalg.norm(d)+1e-6;d=d/D;T=l1+l2;da=T*.965;ds=T-da-.5;S_=D if D<da else da+ds*(1-math.exp(-(D-da)/ds));S_=math.sqrt(S_*S_+18*18*math.exp(-(S_/26)**2));k=min(max(1,D/S_),estica);x=(S_*S_+l1*l1-l2*l2)/(2*S_);h=math.sqrt(max(l1*l1-x*x,0));m=min(1,D/S_) if D<S_ else 1;return a+(d*x*m+np.array([-d[1],d[0]])*h*dobra)*k,a+d*min(D,S_*k)
def ik3(O,M,z,l1,l2,fora,estica=1.18,w0=None,giro=0.):
    """braco em 3D (z = para a frente do corpo). O cotovelo procura sempre baixo+fora+tras, como numa pessoa; o encurtamento sai da projecao"""
    d=np.array([M[0]-O[0],M[1]-O[1],z],float);D=np.linalg.norm(d)+1e-6;T=l1+l2;da=T*.9;ds=T-da-.6;S_=D if D<da else da+ds*(1-math.exp(-(D-da)/ds));S_=31+7*math.log1p(math.exp(min(60,(S_-31)/7)));k=min(max(1,D/S_),estica);u=d/D
    s=min(1,max(0,(O[1]+6-M[1])/56));s=s*s*(3-2*s)*min(1,max(0,(z-8)/22));polo=np.array([fora*(.42+(.95 if fora>0 else .3)*s+.34*min(1,max(0,(z-8)/22))*(1-s)),.80-.25*s,-.44+.5*s]);polo/=np.linalg.norm(polo);R_=lambda a:np.array([a[0]*math.cos(giro)+a[2]*math.sin(giro),a[1],a[2]*math.cos(giro)-a[0]*math.sin(giro)]);polo=R_(polo);w=polo-u*np.dot(polo,u);f_=R_(np.array([fora,0,-.25]));f_=f_-u*np.dot(f_,u);w=w+f_*.9*math.exp(-(np.linalg.norm(w)/.42)**2);w/=np.linalg.norm(w)+1e-6
    if w0 is not None:w=np.array(w0)-u*np.dot(w0,u);w/=np.linalg.norm(w)+1e-6
    x=(S_*S_+l1*l1-l2*l2)/(2*S_);h=math.sqrt(max(l1*l1-x*x,0));C=(u*x+w*h)*k;P=u*S_*k;return np.array(O)+C[:2],np.array(O)+P[:2],C[2],w,P[2]
def frente(m):
    """quanto a mao fica a frente do corpo, pela posicao dela no peito/rosto"""
    return 6+40*math.exp(-((m[0]-14)/52)**4)*(1 if m[1]<150 else max(0,1-(m[1]-150)/30))
def esqueleto(q):
    q={**q,**{k:(q[k][0],min(0,q[k][1]),*q[k][2:]) for k in('pe_f','pe_t')}}
    """devolve a posicao de todas as juntas"""
    J={};psi,J['lado']=lados(q['volta']);J['psi']=psi;po=min(180,max(0,psi+q['torce']));lt,fp,ft=rampa(psi,LT),rampa(psi,FP),rampa(psi,FT);H=np.array(q['quadril'],float);J['quadril']=H;L=CX['tronco'];g=q['tronco']*ft;cv=q['curva']*ft
    def T(P):# tronco (origem no pescoco, y 0..122) -> corpo, com a coluna curvando
        P=np.atleast_2d(np.asarray(P,float));u=np.clip(1-P[:,1]/L,-.2,1.15);o=[]
        for (x,y),k in zip(P,u):
            a=math.radians(g+cv*k);n=6;b=np.zeros(2)
            for i in range(n):f=math.radians(g+cv*k*(i+.5)/n);b+=np.array([math.sin(f),-math.cos(f)])*(L-y)/n
            o.append(H+b+np.array([math.cos(a),math.sin(a)])*x)
        return np.array(o)
    mt=mapa('tronco',min(116,max(0,psi+q['torce']*.6))) if psi<=116 else (lambda P,e=rampa(psi,{116:.74,180:1}):np.asarray(P,float)*[e,1])
    J['T0'],J['mt']=T,mt;J['T']=lambda P:T(mt(np.atleast_2d(np.asarray(P,float))));J['peito'],J['pescoco']=T([(0,60),(0,0)]);J['ang']=g+cv;J['cabeca']=J['pescoco']+np.array([q['cab_x'],q['cab_y']]);oy=q['ombros']*-12
    for l,ox,hy in(('f',-44,34),('t',44,27)):
        m_=q['mao_'+l];kf=suave(-m_[1],-12,44)*(1-suave(abs(m_[0]-8),96,130));m_=(m_[0]-(m_[0]-8)*(1-ESC)*kf,m_[1]*(1-(1-ESC)*kf))
        J['ombro_'+l]=T([(ox*rampa(po,LT),hy+oy)])[0];mx,zr=mao_volta(l,m_[0],frente(m_),psi,m_[1]);J['alvo_'+l]=T([(mx,m_[1])])[0];zr=zr+46*math.exp(-float(((J['alvo_'+l]-J['ombro_'+l])**2).sum())/34**2);J['zr_'+l]=zr# perto do ombro a mao passa pela frente, nunca por dentro
        J['cotovelo_'+l],J['pulso_'+l],J['zc_'+l],J['cw_'+l],J['zp_'+l]=ik3(J['ombro_'+l],J['alvo_'+l],zr,CX['braco'],CX['ante'],-1 if l=='f' else 1,w0=q.get('cw_'+l),giro=math.radians(rampa(psi,{0:0,35:0,90:55,180:180})))
        fa=rampa(psi,FM);a_=math.radians(q['ang_'+l]);fa=fa if abs(fa)>.25 else math.copysign(.25,fa);am=math.degrees(math.atan2(math.sin(a_),math.cos(a_)*fa))
        v=J['pulso_'+l]-J['cotovelo_'+l];an=math.degrees(math.atan2(v[1],v[0]));df=(am+J['ang']-an+180)%360-180;c_=min(1,np.linalg.norm(v)/24);J['mang_'+l]=an+84*math.tanh(df/84) if c_>=1 else am+J['ang']+(an+84*math.tanh(df/84)-am-J['ang'])*c_
        s=-14 if l=='f' else 14;J['coxa_'+l]=H+rot([(s*lt,6)],g*.3)[0];p=q['pe_'+l];p=(s*1.75*lt+(p[0]-s*1.75)*fp,p[1],p[2]*min(1,max(-1,fp)));an=np.array([p[0],p[1]])+rot([(0,-16)],p[2])[0];J['joelho_'+l],J['tornozelo_'+l]=ik(J['coxa_'+l],an,CX['coxa'],CX['canela'],q['joe_'+l]*min(1,max(-1,fp*1.4)),1.12);J['ponta_'+l]=J['tornozelo_'+l]+rot([(34,14)],p[2])[0]
    return J
def cap(a,b,ra,rb):return MultiPoint([a,b]).convex_hull if False else unary_union([Point(*a).buffer(ra,8),Point(*b).buffer(rb,8)]).convex_hull
def suaviza(g,f=14,a=6):
    g=g.buffer(f).buffer(-f-a).buffer(a);return max(g.geoms,key=lambda k:k.area) if g.geom_type!='Polygon' else g
def anel(g,passo=5):
    if g.geom_type!='Polygon':g=max(g.geoms,key=lambda k:k.area)
    L=g.exterior;n={6:150,5:84,7:90,2.2:96,2:44}.get(passo,80);return np.array([L.interpolate(i/n,True).coords[0] for i in range(n)])
def _dedo(J,R):
    """dedo afinado: juntas J e raios R"""
    return unary_union([cap(a,b,ra,rb) for a,b,ra,rb in zip(J[:-1],J[1:],R[:-1],R[1:])])
def mao(p,x,y,F,ang,d,esc=1.14,espelho=1):
    """cinco dedos afinados com 3 falanges, cada um com seu contorno, unhas, nos e linhas da palma. d=[ind,med,anel,min,polegar,abertura], 0 reto..1 fechado"""
    c=p.c;f=F['pele'];Ps=F['pele_s'];ln=mix(Ps,(46,20,18),.55);e_=esc*F.get('mao_e',1.)*(.93 if fem(F) else 1);c.save();c.translate(float(x),float(y));c.rotate(float(ang));c.scale(e_,e_*espelho);z=lambda a:np.array([math.cos(a),math.sin(a)]);fi=.86 if fem(F) else 1.
    palma=Polygon(curva([(-8,-6),(0,-8.5),(9,-10.5),(16,-9.5),(18.5,-3),(18,6),(14,10.5),(5,10.5),(-3,8),(-8,6)],True,5)).buffer(0);D=[]
    for i in range(4):
        b=np.array([16-abs(i-1.1)*1.1,-7.4+i*5]);k=d[i];a0=math.radians((i-1.5)*13*d[5]+(i-1.5)*2+k*56);a1=a0+math.radians(4+k*90);a2=a1+math.radians(4+k*60);L=[12,13.6,12.6,9.8][i];m=b+z(a0)*L*(1-.42*k);n=m+z(a1)*L*.56*(1-.25*k);e=n+z(a2)*L*.42*(1-.2*k);D.append((_dedo([b-z(a0)*3,m,n,e],[3.5*fi,3.35*fi,3.*fi,2.45*fi]),b,m,n,e,a2,k))
    k=d[4];a0=math.radians(-66*(1-k)+32*k-12*d[5]);b=np.array([1.5,-5.5]);m=b+z(a0)*11;a1=a0+math.radians(20+32*k);n=m+z(a1)*6.4;a2=a1+math.radians(10+24*k);e=n+z(a2)*4.6;pol=_dedo([b,m,n,e],[5.4,3.9*fi,3.5*fi,2.7*fi])
    G=[palma]+[q[0] for q in D]+([pol] if k<.6 else []);corpo=_maior(unary_union(G).buffer(.9).buffer(-.9));P=anel(corpo,2.2);K=p.forma(P,f,0,suave=False);p.dentro(K)
    p.mancha(4,10,17,5.5,Ps,150,3.5);p.mancha(-6,0,6,12,Ps,120,4);p.mancha(9,-4,7,4,(255,236,208),110,3)
    for i in(3,2,1,0):
        g,b,m,n,e,a2,kk=D[i];q=anel(_maior(g),2);p.c.drawPath(caminho(q),skia.Paint(AntiAlias=True,Color=cor(mix(f,Ps,.05+.05*i))));r_=((q-b)@((m-b)/np.linalg.norm(m-b))>1.5+2*kk)|(np.linalg.norm(q-m,axis=1)<4.4)
        for a in _corridas(q,r_):p.risco(a,1.7,ln if kk<.5 else TINTA,235,(.25,.25) if len(a)<len(q) else (0,0),suave=False,trem=.05)
        v=np.array([-math.sin(a2),math.cos(a2)])
        if kk<.5:p.risco([m-z(a2)*.5-v*2.2,m+z(a2)*.5,m+v*2.2-z(a2)*.5],.9,ln,150,(.3,.3),n=3)
        if kk<.5 and d[5]<.7 and not p.malha:u=e-z(a2)*.6;c.save();c.translate(*map(float,u));c.rotate(math.degrees(a2));c.drawOval(skia.Rect.MakeLTRB(-1.8,-1.7,2.4,1.5),skia.Paint(AntiAlias=True,Color=cor(mix(f,(255,226,214),.6))));c.restore()
        if kk>=.5:p.mancha(m[0],m[1],2.6,2.6,(255,232,204),120,1.4)
    if d[5]>.7:p.risco([(3,-6),(8,-1),(7,8)],1.2,ln,170,(.3,.4));p.risco([(16,-3),(10,-2),(5,-4)],1.,ln,130,(.3,.5))
    elif max(d[:4])<.6:[p.risco([(15-i*.6,-5+i*5),(9,-3.4+i*3.4)],1,ln,90,(.2,.7),n=3) for i in range(3)]
    p.fora();p.risco(P,2.5,fecha=True,suave=False,trem=.1)
    if k>=.6:q=anel(_maior(pol),2);p.forma(q,f,2,suave=False,trem=.1);u=e-z(a2)*.6;v=np.array([-math.sin(a2),math.cos(a2)]);p.risco([m-v*2.4,m+z(a2)*.8,m+v*2.4],1,ln,150,n=3)
    c.restore()
def _corridas(P,ok):
    """trechos continuos de um anel onde ok e verdadeiro"""
    n=len(P)
    if ok.all():return [np.vstack([P,P[:1]])]
    if not ok.any():return []
    i0=int(np.argmin(ok));P=np.roll(P,-i0,0);ok=np.roll(ok,-i0);o=[];i=0
    while i<n:
        if ok[i]:
            j=i
            while j<n and ok[j]:j+=1
            if j-i>2:o.append(P[i:j])
            i=j
        else:i+=1
    return o
def _maior(g):return max(g.geoms,key=lambda k:k.area) if g.geom_type!='Polygon' else g
def manga(p,O,Co,M,c,cs,tor=None,parte='tudo',vento=0,ang=0.,coberto=0.):
    """braco = 2 pecas (braco + antebraco) com cotovelo definido; quando dobra, o antebraco passa por cima e ganha borda e sombra"""
    O,Co,M=(np.array(k,float) for k in(O,Co,M));d=M-Co;L=np.linalg.norm(d);g=math.radians(ang);h=np.array([math.cos(g),math.sin(g)]);u=d/(L+1e-6) if L>20 else (d+h*(20-L));u=u/(np.linalg.norm(u)+1e-6);n=np.array([-u[1],u[0]]);n=n if n[1]>=0 else -n
    W=M-u*min(5,L*.3);cai=np.array([vento*.15,abs(u[0])*15+1]);U=cap(O,Co,18.5,16.5);FA=unary_union([cap(Co,W-u*3,16.5,13),Polygon([Co+n*10,W-n*14,W+n*15,W+n*23+cai,Co+n*15+cai*.3]).buffer(2)]).buffer(3).buffer(-3);FA=_maior(FA)
    v1=(O-Co)/(np.linalg.norm(O-Co)+1e-6);inter=math.degrees(math.acos(np.clip(np.dot(v1,u),-1,1)));dobra=float(np.clip((128-inter)/45,0,1))
    G=_maior(unary_union([U,FA]).buffer(5).buffer(-5)) if parte=='tudo' else FA;P=anel(G,5);x0=(O+[10,-22]);k=p.forma(P,c,0,suave=False,sombra=(cs,tuple(x0),tuple(x0+[-26,112])));p.dentro(k)
    if parte=='tudo' and dobra>.02 and not p.malha:
        s_=U.intersection(FA.buffer(6)).difference(FA)
        for a in(s_.geoms if hasattr(s_,'geoms') else [s_]):
            if a.geom_type=='Polygon' and a.area>6:p.c.drawPath(caminho(np.array(a.exterior.coords)),skia.Paint(AntiAlias=True,Color=cor(mix(cs,(30,20,20),.35),150*dobra),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,2.2)))
    lado=W+n*13;lu=mix(c,(255,248,224),.55);LL=np.linalg.norm(W-Co)
    if LL>16:
        p.dobra([Co+n*7+u*2,Co*.5+W*.5+n*9+cai*.15,W+n*12+cai*.4-u*8],1.9,cs,lu,3.4,105);p.dobra([Co-n*4+u*8,Co*.55+W*.45+n*1,W+n*3-u*12],1.5,cs,lu,2.8,90)
    if not p.malha:
        for s_,w_ in((9,4.2),(14.5,1.5)):p.risco([W-n*17-u*s_,W-u*(s_+1),W+n*17-u*s_+cai*.2,W+n*27-u*s_+cai*.8],w_,p.barra,235,(0,0))
    if parte=='tudo':
        w=np.array([-v1[1],v1[0]]);w=w if np.dot(w,u)>=0 else -w
        p.dobra([Co+w*12+v1*3,Co+w*3+v1*7,Co-w*5+v1*5],1.7,cs,lu,3,110,(.05,.6))
        p.dobra([O*.8+Co*.2-w*9,O*.5+Co*.5-w*7,Co*.8+O*.2-w*2],1.6,cs,lu,3.2,100,(.35,.5))
    p.fora()
    if p.malha:return
    R=np.linalg.norm(P-O,axis=1);ok=np.ones(len(P),bool)
    if parte=='tudo' and tor is not None:ok=~((R<29)&np.array([tor.contains(Point(*a)) for a in P]))
    if parte!='tudo' and Co[1]>coberto:ok=np.linalg.norm(P-Co,axis=1)>17.5
    for a in _corridas(P,ok):p.risco(a,3,suave=False,ponta=(.06,.06) if len(a)<len(P) else (0,0))
    if parte=='tudo' and dobra>.05:
        Q=anel(FA,5);ui=U.buffer(-1.2);ok=np.array([ui.contains(Point(*a)) for a in Q])&(np.linalg.norm(Q-Co,axis=1)>9)
        for a in _corridas(Q,ok):p.risco(a,2.7*dobra+.2,suave=False,ponta=(.12,.12))
    a=n*14.5;b=n*22+cai*.85;e_=u*4.2;p.forma([W-a,W+e_*.9-n*5,W+e_+n*4,W+b,W+b*.4-e_*.6,W-n*5-e_*.55],mix(cs,(20,14,14),.45),2)
def dedo_pe(ang,y):return -min(62,max(0,ang))*.85*max(0,1-max(0,-y)/16)
def pe(p,A,B,ang,F,esc,dp=0.):
    c=p.c;c.save();c.translate(*map(float,A));sx=rampa(p.psi,{0:.5,35:1,90:1.08,130:.8,180:.45});c.scale(sx,1);c.rotate(float(ang));f=mix(F['pele'],F['pele_s'],esc);v=B-A;v=rot([v],-ang)[0];v=v/(np.linalg.norm(v)+1e-6)*34;n=np.array([-v[1],v[0]])/34*9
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
    p.luz=(x,y)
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
def xo_(p):return rampa(p.psi,{90:-6,125:46,180:80})
def costas_cabeca(p,F,v,f):
    C,L=F['cab'],F['cab_l'];g=p.psi-180;W=cabelo3(1,g*.8);w0=p.w
    if F['cabelo'] in('veu','lenco'):
        k=p.forma(flex(p,'v',[(0,-268),(-60,-250),(-98,-190),(-102,-100),(-92,-20),(-104,60),(-60,92),(0,84),(56,90),(98,58),(88,-20),(98,-110),(92,-196),(52,-252)],-60,95),F['manto'],3.4,sombra=(F['man_s'],(40,-200),(-90,40)));p.dentro(k);p.w=W;[p.risco([(x*.35,-250),(x*.95,-140),(x*.85,-20),(x,80)],2.3,ponta=(.3,.1)) for x in(-74,-46,-16,14,44,72)];p.w=w0;[p.risco([(x*.35,-262),(x*.95,-140),(x*.95,-20),(x*1.06,92)] if abs(g)<8 else [(x*.35+g*.0,-262),(x*.95,-140),(x*.95,-20),(x*1.06,92)],7,F['listras_v'],235,(0,0)) for x in np.linspace(-150,150,21) if F.get('listras_v')];p.w=cabelo3(-1,g);[p.risco([(x*.35,-250),(x*.95,-140),(x*.85,-20),(x,80)],2.3,ponta=(.3,.1)) for x in(-60,-20,20,60) if abs(g)>10];p.w=w0;p.hachura((-90,-170),(-86,40),24,16,9,1.2,150);p.fora();return
    if F['cabelo']=='calvo':
        orelhas=[(s_*70,s_) for s_ in(-1,1)];[p.forma([(x,-132),(x+s_*16,-142),(x+s_*22,-124),(x+s_*14,-102),(x,-98)],F['pele'],2.6) for x,s_ in orelhas if p.psi>150]
        k=p.forma([(-60,-80),(-78,-150),(-70,-216),(-34,-250),(0,-257),(34,-250),(70,-216),(80,-150),(62,-80),(30,-40),(-30,-40)],F['pele'],3,sombra=(F['pele_s'],(30,-220),(-80,-120)));p.forma([(-80,-166),(-50,-150),(0,-146),(50,-150),(82,-166),(80,-110),(54,-62),(0,-50),(-54,-62),(-78,-110)],C,2.8);p.w=W
        for j,(y,w) in enumerate(((-144,26),(-112,28),(-84,26))):
            if abs(g)>8:
                p.w=cabelo3(-1,g*.8);[tufo(p,dict(F,estilo=F.get('estilo','liso')),[(x*.9,y-12),(x,y+4),(x*1.06,y+24)],w,C,3,None,3,2.2,fase=f+i) for i,x in enumerate(np.arange(-65,66,26))];p.w=W
            for i in range(6):x=(i-2.5)*26;tufo(p,dict(F,estilo=F.get('estilo','liso')),[(x*.9,y-12),(x,y+4),(x*1.06,y+24)],w,C,3,L if (i+j)%3==0 else None,3,2.2,vento=v*.4,fase=f+i)
        p.w=w0
        if xo_(p)<=72:orelha(p,F,xo_(p))
        return
    if F['cabelo']=='curto':
        xo=rampa(p.psi,{90:-6,125:46,180:80})
        for s_ in(-1,1):
            if (s_>0 and xo>72) or (s_<0 and p.psi>168):p.forma([(s_*70,-132),(s_*86,-142),(s_*92,-124),(s_*84,-102),(s_*70,-98)],F['pele'],2.6)
        p.forma([(-62,-90),(-76,-150),(-60,-220),(0,-250),(60,-220),(78,-150),(64,-90),(34,-38),(-34,-38)],C,3);p.w=W
        for j,(y,w) in enumerate(((-228,30),(-190,34),(-150,34),(-112,30))):
            if abs(g)>8:
                p.w=cabelo3(-1,g*.8)
                for i in range(6):x=(i-2.5)*(20+5*j if j<3 else 26);(j==0 and F.get('chapeu') in COBRE) or tufo(p,F,[(x*.7,y-16),(x*1.1,y+14),(x*1.32+3*math.sin(i*3+j),y+40+8*((i+j)%2))],w,C,3,L if (i+j)%3==1 else None,3,2.2,vento=v*.5,fase=f+i+3)
                p.w=W
            for i in range(6):x=(i-2.5)*(20+5*j if j<3 else 26);(j==0 and F.get('chapeu') in COBRE) or tufo(p,F,[(x*.7,y-16),(x*1.1,y+14),(x*1.32+3*math.sin(i*3+j),y+44+8*((i+j)%2))],w,C,3,L if (i+j)%3==0 else None,3,2.2,vento=v*.5,fase=f+i)
        p.w=w0
        if xo<=72:orelha(p,F,xo)
        return
    p.forma([(0,-264),(-58,-248),(-94,-190),(-98,-100),(-86,-10),(0,20),(88,-10),(100,-100),(94,-190),(56,-248)],C,3.2);p.w=W
    if abs(g)>8:
        p.w=cabelo3(-1,g*.8)
        for i,x in enumerate((-60,-20,22,60)):mecha(p,[(x*.12+4,-256),(x*.8,-214),(x*1.08,-130),(x*.98,-50),(x*1.1,30),(x*.96,80+9*(i%2))],40,C if i%2 else mix(C,(20,10,8),.3),5,L if i%3 else None,4,2.6,vento=v,fase=f+i*.7,raiz=.3,pontas=2,cad=sim(p,'h%d'%(i*2)))
        p.w=W
    for i,x in enumerate((-86,84,-62,60,-36,36,-10,14)):mecha(p,[(x*.12+4,-256),(x*.8,-214),(x*1.08,-130),(x*.98,-50),(x*1.14,30),(x*1.0,84+10*(i%2))],40,C if i>1 else mix(C,(20,10,8),.3),5,L if i%3 else None,4,2.6,vento=v,fase=f+i*.9,raiz=.3,pontas=2,cad=sim(p,'h%d'%i))
    p.w=w0
LUZ=dict(dir=(1.,-.55),sombra=(34,10,44),fs=120,brilho=(255,236,200),fb=130)
def desenhar(c,q,F,semente=0,ossos=False,malha=False,luz=LUZ):
    """desenha o personagem e acende: sombra de volume do lado oposto a luz, contorno claro do lado da luz"""
    ex,ey=F.get('escala',(1.,1.))
    if (ex,ey)!=(1.,1.):
        c.save();c.translate(q['x'],q['y']);c.scale(ex,ey);c.translate(-q['x'],-q['y']);p=desenhar(c,q,{**F,'escala':(1.,1.)},semente,ossos,malha,luz);c.restore();return p
    if malha or ossos or not luz:return _desenha(c,q,F,semente,ossos,malha)
    g=skia.PictureRecorder();R=skia.Rect.MakeLTRB(-900,-900,900,500);p=_desenha(g.beginRecording(R),q,F,semente);f=g.finishRecordingAsPicture();dx,dy=luz['dir'];B=skia.BlendMode;c.saveLayer(R,None);c.drawPicture(f)
    def faixa(ox,oy,s,co,a,modo):
        c.saveLayer(R,skia.Paint(BlendMode=modo,Alpha=int(a)));c.saveLayer(R,skia.Paint(ColorFilter=skia.ColorFilters.Blend(cor(co),B.kSrcIn)));c.drawPicture(f);c.restore()
        c.saveLayer(R,skia.Paint(BlendMode=B.kDstOut,ImageFilter=skia.ImageFilters.Blur(s,s)));c.translate(ox,oy);c.drawPicture(f);c.restore();c.restore()
    faixa(24*dx,24*dy,13,luz['sombra'],luz['fs'],B.kSrcATop);faixa(-6*dx,-6*dy,3,luz['brilho'],luz['fb'],B.kSoftLight);c.restore();return p
def _perna(K,B,r,ex=0):
    """da saia no joelho ate a barra reta, que abre em sino quando a perna esta em pe"""
    d=B-K;L=np.linalg.norm(d);u=d/(L+1e-6);n=np.array([-u[1],u[0]]);v=max(0,u[1]);h=24+(16+ex)*v**2;H=B+u*(23-3*v)
    return unary_union([cap(K,K+u*min(L,8),r,r),cap(K,B,r*.9,21),Polygon([K+n*r,K-n*r,K*.45+H*.55-n*(r*.62+h*.38),H-n*h,H+n*h,K*.45+H*.55+n*(r*.62+h*.38)]).buffer(0)]).buffer(0)
def _desenha(c,q,F,semente=0,ossos=False,malha=False):
    p=Pena(c,semente);p.barra=F.get('barra',mix(F['manto'],F['man_s'],.2));ouro=F.get('ouro',(204,158,84));p.malha=malha;q=q if 'sim' in q else assenta(q);p.sim=q['sim'];q=humor(F,q);J=esqueleto(q);EC=ESC*F.get('cab_e',1.);T=J['T'];psi=p.psi=J['psi'];tr=psi>116;fp_=0. if tr else float(q['perfil']) if 'perfil' in q else float(psi+q['giro']*20>57);c.save();c.translate(q['x'],q['y']);c.scale(float(q['lado'])*J['lado'],1);c.rotate(q['rot'])
    pele=F['pele'];dk=mix(F['tunica'],F['tun_s'],.35)
    def obj(l):
        if q['obj_'+l]>.5:M=J['pulso_'+l]+rot([(9,4)],J['mang_'+l])[0];objeto(p,int(q['obj_'+l]),M,q,l,J)
    baixo={'longo':52,'veu':50}.get(F['cabelo'],44)*ESC
    def perto(l):
        g=math.radians(J['mang_'+l]);P=J['pulso_'+l]+np.array([math.cos(g),math.sin(g)])*30;return min(P[1],J['pulso_'+l][1])<J['cabeca'][1]+baixo and abs(P[0]-J['cabeca'][0]-10)<92
    def cam(l):
        if l=='t' and psi>62:return False
        return q['cam_'+l]>.5 or (l=='t' and not tr and q['mao_t'][0]<96 and q['mao_t'][1]<70)
    def braco(l,parte='tudo'):
        O,Co,M=J['ombro_'+l],J['cotovelo_'+l],J['pulso_'+l];colo=int(q['obj_'+l])==9;_=None if colo else obj(l);p.re(30+(l=='t'));cc=mix(F['tunica'],F['tun_s'],.06 if l=='t' and cam(l) else .1)
        mao(p,M[0],M[1],F,J['mang_'+l],q['dedos_'+l]);manga(p,O,Co,M,cc,F['tun_s'],J['tor'] if l=='t' and cam(l) else None,parte,q['vento'],J['mang_'+l],J['cabeca'][1]+baixo-16);_=None if p.malha or tr and l=='t' and 0 else estampa(p,F,malha_braco(O,Co,M),'braco');_=obj(l) if colo else None
    def cabelo_atras():
        c.save();c.translate(*map(float,J['cabeca']));c.rotate(float(q['cab']+J['ang']*.35));c.scale(EC,EC);p.re(1);MOLDE[0]=molde(F,psi,fp_>.5)
        if fp_>0:c.save();c.translate(0,q['inclina']*10);perfil_tras(p,F,q['cabelo'],q['t']*2.2);c.restore()
        if fp_<1:
            if fp_>0:c.saveLayerAlpha(None,int(255*(1-fp_)))
            c.save();c.translate(-q['giro']*34,0);cabelo_tras(p,F,q['cabelo'],q['t']*2.2);c.restore()
            if fp_>0:c.restore()
        MOLDE[0]=None;c.restore()
    if not tr:
        if F.get('aureola'):c.save();c.translate(*map(float,J['cabeca']));c.scale(EC,EC);aureola(p,F,q['t']);c.restore()
        asas(p,F,J,q,'tf');cabelo_atras();a_,b_=T([(4,10)])[0],J['cabeca'];x_=rampa(psi,{0:-1,35:4,90:-16,116:-20});e_=1-.18*max(0,1-psi/35);p.forma([a_+[x_-26*e_,4],b_+[x_-22*e_-suave(psi,38,62)*26,-70-26*suave(psi,38,62)],b_+[x_+30*e_-4*(1-e_)/.18,-60],a_+[x_+24*e_,4]],mix(F['pele'],F['pele_s'],.55),2.8)
    if tr and F.get('aureola'):c.save();c.translate(*map(float,J['cabeca']));c.scale(EC,EC);aureola(p,F,q['t']);c.restore()
    if not tr and not cam('t'):braco('t')
    p.re(3)
    for l,e in(('t',.6),('f',.08)):pe(p,J['tornozelo_'+l],J['joelho_'+l],q['pe_'+l][2],F,e,dedo_pe(q['pe_'+l][2],q['pe_'+l][1]))
    # --- saia: tecido que envolve as duas pernas
    S={}
    for l in 'ft':A,K,Z=J['coxa_'+l],J['joelho_'+l],J['tornozelo_'+l];B=K+(Z-K)*.80+q['sim']['barra_'+l];S[l]=(A,K+q['sim']['barra_'+l]*.15,B)
    desl=np.zeros(2);kp_=suave(psi,40,80)*(1-suave(psi,100,135))
    ab=abs(S['f'][2][0]-S['t'][2][0]);coxas=unary_union([cap(S[l][0],S[l][1],36+7*kp_,31+7*kp_) for l in 'ft']).convex_hull;can=unary_union([_perna(S[l][1],S[l][2],32+6*kp_,F.get('saia',0)+7*kp_) for l in 'ft']);web=can.convex_hull if abs(S['f'][2][1]-S['t'][2][1])<46 else can
    kb=suave(psi,40,80)*(1-suave(psi,100,135));t0_=J['mt'](np.array([(-26,-4),(-54,8),(-64,40),(-54,84),(-56,122),(0,134),(54,122),(50,86),(56,48),(52,12),(26,-4)],float));t0_=t0_*(1-kb)+kb*np.array([(-26,-6),(-46,10),(-55,42),(-46,84),(-50,122),(-2,134),(50,122),(48,90),(55,54),(44,14),(20,-5)],float)
    tor=Polygon(curva(J['T0'](t0_),True,5)).buffer(0)
    J['tor']=tor;g=suaviza(unary_union([tor,coxas,web]),13,4);P=anel(g,6)
    # barra ondulada
    Y=max(S['f'][2][1],S['t'][2][1])+8;P=P+np.c_[np.zeros(len(P)),np.where(P[:,1]>Y,(2.6+min(3.5,abs(q['vel'])*.012))*np.sin(P[:,0]*.16+q['t']*3.2+q['vel']*.0),0)]
    p.re(4);a,b=('f','t') if S['f'][1][0]+S['f'][2][0]<=S['t'][1][0]+S['t'][2][0] else ('t','f');cin=T([(-58,114),(56,114)]);R,Cc=18,25;w=np.linspace(-.12,1.12,Cc)[None,:,None];v=np.linspace(0,1,R)[:,None,None];ld=(w-.5)*2;ex=np.array([1.,0])
    Q0=cin[0]*(1-w)+cin[1]*w;K_=S[a][1]*(1-w)+S[b][1]*w+ld*33*ex;B_=S[a][2]*(1-w)+S[b][2]*w+ld*42*ex+np.array([0,28.]);C1=K_*1.5-(Q0+B_)*.25;G=Q0*(1-v)**2+C1*2*v*(1-v)+B_*v*v;G[...,0]+=(np.sin(w[...,0]*17+q['t']*4.1-v[...,0]*3)*v[...,0]**2*(1.5+min(5,abs(q['vel'])*.014)))
    k=caminho(P);p.forma(P,F['tunica'],0,suave=False,sombra=(F['tun_s'],(44,-200),(-90,-120)));p.pano(G,F['tunica'],F['tun_s'],9,q['t']*1.3,.95,0,True,k,.06)
    if not p.malha:p.risco(P,3.6,fecha=True,suave=False)
    p.dentro(k)
    if not p.malha:estampa(p,F,G);estampa(p,F,malha_tronco(J),'tronco')
    p.mancha(*(S[a][1]*.6+S[a][2]*.4-[34,0]),20,80,F['tun_s'],120,13);m=T([(48,60)])[0];p.mancha(m[0],m[1],13,56,mix(F['tunica'],(255,240,206),.55),80,13)
    bz=anel(g.buffer(-7),7);bz=bz[bz[:,1]>Y-7]
    lb=bz[np.argsort(bz[:,0])]
    if len(lb)>4:xb=np.linspace(lb[0,0],lb[-1,0],14);yb=np.array([lb[np.abs(lb[:,0]-x)<11][:,1].max() if (np.abs(lb[:,0]-x)<11).any() else np.interp(x,lb[:,0],lb[:,1]) for x in xb]);lb=np.c_[xb,gaussian_filter1d(yb,1.3,mode='nearest')]
    if len(lb)>4 and not p.malha:lb=np.vstack([lb[0]-[9,2],lb,lb[-1]+[9,-2]]);p.risco(lb-[0,3],6,p.barra,235,(0,0),n=4);p.risco(lb-[0,10],1.7,p.barra,225,(0,0),n=4)
    ornato(p,F,G,lb if len(lb)>4 else None)
    hx=[S[l][2][0] for l in 'ft']
    for x,y in bz[:0]:p.risco([(x-2,y-2.5),(x+2,y+2.5)],1.7,ouro,230,n=3)
    p.re(5);w0=p.w;p.w=T;lu_=mix(F['tunica'],(255,248,224),.5)
    for E in(([(-34,4),(-22,34),(0,52),(20,56)],[(38,2),(33,28),(16,46)],[(48,24),(45,58),(32,82)],[(-48,40),(-42,72),(-26,96)],[(-6,66),(-4,86),(2,106)],[(26,78),(24,94),(28,108)]) if not tr else ([(-40,20),(-34,60),(-38,106)],[(-12,14),(-10,60),(-12,108)],[(16,16),(16,60),(14,108)],[(42,20),(37,60),(40,106)])):p.dobra(E,1.7,F['tun_s'],lu_,3.6,95,(.35,.5))
    if not tr:p.risco([(-20,2),(4,26),(26,2)],2.6);p.forma([(-22,-6),(24,-6),(16,14),(4,24),(-10,12)],F['pele_s'],2);p.risco([(-25,-5),(-13,15),(4,29),(19,16),(28,-5)],3.4,p.barra,235,(0,0))
    p.forma([(-66,104),(0,112),(62,104),(62,118),(0,126),(-66,118)],F['cinto'],2.6);p.risco([(-56,111),(0,119),(56,111)],1.4,a=170);p.w=w0;p.fora()
    if not tr:
        for i,w in((0,5.4),(1,4.6)):E=q['sim']['cinto'][i];p.risco(E,w,F['cinto'],ponta=(0,0),n=4);p.risco(E-[2,0],1.2,a=180,n=4);p.risco([E[-1]-[3,1],E[-1]+[3,1]],3,F['cinto'],n=3)
    Gt=G
    if not tr:armadura(p,F,J,Gt);peitoral(p,F,J)
    MT_=F.get('manto_t','faixa')
    # --- manto: faixa presa no tronco + queda com fisica
    p.re(6)
    if tr:
        for l in 'ft':braco(l)
        a_,b_=T([(0,8)])[0],J['cabeca'];n_=[a_+[-27,0],a_+[-19,-16],b_+[-19,-60],b_+[19,-60],a_+[19,-16],a_+[27,0]];p.forma(n_,F['pele'],3,sombra=(F['pele_s'],(10,-300),(-22,-268)))
        
        if MT_=='nenhum':
            if F.get('armadura'):armadura(p,F,J,Gt)
        else:
            t0=T([(-50,4),(0,-6),(52,4),(62,40),(60,62),(-66,62),(-64,40)]);k=p.forma(t0,F['manto'],3.6,sombra=(F['man_s'],(40,-220),(-80,-60)));G=q['sim']['capa_c'];k=p.pano(G,F['manto'],F['man_s'],6,q['t'],1.,0);R,Cc=G.shape[:2];p.risco(G[0]+[0,1.5],2.6,ponta=(.1,.1));p.risco(G[0]+[0,6],3.4,F['man_s'],130,(.1,.1))
            if not p.malha:p.risco(np.vstack([G[:,0],G[-1,1:],G[::-1,-1][1:]]),3.6,ponta=(0,0),n=3)
        asas(p,F,J,q)
    elif MT_=='nenhum':pass
    else:
        G=q['sim']['capa'];k=p.pano(G,mix(F['manto'],F['man_s'],.25),F['man_s'],3,q['t'],1.,0);p.dentro(k);p.hachura(tuple(G[1,0]),tuple(G[-1,0]),16,13,6,1.2,140);p.fora()
        if not p.malha:p.risco(np.vstack([G[:,0],G[-1,1:],G[::-1,-1][1:]]),3.4,ponta=(0,0),n=3)
    if not tr and MT_=='faixa':
        p.w=T;k=p.forma([(-24,-10),(-58,4),(-74,40),(-70,84),(-50,104),(-26,110),(10,118),(48,112),(56,92),(34,72),(4,42),(-8,10)],F['manto'],3.6)
        p.dentro(k);p.mancha(-62,70,30,60,F['man_s'],220,12)
        for E in([(-34,-4),(-24,40),(12,84),(50,100)],[(-46,4),(-42,56),(-10,96),(30,112)],[(-50,60),(-40,92),(-20,108)],[(-16,24),(8,68),(46,94)]):p.dobra(E,p.r.uniform(2.,2.8),F['man_s'],mix(F['manto'],(255,232,196),.45),5,150,(.2,.35))
        p.risco([(-15,-12),(1,10),(13,41),(41,69),(66,90)],3,ouro,220,(0,0));p.risco([(-20,-10),(-4,12),(8,46),(37,75),(62,96)],1.2,ouro,200,(0,0))
        p.hachura((-66,50),(-40,104),9,13,5,1.2,150);p.hachura((-30,30),(20,92),10,-9,11,1.1,130);p.fora();p.w=None
    p.re(7)
    if not tr and cam('t'):braco('t')
    if not tr:braco('f')
    if not tr and MT_!='nenhum':
        p.w=lambda P:T(P)+(J['ombro_f']-T([(-44,34)])[0]);K_=curva([(-23,-11),(-40,-12),(-63,2),(-80,34),(-86,72),(-77,80),(-69,72),(-60,81),(-51,71),(-42,72),(-32,56),(-21,38),(-14,18),(-15,2)],True,8);k=p.forma(K_,F['manto'],0);p.risco(K_[12:76],3.2,suave=False,ponta=(.12,.12)) if 0 else None;p.dentro(k);p.mancha(-74,44,20,40,F['man_s'],200,9);[p.dobra(E,2.1,F['man_s'],mix(F['manto'],(255,232,196),.45),4.4,150,(.25,.12)) for E in([(-24,-10),(-50,18),(-60,46),(-61,78)],[(-22,-6),(-38,18),(-45,44),(-51,70)],[(-36,-10),(-64,16),(-74,46),(-77,78)],[(-18,2),(-26,20),(-33,38),(-42,70)])];p.fora();q_=p.W(K_);p.risco(q_[6:80],3.3,suave=False,ponta=(.15,.12))
        if MT_=='capa':p.forma([(-24,-6),(-14,2),(-20,14),(-32,8)],OURO,2.2)
        p.w=None
    if not tr and MT_=='capa':
        p.w=lambda P:T(P)+(J['ombro_t']-T([(44,27)])[0])*.8;k=p.forma([(20,-10),(44,-4),(62,18),(66,44),(54,52),(42,36),(30,14),(16,4)],F['manto'],3);p.dentro(k);[p.dobra(E,1.9,F['man_s'],mix(F['manto'],(255,232,196),.45),3.4,130,(.2,.4)) for E in([(28,-2),(46,16),(54,46)],[(38,-2),(56,18),(62,42)])];p.fora();p.w=None
    if not tr and not malha:
        c.save();c.clipPath(caminho(np.array(J['tor'].buffer(-1).exterior.coords)),skia.ClipOp.kIntersect,True);h_=J['cabeca'];p.mancha(h_[0]+4,h_[1]+16,72,46 if F['barba'] else 34,(38,14,22),120,11);c.restore()
    p.re(8)
    c.save();c.translate(*map(float,J['cabeca']));c.rotate(float(q['cab']+J['ang']*.35));c.scale(EC,EC);MOLDE[0]=molde(F,psi,fp_>.5)
    if tr:costas_cabeca(p,F,q['cabelo'],q['t']*2.2);chapeu(p,F)
    else:
        def tq():
            g_=gira(q['giro'],q['inclina']);m_=mapa('rosto',psi);p.g=g_;p.w=lambda P:m_(g_(P));cabeca(p,F,q['piscar'],q['olhar'],q['cabelo']*.5,q['t'],q['boca'],q['sorriso'],q['palp'],q['sob_alt'],q['sob_ang'],q['larg'],q['giro'],q['lagrima']);p.re(9);p.w=g_;cabelo_frente(p,F,q['cabelo'],q['t']*2.2);_=galo(p,F,q.get('galo',1.)) if F.get('galo') else None;p.w=None;c.save();c.translate(q['giro']*34,q['inclina']*12);chapeu(p,F);_=fone(p) if F.get('fone') else None;c.restore()
        def pf():c.save();c.translate(0,q['inclina']*10);perfil_frente(p,F,q['piscar'],q['olhar'],q['cabelo'],q['t']*2.2,q['boca'],q['sorriso'],q['palp'],q['sob_alt'],q['sob_ang'],q['larg'],q['lagrima']);chapeu(p,F,True);c.restore()
        if fp_<1:tq()
        if fp_>0:c.saveLayerAlpha(None,int(255*fp_));pf();c.restore()
    MOLDE[0]=None;c.restore()
    for l in 'tf':
        if (cam(l) or l=='t' and psi>62) and perto(l) and not tr:braco(l,'ante')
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
        c.rotate(float(np.clip((q['ang_'+l]+6)*.5,-40,10)))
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
    elif k>=10:
        if k in(10,11):c.rotate(-q['rot']+float(q['ang_'+l])*.35+(8 if k==10 else 0))
        p.fogo=q.get('fogo',0);objeto2(p,k,q,l)
    c.restore()
# ================= FISICA =================
class Pano:
    """malha massa-mola (verlet): linhas x colunas, fileira 0 presa ao corpo"""
    def __init__(s,X,massa=1.):s.X=X.copy();s.O=X.copy();s.dv=np.linalg.norm(np.diff(X,axis=0),axis=2);s.dh=np.linalg.norm(np.diff(X,axis=1),axis=2) if X.shape[1]>1 else None
    def passo(s,topo,h,vento,t,chao,arr=2.3,rig=.0,forma=None,gr=0.,xmax=None):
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
        if C>1 and abs(gr)<40:
            X=s.X;dv=s.dv[:,:1]
            for a in range(1,R):# cada fileira fica abaixo da anterior (sem enrolar)
                X[a,:,1]=np.maximum(X[a,:,1],np.minimum(X[a-1,:,1]+s.dv[a-1]*.55,chao))
            for a in range(1,R):# pano que encosta no chao amontoa, nao escorre
                g=np.clip((X[a,:,1].mean()-chao+26)/26,0,1);m0=X[a,:,0].mean()-X[a-1,:,0].mean();X[a:,:,0]-=(m0-np.clip(m0,-5,5))*g
            dx=np.diff(X[1:,:,0],axis=1);m=X[1:,:,0].mean(1,keepdims=True);dx=np.maximum(dx,s.dh[1:]*.72);x=np.c_[np.zeros((R-1,1)),np.cumsum(dx,1)];X[1:,:,0]=x-x.mean(1,keepdims=True)+m
            if xmax is not None:
                ex=np.maximum(0,X[1:,-1,0]-xmax-np.arange(1,R)*.4)[:,None];X[1:,:,0]-=ex;s.O[1:,:,0]-=ex*.6
        s.X[...,1]=np.minimum(s.X[...,1],chao)
def _topo(J,k):
    T=J['T'];return T([(x,44+abs(i-2)*0) for i,x in enumerate(np.linspace(-74,-34,5))]) if k=='capa' else T([(x,58) for x in np.linspace(-64,60,11)]) if k=='capa_c' else T([(24,121),(33,121)])
def _novo(J,k):
    t=_topo(J,k);R,L,ab={'capa':(14,158,1.25),'capa_c':(14,170,1.12),'cinto':(7,62,1.)}[k];m=t.mean(0);return np.array([np.c_[m[0]+(t[:,0]-m[0])*(1+(ab-1)*i/(R-1)),t[:,1]+L*i/(R-1)*(1 if k!='cinto' else np.array([1,.8]))] for i in range(R)])
_K=[k for k,_ in CADEIAS];_R=np.array([v for _,v in CADEIAS]);_u=np.linspace(0,1,7)[None,:]*np.ones((len(_K),1));_fixo=np.array([k[0] in 'tf' for k in _K])[:,None]
_rig=np.where(_fixo,np.where(_R[...,1]<-150,4000,np.interp(_R[...,1],[-150,90],[900,60])),np.interp(_u,[0,1],[1500,80]));_rig=np.where(np.array([k[0]=='b' for k in _K])[:,None],np.interp(_u,[0,1],[2600,260]),_rig);_solto=np.clip(1-_rig/1500,0,1)
def _cab(J,q):g=math.radians(q['cab']+J['ang']*.35);M=np.array([[math.cos(g),-math.sin(g)],[math.sin(g),math.cos(g)]])*ESC;return M,J['cabeca']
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
            for k,p in pan.items():p.X-=ve*h;p.O-=ve*h;p.passo(T0[k]*(1-z)+Tp[k]*z,h,ar*.8+math.sin(tt*1.3)*14,tt,ch if k!='cinto' else min(ch,J['coxa_f'][1]+34+max(0,min(60,(J['joelho_t'][1]-J['coxa_t'][1])))),(1.9 if k!='cinto' else 1.2),gr=q['rot'],rig=.0007 if k!='cinto' else 0.,forma=_novo(J,k) if i==0 else p.forma,xmax=max(Tp[k][-1][0],J['quadril'][0]-30)+3 if k=='capa' else None);p.forma=_novo(J,k) if i==0 else p.forma
        lim=np.interp(_R[...,1],[-150,90],[4,46]);lim=np.where(_fixo,lim,_u*40);lim=np.where(np.array([k[0]=='b' for k in _K])[:,None],_u*15,lim);nrm=np.linalg.norm(D,axis=2)+1e-6;D=D*(np.tanh(nrm/(lim+1e-3))*(lim+1e-3)/nrm)[...,None]
        for l in 'ft':
            vb=(Bt[l]-B0[l])*fps;ab=np.clip((vb-vB[l])*fps,-9000,9000);x,v=b[l]
            for i in range(sub):v=v+(-x*420-v*19-ab*.55+np.array([ar*2.4,0]))*h;x=x+v*h
            x=np.clip(x,-22,22);x[1]=min(x[1],max(0,-14-Bt[l][1]-24));b[l]=[x,v]
        ap=(J['pulso_t']+e-P0-e0)[0]*fps
        for i in range(sub):pe_[1]+=(-60*pe_[0]-3.2*pe_[1]-(ap-0)*.9)*h;pe_[0]+=pe_[1]*h
        ant=(W,e,Bt,Tp,J['pulso_t'],vw,{l:(Bt[l]-B0[l])*fps for l in 'ft'})
        if n>=assentar:
            s={k:D[i]@M/ESC**2 for i,k in enumerate(_K)};s.update(capa=pan['capa'].X.copy(),capa_c=pan['capa_c'].X.copy(),cinto=[pan['cinto'].X[:,i].copy() for i in(0,1)],barra_f=b['f'][0],barra_t=b['t'][0],pend=float(np.clip(pe_[0],-28,28)));q=dict(q);q['sim']=s;q['cabelo']=float(np.mean([s['f1'][-1,0],s['t2'][-1,0]]));o.append(q)
    return o
def assenta(q):return simula([q],assentar=40)[0]
INERCIA=dict(volta=(5,.8),quadril=(8,.75),tronco=(5.5,.62),curva=(4.6,.55),ombros=(5,.6),cab=(4.2,.5),cab_x=(5,.6),cab_y=(6,.6),giro=(4.6,.68),inclina=(4.6,.68),mao_f=(6.2,.62),mao_t=(6.2,.62),ang_f=(5,.5),ang_t=(5,.5),dedos_f=(np.array([6.5,6,5.5,5,6,5.5]),.6),dedos_t=(np.array([6.5,6,5.5,5,6,5.5]),.6),sob_alt=(8,.7),sob_ang=(8,.7),sorriso=(7,.8),palp=(8,.8),olhar=(12,.9))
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
        add('braco',[T([(0,14)])[0],T([(-22 if l=='f' else 22,18)])[0],J['ombro_'+l],J['cotovelo_'+l],J['cotovelo_'+l]*.5+J['pulso_'+l]*.5,J['pulso_'+l]]);an=J['mang_'+l];d=q['dedos_'+l];W=lambda P:rot(P,an)+J['pulso_'+l];z=lambda a:np.array([math.cos(a),math.sin(a)])
        for i in range(4):b=np.array([15.5-abs(i-1.2)*.9,-7.6+i*5.1]);k=d[i];a0=math.radians((i-1.5)*14*d[5]+k*56);a1=a0+math.radians(k*92);a2=a1+math.radians(k*58);L=[11.5,13,12,9.5][i];m=b+z(a0)*L*(1-.4*k);n=m+z(a1)*L*.5;e=n+z(a2)*L*.38;add('mao',W([(0,0),b,m,n,e]))
        k=d[4];a0=math.radians(-68*(1-k)+30*k-12*d[5]);b=np.array([3.,-7]);m=b+z(a0)*10;n=m+z(a0+.4)*5;add('mao',W([(0,0),b,m,n,n+z(a0+.8)*4]))
        A=J['tornozelo_'+l];g=q['pe_'+l][2];add('perna',[J['quadril'],J['coxa_'+l],J['joelho_'+l],A,A+rot([(20,14)],g)[0],A+rot([(20,14)],g)[0]+rot([(16,0)],g+dedo_pe(g,q['pe_'+l][1]))[0]]);add('perna',[A,A+rot([(-10,14)],g)[0]])
    tr=lados(q['volta'])[0]>116
    for k,R in CADEIAS:
        if (k[0]=='h')!=tr and k[0] in 'htfb':continue
        if k[0] in 'vw':continue
        ps=J['psi'];z=k[0]
        if z=='b':R=mapa('rosto',ps)(R)
        elif z=='h':R=gira3(R,casca(R),(ps-180)*.8)[0]
        else:R=gira3(R,casca(R,-1 if z=='t' else 1),ps-35)[0]
        add('cabelo' if k[0]!='b' else 'barba',H(R+q['sim'][k]))
    for j in range(0,q['sim']['capa'].shape[1]):add('manto',q['sim']['capa_c' if tr else 'capa'][:,j*(2 if tr else 1)])
    for i in(0,1):add('cinto',q['sim']['cinto'][i])
    if not tr:
        w=gira(q['giro'],q['inclina']);mr=mapa('rosto',J['psi']);f=lambda P:H(mr(w(np.array(P,float))));A=q['sob_ang']*9;h=-q['sob_alt']*11;o=q['boca']*20;s=q['sorriso']*5
        for P in([(17,-153+h-A),(2,-159+h-A*.4),(-18,-158+h+A*.4),(-34,-146+h+A)],[(40,-154+h-A),(54,-161+h-A*.4),(68,-156+h+A*.4),(76,-146+h+A)],[(-28,-126),(-6,-137),(16,-126),(-6,-118),(-28,-126)],[(37,-128),(52,-138),(68,-127),(52,-120),(37,-128)],[(33,-146),(40,-120),(52,-93),(30,-87)],[(6,-60-s),(18,-60),(31,-58),(44,-60),(54,-61-s),(45,-50+o),(30,-46+o),(15,-50+o),(6,-60-s)],[(-60,-90),(-40,-40),(20,-12+o*.6),(58,-34),(76,-90)]):add('rosto',f(P))
    return B
COR=dict(coluna=(255,214,64),braco=(80,220,255),mao=(120,255,170),perna=(255,140,90),cabelo=(214,140,255),barba=(255,150,210),manto=(255,92,92),cinto=(255,230,170),rosto=(255,255,255))
def desenha_ossos(c,J,q):
    for g,a,b in ossos(q):
        d=b-a;L=np.linalg.norm(d)
        if L<.8:continue
        n=np.array([-d[1],d[0]])/L*min(6,max(1.1,L*.13));P=caminho([a,a+d*.2+n,b,a+d*.2-n]);c.drawPath(P,skia.Paint(AntiAlias=True,Color=cor(COR[g],225)));c.drawPath(P,skia.Paint(AntiAlias=True,Color=cor((10,16,24)),Style=skia.Paint.kStroke_Style,StrokeWidth=.6))
        c.drawCircle(float(a[0]),float(a[1]),min(3.6,1+L*.06),skia.Paint(AntiAlias=True,Color=cor((255,255,255),230)))
