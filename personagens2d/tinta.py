# Motor de desenho a nanquim: traco variavel, tremor de mao, hachura
import skia,numpy as np
TINTA=(22,16,14)
def cor(c,a=255):return skia.Color(int(c[0]),int(c[1]),int(c[2]),int(a))
def mix(a,b,t):return tuple(np.array(a)*(1-t)+np.array(b)*t)
_PS={}
def _pesos(n):# pesos da curva de Catmull-Rom, calculados uma vez por numero de passos
    if n not in _PS:t=np.linspace(0,1,n,endpoint=False);_PS[n]=.5*np.stack([-t+2*t**2-t**3,2-5*t**2+3*t**3,t+4*t**2-3*t**3,-t**2+t**3],1)
    return _PS[n]
def curva(P,fecha=False,n=10):
    P=np.asarray(P,float)
    if fecha:Q=np.vstack([P[-1],P,P[0],P[1]])
    else:Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]])
    m=len(Q)-3;G=Q[np.arange(m)[:,None]+np.arange(4)];o=np.einsum('nk,mkd->mnd',_pesos(n),G).reshape(-1,2)
    return o if fecha else np.vstack([o,Q[-2]])
MOLDE=[None]# deformacao suave aplicada a tudo que a cabeca desenha: da a cada pessoa o seu formato de rosto
def ponto(x,y):
    if MOLDE[0] is None:return float(x),float(y)
    a=MOLDE[0](np.array([[x,y]],float))[0];return float(a[0]),float(a[1])
class sem_molde:
    def __enter__(s):s.v=MOLDE[0];MOLDE[0]=None
    def __exit__(s,*a):MOLDE[0]=s.v
def caminho(p,fecha=True):
    if MOLDE[0] is not None:p=MOLDE[0](np.asarray(p,float))
    k=skia.Path();k.addPoly([skia.Point(a,b) for a,b in np.asarray(p,float).tolist()],bool(fecha));return k
_T=np.random.default_rng(77).normal(0,1,(997,128))
def ruido(S,k,passo=22.):
    return np.interp((S/passo)%127,np.arange(128),_T[k%997])
