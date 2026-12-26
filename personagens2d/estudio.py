"""Estudio dos episodios: camera 2D com camadas em profundidade, cenarios em nanquim, luz de contorno, textos e legenda."""
import os
from movimentos import *
from personagens import *
from rig import LUZ
AQ=os.path.dirname(os.path.abspath(__file__));W,H=1080,1920;YH=-150.
_tf=skia.Typeface.MakeFromFile(AQ+'/fonte/Baloo2-ExtraBold.ttf')
LIN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
class Cam:
    """x,y no mundo e zoom; p=profundidade da camada (1 = plano dos atores)"""
    def __init__(s,x,y,z,tx=0,ty=0):s.x,s.y,s.z,s.tx,s.ty=x,y,z,tx,ty
    def poe(s,c,p=1.):z=1+(s.z-1)*p if p<=1 else s.z*p;c.translate(W/2+s.tx,H/2+s.ty+(YH-s.y)*s.z);c.scale(z,z);c.translate(-s.x*(p if p<1 else 1),-YH)
    def tela(s,x,y):return W/2+s.tx+(x-s.x)*s.z,H/2+s.ty+(y-s.y)*s.z
def camada(x0,y0,x1,y1,f,e=1.6,sem=1):
    s=skia.Surface(int((x1-x0)*e),int((y1-y0)*e));c=s.getCanvas();c.scale(e,e);c.translate(-x0,-y0);f(c,Pena(c,sem),np.random.default_rng(sem));return s.makeImageSnapshot(),x0,y0,e
def tenda(p,x,y,k,a,b,r):
    T=lambda L:[(x+u*k,y+v*k) for u,v in L]
    q=p.forma(T([(-70,0),(-6,-92),(4,-92),(74,0)]),a,2.6,suave=False,sombra=(b,(x+20*k,y-90*k),(x-60*k,y)));p.dentro(q)
    for u in(-44,-20,26,50):p.risco(T([(u*.05,-92),(u*.6,-44),(u,0)]),1.5,b,220)
    p.fora();p.forma(T([(-16,0),(0,-58),(18,0)]),mix(b,(20,12,16),.6),2,suave=False);p.risco(T([(-1,-90),(-1,-116)]),2.4);p.forma(T([(0,-116),(24,-109),(0,-101)]),(176,60,48),1.6,suave=False)
def pedra(p,x,y,k,cor_=(168,146,120),e=(104,86,86),r=None):
    T=lambda L:[(x+u*k,y+v*k) for u,v in L];q=p.forma(T([(-62,2),(-66,-22),(-44,-48),(-8,-60),(34,-50),(60,-26),(64,2)]),cor_,3,sombra=(e,(x+30*k,y-60*k),(x-50*k,y)));p.dentro(q);p.risco(T([(-20,-58),(-12,-36),(-28,-14)]),2,e,230);p.risco(T([(30,-50),(22,-30),(34,-8)]),1.8,e,220);p.mancha(x+16*k,y-46*k,22*k,8*k,(226,206,172),130,5);p.hachura((x-58*k,y-26*k),(x-24*k,y-6*k),8,10*k,12*k,1.2,130);p.fora()