class Pena:
    def __init__(s,cv,seed=0,esc=1.):s.c=cv;s.r=np.random.default_rng(seed);s.e=esc;s.w=None;s.k=seed*131;s.semente=seed;s.malha=False;s.nv=0;s.nt=0
    def re(s,sec):s.k=s.semente*131+sec*61;s.r=np.random.default_rng(s.semente*100+sec)
    def W(s,P):
        P=np.asarray(P,float)
        return P if s.w is None else s.w(P)
    def risco(s,P,w=2.2,c=TINTA,a=255,ponta=(.15,.15),fecha=False,trem=.35,suave=True,n=10):
        p=curva(s.W(P),fecha,n) if suave else np.asarray(P,float)
        if fecha:p=np.vstack([p,p[:3]])
        m=len(p);d=np.gradient(p,axis=0);L=np.linalg.norm(d,axis=1)+1e-6;N=np.c_[-d[:,1],d[:,0]]/L[:,None];s.k+=1;s.nv+=m*2;s.nt+=m*2-2;AC=np.cumsum(L);p=p+N*(ruido(AC,s.k*7)*trem)[:,None];u=np.linspace(0,1,m)
        W=w*(1+.2*ruido(AC,s.k*7+3,34.))
        if not fecha:W=W*np.clip(np.minimum(u/max(ponta[0],1e-3)*.85+.15 if ponta[0] else 1,(1-u)/max(ponta[1],1e-3)*.95+.05 if ponta[1] else 1),0,1)
        else:W=W*(1+.28*N[:,1]*np.sign(np.sum(p[:-1,0]*p[1:,1]-p[1:,0]*p[:-1,1])))
        if s.malha:s.c.drawPath(caminho(p,False),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.7,Color=cor((120,235,255),70)));return p
        W=np.maximum(W,.25)/2;q=np.vstack([p+N*W[:,None],(p-N*W[:,None])[::-1]]);s.c.drawPath(caminho(q),skia.Paint(AntiAlias=True,Color=cor(c,a)))
        return p
    def forma(s,P,fill,w=2.6,suave=True,sombra=None,trem=.35,contorno=TINTA,n=10):
        p=curva(s.W(P),True,n) if suave else np.asarray(P,float);s.nv+=len(p);s.nt+=len(p)-2;k=caminho(p)
        if s.malha:
            s.c.drawPath(k,skia.Paint(AntiAlias=True,Color=cor((12,26,36),235)));m=len(p);z=[]
            for i in range(m//2):z+=[p[i],p[m-1-i]]
            s.c.drawPath(caminho(z,False),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.8,Color=cor((60,205,240),120)));s.c.drawPath(k,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.3,Color=cor((150,245,255),230)));return k
        pt=skia.Paint(AntiAlias=True,Color=cor(fill))
        if sombra:
            c2,a,b=sombra;pt.setShader(skia.GradientShader.MakeLinear([skia.Point(*a),skia.Point(*b)],[cor(fill),cor(c2)]))
        s.c.drawPath(k,pt)
        if w:s.risco(p,w,contorno,fecha=True,suave=False,trem=trem)
        return k
    def dobra(s,E,w=2.2,esc=(60,30,30),lu=(255,240,210),off=4.,a=120,ponta=(.15,.45)):
        """prega de tecido: faixa de sombra de um lado, luz do outro e o traco no meio"""
        q=curva(s.W(E),n=8);d=np.gradient(q,axis=0);N=np.c_[-d[:,1],d[:,0]]/(np.linalg.norm(d,axis=1)[:,None]+1e-6)
        if not s.malha:s.risco(q+N*off,w*3.6,esc,a,(.35,.4),suave=False);s.risco(q-N*off*.8,w*1.7,lu,a*.55,(.4,.5),suave=False)
        s.risco(q,w,ponta=ponta,suave=False)
    def dentro(s,k):s.c.save();s.c.clipPath(k,skia.ClipOp.kIntersect,True)
    def fora(s):s.c.restore()
    def hachura(s,A,B,n,dx,dy,w=1.1,a=150,c=TINTA,curv=0.):
        for i in range(n):
            t=(i+.5+s.r.normal(0,.18))/n;x=A[0]+(B[0]-A[0])*t;y=A[1]+(B[1]-A[1])*t;k=s.r.uniform(.6,1.15);s.risco([(x,y),(x+dx*k*.5+curv,y+dy*k*.5),(x+dx*k,y+dy*k)],w,c,a,(.1,.6),n=5)
    def mancha(s,x,y,rx,ry,c,a=90,bl=4):
        if s.malha:return
        x,y=ponto(*s.W([(x,y)])[0]);s.c.drawOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),skia.Paint(AntiAlias=True,Color=cor(c,a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl)))

    def pano(s,G,claro,escuro,dobras=5,fase=0.,forca=1.,contorno=3.2,linhas=True,recorte=None,luz=.0):
        """malha de tecido: G[linha,coluna]=(x,y). Sombreia cada vertice pela dobra e risca os vales"""
        R,C=G.shape[:2];s.nv+=R*C;s.nt+=(R-1)*(C-1)*2;u=np.linspace(0,1,C)[None,:];v=np.linspace(0,1,R)[:,None]
        borda=np.vstack([G[0],G[1:,-1],G[-1,::-1][1:],G[1:-1,0][::-1]])
        if recorte is None:recorte=caminho(curva(borda,True,3))
        if s.malha:
            s.c.save();s.c.clipPath(recorte,skia.ClipOp.kIntersect,True);pt=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.8,Color=cor((60,205,240),150))
            for i in range(R):s.c.drawPath(caminho(G[i],False),pt)
            for j in range(C):s.c.drawPath(caminho(G[:,j],False),pt)
            for i in range(R-1):s.c.drawPath(caminho([z for j in range(C) for z in((G[i,j]),(G[i+1,j]))],False),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.5,Color=cor((60,205,240),90)))
            s.c.restore();return recorte
        f=.5+.5*np.cos(2*np.pi*dobras*(u+.012*np.sin(v*5+fase))+.6);f=f**.8;am=np.clip(.25+v*1.1,0,1)*forca;L=np.clip((1-am*.62*(1-f))*(.62+.5*u)+luz-.10*(1-v),0,1.12)
        a,b=np.array(claro,float),np.array(escuro,float);K=np.clip(b+(a-b)*L[...,None],0,255).astype(int);P=[skia.Point(float(x),float(y)) for x,y in G.reshape(-1,2)];cs=[skia.Color(int(x),int(y),int(z)) for x,y,z in K.reshape(-1,3)]
        I=[k for i in range(R-1) for j in range(C-1) for k in(i*C+j,i*C+j+1,i*C+C+j,i*C+j+1,i*C+C+j+1,i*C+C+j)]
        s.c.save();s.c.clipPath(recorte,skia.ClipOp.kIntersect,True);s.c.drawPath(recorte,skia.Paint(AntiAlias=True,Color=cor(mix(escuro,claro,.5))));s.c.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,P,P,cs,I),skia.Paint(AntiAlias=True),skia.BlendMode.kDst)
        if linhas:
            for d in range(dobras):
                x=(d+.5-.6/6.283)/dobras*(C-1);j=int(min(max(x,0),C-1.001));w=x-j;q=G[:,j]*(1-w)+G[:,j+1]*w;i0=int(R*(.12+.22*((d*7)%5)/5));s.risco(q[i0:],2.6 if d%2 else 2.,a=225,ponta=(.55,.02),n=3)
        s.c.restore();return recorte