def vale():
    """Vale de Ela de dia: dois acampamentos, um de cada lado"""
    def ceu(c,p,r):
        c.drawRect(skia.Rect.MakeLTRB(-1400,-2700,1400,200),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,-1500),skia.Point(0,-120)],[cor((64,132,176)),cor((150,196,200)),cor((250,224,170))],[0,.6,1])))
        c.drawCircle(420,-760,380,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(420,-760),380,[cor((255,240,190),230),cor((255,226,160),90),cor((255,220,150),0)],[0,.4,1])));c.drawCircle(420,-760,58,skia.Paint(AntiAlias=True,Color=cor((255,248,220))))
        for x,y,k in((-560,-900,1.3),(120,-1080,1.),(760,-560,1.2),(-120,-560,.8),(-900,-520,1.)):
            P=[(x-150*k,y),(x-120*k,y-36*k),(x-70*k,y-44*k),(x-30*k,y-84*k),(x+34*k,y-78*k),(x+66*k,y-42*k),(x+120*k,y-40*k),(x+150*k,y),(x,y+12*k)];q=p.forma(P,(252,246,230),2.4,contorno=(96,110,130),sombra=((196,206,212),(0,y-80*k),(0,y+12*k)));p.dentro(q);p.risco([(x-90*k,y-22*k),(x-20*k,y-34*k),(x+40*k,y-24*k)],2,(150,166,178),160);p.fora()
    def longe(c,p,r):
        for y,h,co,e_ in((-150,210,(146,164,160),3),(-140,130,(150,152,116),5)):
            x=np.linspace(-1700,1700,60);Y=y-h*(.5+.3*np.sin(x*.0034+e_)+.2*np.sin(x*.009+e_*2));P=np.vstack([np.c_[x,Y],[[1700,60],[-1700,60]]]);c.drawPath(caminho(P),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y-h),skia.Point(0,0)],[cor(co),cor(mix(co,(240,214,160),.5))])));p.risco(np.c_[x,Y],2.4,mix(co,(40,40,50),.65),suave=False)
    def meio(c,p,r):
        for lado in(-1,1):
            x=np.linspace(-1900,1900,80);Y=-150-170*np.clip((lado*x-60)/560,0,1)**.8-12*np.sin(x*.012);co=(186,164,104) if lado<0 else (172,146,92);P=np.vstack([np.c_[x,Y],[[1900,80],[-1900,80]]]);k=caminho(P);c.drawPath(k,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-330),skia.Point(0,-100)],[cor(co),cor(mix(co,(110,84,60),.35))])));p.risco(np.c_[x,Y],3,suave=False)
            for i in range(46):
                X=lado*r.uniform(120,1800);yy=np.interp(X,x,Y)+r.uniform(12,120);p.risco([(X-r.uniform(10,40),yy),(X,yy-4),(X+r.uniform(10,40),yy)],1.6,mix(co,(60,40,30),.6),160)
            for X,k_ in((260,1.),(390,.8),(520,1.15),(690,.9),(850,1.1),(1050,1.)):
                X*=lado;tenda(p,X,np.interp(X,x,Y)+26,k_,(206,184,146) if lado<0 else (168,86,66),(140,112,92) if lado<0 else (104,44,46),r)
            for X in(180,620,960):
                X*=lado;y=np.interp(X,x,Y)+70
                for u,v,R_ in((-16,-40,22),(14,-46,24),(0,-66,22)):p.forma([(X+u+R_*math.cos(a),y+v+R_*.8*math.sin(a)) for a in np.linspace(0,6.283,9,endpoint=False)],(112,126,74),2,sombra=((66,80,58),(X+20,y-80),(X-20,y-20)))
                p.risco([(X,y),(X,y-30)],7,(80,56,44),ponta=(0,0))
    def chao(c,p,r):
        c.drawRect(skia.Rect.MakeLTRB(-1600,-152,3400,900),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,-152),skia.Point(0,600)],[cor((196,164,104)),cor((206,170,112)),cor((150,112,76))],[0,.28,1])));p.risco([(-1600,-151),(3400,-151)],2.4,(110,84,60),suave=False,ponta=(0,0))
        for i in range(420):
            y=-146+700*r.random()**1.8;k=(y+260)/300;x=r.uniform(-1600,3400);w=r.uniform(10,40)*k;p.risco([(x,y),(x+w*.5,y-3*k),(x+w,y+1)],1.7*k,(132,98,66),170,n=4)
        for i in range(150):
            y=-140+640*r.random()**1.5;k=(y+300)/420;x=r.uniform(-1600,3400);z=r.uniform(3,9)*k;p.forma([(x-z*1.4,y),(x-z,y-z),(x+z*.6,y-z*1.1),(x+z*1.5,y),(x,y+z*.4)],(186,166,140),1.5*k,n=4,sombra=((120,100,92),(x+z,y-z),(x-z,y)))
        for i in range(110):
            y=-138+640*r.random()**1.4;k=(y+300)/420;x=r.uniform(-1600,3400)
            for j in range(5):a=r.uniform(-14,14)*k;p.risco([(x+j*3*k,y),(x+j*3*k+a*.4,y-12*k),(x+j*3*k+a,y-r.uniform(16,30)*k)],2.3*k,(126,134,66) if j%2 else (166,150,76),n=4)
    return[(camada(-1400,-2700,1400,200,ceu,1.),.06),(camada(-1700,-520,1700,60,longe,1.4),.22),(camada(-1900,-560,1900,80,meio,1.7),.55),(camada(-1600,-153,3400,900,chao,1.5),1.)]
def fundo(c,cam,L):
    for(im,x,y,e_),p in L:c.save();cam.poe(c,p);c.drawImageRect(im,skia.Rect.MakeXYWH(x,y,im.width()/e_,im.height()/e_),LIN);c.restore()
def ator(c,cam,x,q,F,y=0,e_=1.,sem=1,luz=1,sombra=True,ar=0.,esp=False):
    """personagem com sombra no chao e luz do sol no contorno"""
    ex=F.get('escala',(1,1))[0]
    if sombra:
        c.save();cam.poe(c);k=1/(1+ar/160);w=92*ex*e_*k*(1 if abs(q['rot'])<40 else 2.6);X=x+(-1 if esp else 1)*q['x']*ex+(0 if abs(q['rot'])<40 else -235*ex);c.drawOval(skia.Rect.MakeLTRB(X-w,-9*k,X+w,13*k),skia.Paint(AntiAlias=True,Color=cor((74,44,40),150*k),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,4)));c.restore()
    s=skia.Surface(W,H);d=s.getCanvas();cam.poe(d);d.translate(x,y);d.scale(-e_ if esp else e_,e_);desenhar(d,q,F,sem,luz=None);acende(c,s.makeImageSnapshot(),cam.z*e_*F.get('escala',(1,1))[1],cam.z*e_,luz)
def acende(c,im,z,zc,luz=1):
    """volume, brilho e contorno de sol sobre o desenho pronto. Os desfoques sao feitos em tamanho reduzido: mesmo resultado, muito mais rapido"""
    B=skia.BlendMode;dx,dy=LUZ['dir'];S=skia.Surface(W,H);s=S.getCanvas();s.drawImage(im,0,0)
    def faixa(k,ox,oy,b,co):
        P=skia.Surface(W//k,H//k);p=P.getCanvas();r=skia.Rect.MakeWH(W/k,H/k);p.drawImageRect(im,r,LIN,skia.Paint(ColorFilter=skia.ColorFilters.Blend(cor(co),B.kSrcIn)))
        m=P.makeImageSnapshot();p.drawImage(m,ox/k,oy/k,LIN,skia.Paint(BlendMode=B.kDstOut,ImageFilter=skia.ImageFilters.Blur(b/k,b/k)));return P.makeImageSnapshot()
    T=skia.Rect.MakeWH(W,H);s.drawImageRect(faixa(4,24*dx*z,24*dy*z,13*z,LUZ['sombra']),T,LIN,skia.Paint(BlendMode=B.kSrcATop,Alpha=int(LUZ['fs'])))
    s.drawImageRect(faixa(2,-6*dx*z,-6*dy*z,3*z,LUZ['brilho']),T,LIN,skia.Paint(BlendMode=B.kSoftLight,Alpha=int(LUZ['fb'])))
    if luz:s.drawImageRect(faixa(2,-5*zc,4*zc,1.6*zc,SOL[0]),T,LIN,skia.Paint(BlendMode=B.kPlus,Alpha=SOL[1]))
    if luz:s.drawImage(im,0,0,skia.SamplingOptions(),skia.Paint(BlendMode=B.kDstIn))
    c.drawImage(S.makeImageSnapshot(),0,0)
SOL=[(255,214,140),95]
def poeira(c,cam,x,y,t,k=1.,sem=0,n=9):
    """nuvem de poeira que abre e some; t de 0 a 1"""
    if not 0<=t<1:return
    r=np.random.default_rng(sem);c.save();cam.poe(c);B=[]
    for i in range(n):
        a=r.uniform(-1,1);X=x+a*90*k*(.4+t);Y=y-r.uniform(4,40)*k*(.4+t);R_=r.uniform(14,30)*k*(.5+t*.9)*(1-t*.35);al=235*(1-t)**1.2;B.append((X,Y,R_))
    c.saveLayerAlpha(None,int(240*(1-t)**1.1))
    for f,co in((2.6,(112,80,58)),(0,(224,196,148)),(-.22,(242,222,184))):
        for X,Y,R_ in B:c.drawCircle(X-(R_*.14 if f<0 else 0),Y-(R_*.2 if f<0 else 0),R_*(1+f) if f<0 else R_+f,skia.Paint(AntiAlias=True,Color=cor(co)))
    c.restore();c.restore()
def salto(t,d=.22):
    """entrada com estalo: passa do ponto e assenta"""
    u=min(1,max(0,t/d));return 1+2.2*(u-1)**3+1.2*(u-1)**2 if u<1 else 1.
def texto(c,s,x,y,tam,co=(255,255,255),borda=(26,16,18),esp=.24,g=0.,k=1.,a=255):
    f=skia.Font(_tf,tam);w=f.measureText(s)
    if w>W-110:tam*=(W-110)/w;f=skia.Font(_tf,tam);w=f.measureText(s)
    c.save();c.translate(x,y);c.rotate(g);c.scale(k,k);b=skia.TextBlob.MakeFromString(s,f)
    c.drawTextBlob(b,-w/2,tam*.34+tam*.07,skia.Paint(AntiAlias=True,Color=cor(borda,a*.6),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=tam*esp,StrokeJoin=skia.Paint.kRound_Join));c.drawTextBlob(b,-w/2,tam*.34,skia.Paint(AntiAlias=True,Color=cor(borda,a),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=tam*esp,StrokeJoin=skia.Paint.kRound_Join));c.drawTextBlob(b,-w/2,tam*.34,skia.Paint(AntiAlias=True,Color=cor(co,a)));c.restore()
def placa(c,s,y,t,tam=84,co=(255,214,74),g=-2.5):
    if t>=0:texto(c,s,W/2,y,tam,co,g=g,k=salto(t))
def legenda(c,P,t,y=1440,tam=82,cor_=(255,224,92),aos_poucos=False):
    """P=[(palavra,inicio)...]; mostra a frase em linhas curtas e acende a palavra falada"""
    f=skia.Font(_tf,tam);L=[[]];w=0
    for i,(s,_) in enumerate(P):
        n=f.measureText(s+' ')
        if w+n>W-150 and L[-1]:L.append([]);w=0
        L[-1].append(i);w+=n
    at=max([i for i,(_,a) in enumerate(P) if t>=a-.03],default=-1)
    ja=next((j for j,l in enumerate(L) if at in l),0)//2;ve=lambda i:i<=at or not aos_poucos and not any(P[m][0].isupper() and len(P[m][0])>3 for m in range(max(0,at+1),i+1))
    for j,l in enumerate(L[ja*2:ja*2+2]):
        l=l if aos_poucos=='fixo' else [i for i in l if ve(i)];x=W/2-sum(f.measureText(P[i][0]+' ')+tam*.1 for i in l)/2+f.measureText(' ')/2+tam*.05
        for i in l:
            n=f.measureText(P[i][0])
            if ve(i):texto(c,P[i][0],x+n/2,y+j*tam*1.08,tam,cor_ if i==at else (255,255,255),k=(1.+.1*max(0,1-(t-P[i][1])/.14)) if i==at else 1.)
            x+=f.measureText(P[i][0]+' ')+tam*.1
_g=np.random.default_rng(8).normal(0,1,(480,270))
def acaba(c):
    """papel e vinheta leve"""
    n=np.clip(128+_g*13,0,255).astype(np.uint8);im=skia.Image.fromarray(np.dstack([n,n,n,np.full_like(n,255)]).copy(order='C'));c.save();c.scale(4,4);c.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Alphaf=.4));c.restore();c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(W/2,H/2),H*.62,[cor((0,0,0),0),cor((0,0,0),0),cor((40,14,20),120)],[0,.6,1])))
