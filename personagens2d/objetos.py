"""Objetos das piadas. Origem no meio da base (ou no ponto de pegar), sempre em nanquim."""
from cenarios import *
C_=lambda x,y,r,n=14,k=1.:[(x+r*math.cos(g),y+r*k*math.sin(g)) for g in np.linspace(0,6.2832,n,endpoint=False)]
R_=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def bola(c,x,y,r,co,a=255):c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color=cor(co,a)))
def olhos(c,p,x,y,r,d=2.1,ox=0,oy=0,fecha=0):
    for s in(-1,1):p.forma(C_(x+s*r*d/2,y,r),(252,250,240),max(1.6,r*.16));bola(c,x+s*r*d/2+ox*r*.4,y+oy*r*.4,r*.5,(24,16,18));bola(c,x+s*r*d/2+ox*r*.4+r*.16,y+oy*r*.4-r*.18,r*.16,(255,255,255))
    if fecha:
        for s in(-1,1):p.forma([(x+s*r*d/2+r*1.1*math.cos(g),y+r*1.1*math.sin(g)) for g in np.linspace(math.pi,2*math.pi,8)],fecha if isinstance(fecha,tuple) else (120,120,120),1.6)
def etiqueta(s,co=(250,240,214),tam=30,ct=(150,40,44)):
    def f(c,p):
        fo=skia.Font(_t(),tam);w=fo.measureText(s);p.risco([(0,0),(4,16),(0,26)],2.4,(90,60,50));p.forma([(-w/2-14,40),(-w/2-2,26),(w/2+14,26),(w/2+14,26+tam*1.35),(-w/2-2,26+tam*1.35),(-w/2-14,12+tam*1.35)],co,2.6,suave=False);c.drawString(s,-w/2+4,26+tam*1.02,fo,skia.Paint(AntiAlias=True,Color=cor(ct)))
    return f
def _t():
    import estudio;return estudio._tf
def rotulo(c,s,x,y,tam,co=(40,24,24)):f=skia.Font(_t(),tam);c.drawString(s,x-f.measureText(s)/2,y+tam*.34,f,skia.Paint(AntiAlias=True,Color=cor(co)))
def placa_madeira(s,w=None,tam=34,pe=170,lado=0):
    def f(c,p):
        fo=skia.Font(_t(),tam);z=w or fo.measureText(s)+44;tubo(p,[(0,0),(0,-pe)],13,(120,80,54),5);h=tam*1.7;P=R_(-z/2,-pe-h/2,z/2,-pe+h/2) if not lado else [(-z/2,-pe-h/2),(z/2,-pe-h/2),(z/2+34,-pe),(z/2,-pe+h/2),(-z/2,-pe+h/2)]
        if lado<0:P=[(-a,b) for a,b in P]
        q=p.forma(P,(190,138,86),3.4,suave=False,sombra=((132,88,58),(0,-pe-h/2),(0,-pe+h/2)));p.dentro(q);[p.risco([(-z/2,-pe-h/2+i*h/4),(z/2,-pe-h/2+i*h/4+3)],1.5,(120,80,54),160) for i in(1,2,3)];p.fora();rotulo(c,s,0,-pe,tam)
    return f
# ---------- magos
def bau(abre=1.):
    def f(c,p):
        if abre>.05:halo(c,0,-90,230,(255,220,110),230*abre)
        if abre>.05:p.forma([(-92,-78),(92,-78),(84,-78-96*abre),(0,-78-116*abre),(-84,-78-96*abre)],(150,92,54),3.6,sombra=((96,54,42),(0,-170),(0,-80)));p.forma([(-76,-80),(76,-80),(66,-108),(38,-122),(10,-112),(-20,-126),(-50,-110),(-70,-100)],OURO,3,sombra=(OURO_S,(60,-120),(-60,-80)));[p.forma(C_(x,y,13,9,.8),(255,224,120),2) for x,y in((-46,-104),(-12,-116),(24,-112),(52,-98),(0,-94))]
        else:p.forma([(-92,-78),(92,-78),(88,-112),(0,-128),(-88,-112)],(150,92,54),3.6,sombra=((96,54,42),(0,-128),(0,-80)))
        p.forma(R_(-94,-80,94,0),(170,106,62),3.8,suave=False,sombra=((104,60,44),(80,0),(-90,0)));[p.forma(R_(x-8,-80,x+8,0),OURO,2.4,suave=False) for x in(-64,64)];p.forma(R_(-16,-92,16,-58),OURO,2.6,suave=False);bola(c,0,-76,5,(60,34,30))
    return f
def incenso(c,p):p.forma([(-34,0),(34,0),(38,-50),(14,-66),(18,-80),(-18,-80),(-14,-66),(-38,-50)],(206,170,110),3,sombra=((140,100,76),(30,0),(-36,0)));p.risco([(-16,-66),(0,-62),(16,-66)],4,(170,60,56));[p.risco([(x,-84),(x+6*s,-110),(x-4*s,-136)],3,(236,232,240),170) for x,s in((-8,1),(8,-1))]
def frasco(c,p):p.forma([(-9,-62),(9,-62),(8,-46),(28,-22),(22,0),(-22,0),(-28,-22),(-8,-46)],(130,90,170),2.8,sombra=((76,46,116),(20,0),(-24,0)));p.forma(R_(-10,-74,10,-60),(170,120,76),2.2,suave=False);p.risco([(-14,-26),(-10,-12)],4,(220,200,240),200)
def fralda(c,p):q=p.forma([(-60,-6),(-62,-74),(-50,-84),(50,-84),(62,-74),(60,-6),(48,0),(-48,0)],(150,206,226),3.2,sombra=((92,146,180),(50,0),(-60,0)));p.dentro(q);p.forma(C_(0,-46,29),(252,250,244),2.4);p.fora();p.forma([(-20,-56),(20,-56),(17,-40),(6,-30),(-6,-30),(-17,-40)],(255,255,255),2.2,suave=False);rotulo(c,'FRALDA',0,-14,17,(30,60,90))
def berco(c,p):p.forma([(-70,-50),(70,-50),(52,-6),(-52,-6)],(160,106,66),3.4,suave=False,sombra=((104,64,46),(60,0),(-60,0)));p.forma([(-66,-50),(-40,-74),(0,-68),(36,-78),(66,-50)],(244,236,216),3);p.risco([(-40,-60),(0,-56),(40,-62)],2,(180,160,150));p.risco([(-66,0),(0,-10),(66,0)],8,(110,70,48),ponta=(.1,.1))
def coroa_(c,p):q=p.forma([(-38,0),(-44,-40),(-22,-20),(0,-50),(22,-20),(44,-40),(38,0)],OURO,3,suave=False,sombra=(OURO_S,(30,-30),(-36,0)));[bola(c,x,-8,4.5,k) for x,k in((-20,(190,40,60)),(0,(50,120,190)),(20,(60,150,90)))]
# ---------- eden
def fruto(mord=0):
    """fruto sem especie, de proposito: o texto nao diz qual era"""
    def f(c,p):q=p.forma([(0,-44),(12,-30),(28,-8),(26,14),(0,26),(-26,14),(-28,-8),(-12,-30)],(236,150,70),2.8,sombra=((176,70,90),(20,-34),(-22,20)));p.dentro(q);[p.risco([(0,-42),(x,-6),(x*.7,26)],2,(190,90,80),180) for x in(-14,0,14)];p.fora();p.risco([(0,-42),(4,-58)],4,(90,60,40));p.forma([(4,-54),(22,-66),(28,-52)],(120,170,80),2);(p.forma(C_(26,-6,13,8),(250,226,206),2) if mord else None)
    return f
def cobra_(cracha=True):
    def f(c,p,a):
        X=lambda k:[(-150,-4),(-110,-24-k),(-60,-4),(-10,-26+k),(30,-14),(42,-60),(10,-110+k),(20,-160)];k=6*S(a*4);tubo(p,X(k),34,(104,164,84),7);tubo(p,[(x-3,y+9) for x,y in X(k)],8,(196,214,130),0)
        for i,(x,y) in enumerate(curva(X(k),False,3)[1:-1:2]):p.forma(C_(x,y-3,7,6),(66,116,66),1.5)
        x,y=26+4*S(a*2.6),-190+k;p.forma([(x-36,y+10),(x-30,y-22),(x,y-38),(x+34,y-24),(x+58,y+2),(x+36,y+20),(x-10,y+24)],(112,176,90),3.4,sombra=((60,110,66),(x+30,y-30),(x-20,y+24)));olhos(c,p,x+8,y-16,11,2.2,.6,0,(96,156,80) if a%2.2>2.05 else 0);p.risco([(x+4,y+8),(x+30,y+12),(x+50,y+2)],2.6)
        if S(a*16)>0:p.risco([(x+54,y+6),(x+74,y+10),(x+88,y+2)],2.6,(200,50,60),n=4);p.risco([(x+74,y+10),(x+88,y+18)],2.4,(200,50,60),n=4)
        p.forma([(x-36,y-24),(x+32,y-32),(x+28,y-46),(x-30,y-40)],(200,60,70),2.4,suave=False);p.forma([(x-20,y-42),(x+20,y-46),(x+14,y-72),(x-14,y-70)],(200,60,70),2.4,suave=False)
        if cracha:p.risco([(8,-150),(26,-118),(38,-146)],2.4,(60,90,170));p.forma(R_(2,-120,52,-84),(250,246,236),2.4,suave=False);rotulo(c,'PROMO',27,-108,14,(190,40,50));p.risco([(10,-93),(44,-93)],2,(120,120,130))
    return f
def pergaminho_(c,p):p.forma(R_(-70,-150,70,60),(244,226,184),3.2,suave=False,sombra=((206,176,130),(60,0),(-70,0)));[p.forma([(-80,y-10),(80,y-10),(80,y+10),(-80,y+10)],(214,182,130),2.8) for y in(-150,60)];[p.risco([(-54,y),(0,y-2),(54 if i%4<3 else 10,y)],2.2,(110,80,70),200) for i,y in enumerate(range(-126,50,13))]
def pergaminho_v(c,p):p.forma(R_(-90,-120,90,60),(244,226,184),1.4,suave=False,sombra=((206,176,130),(60,0),(-70,0)));[p.forma([(-98,y-9),(98,y-9),(98,y+9),(-98,y+9)],(214,182,130),1.2) for y in(-120,60)]
def portao(fecha=1.):
    def f(c,p):
        for s in(-1,1):
            x0=s*(210*(1-fecha));q=p.forma([(x0,0),(x0,-430),(x0+s*110,-460),(x0+s*210,-420),(x0+s*210,0)],(222,172,74),4,suave=False,sombra=((150,96,48),(100,-400),(-100,0)));[p.risco([(x0+s*j,-10),(x0+s*j,-430)],7,(120,76,44),n=2,ponta=(0,0)) for j in(30,70,110,150,185)];p.risco([(x0,-220),(x0+s*210,-220)],10,(120,76,44),n=2,ponta=(0,0))
            q=p.forma(R_(s*214,-520,s*290,0),(214,204,188),4,suave=False,sombra=((140,130,140),(s*280,0),(s*214,0)));p.forma(C_(s*252,-540,34),(222,172,74),3)
    return f
def tela_termos(titulo,botao,t_ap=0.,y=1040,co=(66,170,96),linhas=3,x=W/2,w=760,h=420):
    """janela de computador na tela, com botao que afunda no instante t_ap"""
    def f(c,a,u):
        k=salto(a+.12,.2);c.translate(x,y);c.scale(k,k);p=Pena(c,3);p.forma(R_(-w/2,-h/2,w/2,h/2),(246,242,232),7,suave=False);p.forma(R_(-w/2,-h/2,w/2,-h/2+74),(60,84,130),6,suave=False);[bola(c,w/2-40-i*44,-h/2+37,13,q) for i,q in enumerate(((226,84,76),(240,190,70),(96,190,110)))];f_=skia.Font(_t(),44);c.drawString(titulo,-w/2+28,-h/2+53,f_,skia.Paint(AntiAlias=True,Color=cor((255,255,255))))
        [p.risco([(-w/2+44,-h/2+112+i*30),(w/2-(60 if i%3<2 else 240),-h/2+112+i*30)],7,(176,170,170),ponta=(.02,.02),n=3) for i in range(linhas)]
        d=a>=t_ap;yb=h/2-88+(10 if d else 0);cc=co if not d else (200,60,60)
        if not d:p.forma(R_(-190,yb-44+12,190,yb+50+12),mix(cc,(0,0,0),.45),5,suave=False)
        p.forma(R_(-190,yb-44,190,yb+50),cc,5,suave=False);rotulo(c,botao,0,yb+3,54,(255,255,255))
    return f
# ---------- moises
def carros_longe(c,p,a):
    for i in range(9):x=-700+i*170+30*S(a*3+i);y=-150-6*abs(S(a*14+i));p.forma([(x-30,y),(x-26,y-30),(x+16,y-34),(x+20,y)],(120,50,50),2.4);p.forma(C_(x-6,y+4,13,9),(170,120,70),2.4);p.forma([(x+26,y),(x+34,y-30),(x+62,y-34),(x+72,y-18),(x+56,y-14),(x+58,y+4)],(70,46,46),2.4);p.risco([(x-6,y-34),(x-4,y-74)],3.4,(90,60,50));p.forma([(x-4,y-74),(x+20,y-66),(x-4,y-56)],(222,172,74),2,suave=False)
    for i in range(14):bola(c,-760+i*120+20*S(a*2+i),-150+12*S(i*3),44,(226,200,160),110)
def rocha(riscos=0):
    def f(c,p):
        pedra(p,0,0,2.1,(186,140,104),(120,78,72));[p.risco([(-60+i*18,-40),(-54+i*18,-84)],5,(250,240,220)) for i in range(riscos)]
    return f
def onda(k):
    def f(c,p):q=p.forma([(-420,30),(-380,-60*k),(-200,-130*k),(-40,-96*k),(60,-150*k),(180,-80*k),(300,-120*k),(420,20)],(96,176,200),4,sombra=((44,112,160),(0,-140),(0,30)));p.dentro(q);[p.risco([(-360+i*90,-30*k),(-320+i*90,-80*k),(-280+i*90,-60*k)],7,(236,250,250),220) for i in range(8)];p.fora()
    return f
def celular_tela(l1,l2='',ligado=True,y=900,t=0,co=(66,170,96)):
    """celular gigante na tela"""
    def f(c,a,u):
        if a<t:return
        k=salto(a-t,.2);c.translate(W/2,y);c.scale(k,k);c.rotate(-4);p=Pena(c,3);p.forma([(-270,-420),(-240,-450),(240,-450),(270,-420),(270,420),(240,450),(-240,450),(-270,420)],(40,42,54),8,suave=False);p.forma(R_(-240,-390,240,380),(232,240,240),4,suave=False);[p.risco([(-200+i*60,-330+i*20),(-120+i*50,-180+i*24),(-170+i*70,40)],16,(206,216,210),ponta=(0,0)) for i in range(5)]
        p.risco([(-120,320),(-90,120),(60,40),(40,-160),(130,-300)],20,(70,130,220),ponta=(0,0));p.forma([(130,-300),(100,-356),(130,-382),(160,-356)],(220,60,60),4);p.forma(R_(-214,110,214,330),(255,255,255),5,suave=False);rotulo(c,l1,0,170,50,(40,40,60));
        if l2:rotulo(c,l2,0,170,50)
        p.forma([(-70,226),(70,226),(100,260),(70,296),(-70,296),(-100,260)],co if ligado else (150,150,160),4);p.forma(C_(62 if ligado else -62,261,31),(255,255,255),3.4)
    return f
# ---------- sansao
def tesoura_(k=1.,abre=.5):
    def f(c,p,a):
        c.scale(k,k);g=abre(a) if callable(abre) else abre
        for s in(-1,1):c.save();c.rotate(s*g*26);p.forma([(-9,0),(9,0),(5,-150),(0,-172),(-5,-150)],(206,214,222),3,suave=False,sombra=((120,130,150),(8,0),(-10,0)));p.risco([(0,-10),(0,-150)],2,(240,246,250));p.risco([(0,0),(s*-6,30),(s*-16,48)],10,(200,60,80),ponta=(0,0));c.drawCircle(s*-24,74,26,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=16,Color=cor((24,14,14))));c.drawCircle(s*-24,74,26,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=10,Color=cor((206,60,84))));c.restore()
        bola(c,0,0,8,(90,96,110))
    return f
def cadeira(c,p):p.forma([(-80,-70),(80,-70),(74,-104),(-74,-104)],(190,60,84),3.4,sombra=((120,34,62),(0,-104),(0,-70)));p.forma([(-80,-96),(-94,-300),(-60,-316),(-48,-100)],(190,60,84),3.4,sombra=((120,34,62),(-50,0),(-90,0)));tubo(p,[(0,-66),(0,-16)],20,(190,190,200),6);p.forma([(-60,0),(60,0),(40,-20),(-40,-20)],(190,190,200),3)
def monte_cabelo(k=1.):
    def f(c,p):
        c.scale(k,k);q=p.forma([(-190,6),(-150,-50),(-90,-70),(-50,-120),(10,-136),(70,-100),(120,-62),(170,-40),(200,6)],(46,32,30),4,sombra=((20,12,14),(60,-120),(-60,0)));p.dentro(q);[p.risco([(-180+i*24,4),(-160+i*22,-50-20*(i%3)),(-130+i*20,-20)],3.4,(104,74,62),220) for i in range(15)];p.fora()
    return f
def fios(n=26,sem=0):
    def f(c,p,a):
        r=np.random.default_rng(sem)
        for i in range(n):x0,y0,v,w,g=r.uniform(-70,70),r.uniform(-380,-250),r.uniform(-240,240),r.uniform(-420,-160),r.uniform(0,.8);h=(a-g)%1.1;x,y=x0+v*h*.7,min(-6,y0+w*h+900*h*h);z=a*6+i;p.risco([(x-14*math.cos(z),y-14*math.sin(z)),(x+5,y-6),(x+14*math.cos(z),y+14*math.sin(z))],3.6,(46,32,30),n=4)
    return f
def espelho(vira=1.):
    def f(c,p):
        c.scale(max(.06,abs(math.cos(math.pi*vira))),1);tubo(p,[(0,0),(0,90)],16,(222,172,74),6);p.forma(C_(0,-70,92,18,1.15),(222,172,74),4,sombra=((150,90,48),(70,-140),(-70,0)))
        if vira>.5:p.forma(C_(0,-70,74,18,1.15),(200,230,236),3,sombra=((140,180,200),(50,-130),(-50,0)));[p.risco([(-40+i*26,-20),(0+i*26,-120)],8,(245,252,252),170,n=2) for i in range(2)]
    return f
def porta(aberta=0.,txt='PUXE'):
    def f(c,p):
        p.forma(R_(-126,-480,126,0),(60,40,44),4,suave=False);k=1-.75*aberta;q=p.forma([(-112,-466),(-112+224*k,-466-20*aberta),(-112+224*k,20*aberta),(-112,0)],(150,96,62),4,suave=False,sombra=((96,56,46),(100,0),(-110,0)));p.dentro(q);[p.risco([(-112+224*k*j/4,-460),(-112+224*k*j/4,-4)],3,(80,48,40),n=2,ponta=(0,0)) for j in(1,2,3)];p.fora()
        if k>.6:w_=max(60,skia.Font(_t(),38).measureText(txt)/2+16);p.forma(R_(-w_,-330,w_,-270),(246,236,206),3.4,suave=False);rotulo(c,txt,0,-300,38,(170,40,44))
        bola(c,-112+196*k,-220,11,(24,14,14));bola(c,-112+196*k,-220,8,(222,172,74))
    return f
def portoes(c,p):
    for s in(-1,1):q=p.forma(R_(s*4,-130,s*150,130),(140,92,60),4,suave=False,sombra=((90,54,46),(s*150,0),(0,0)));[p.risco([(s*4,y),(s*150,y)],8,(90,96,110),n=2,ponta=(0,0)) for y in(-90,0,90)];[p.risco([(s*x,-128),(s*x,128)],2.6,(80,48,40),n=2) for x in(40,76,112)]
# ---------- salomao
def carregador(corda=((-160,0),(160,0)),estica=0.):
    def f(c,p,a):
        (x0,y0),(x1,y1)=corda;v=estica*5*S(a*60);m=[(x0,y0),((x0*2+x1)/3,y0+(1-estica)*46+v),((x0+x1*2)/3,y1+(1-estica)*46-v),(x1,y1)];tubo(p,m,7,(244,244,246),5)
        c.save();c.translate(x0,y0);p.forma([(-34,-20),(4,-20),(8,-6),(8,8),(4,22),(-34,22)],(250,250,250),3,sombra=((190,190,206),(0,-20),(0,22)));[p.forma(R_(-52,q-4,-34,q+4),(200,204,212),2,suave=False) for q in(-9,11)];c.restore()
        c.save();c.translate(x1,y1);p.forma(R_(-4,-9,26,9),(250,250,250),2.6,suave=False);p.forma(R_(26,-6,42,6),(200,204,212),2,suave=False);c.restore()
    return f
def carregador_mao(rot=''):
    def f(c,p):
        tubo(p,[(-20,10),(-60,60),(-10,100),(30,70),(60,110)],7,(244,244,246),5);p.forma([(-40,-40),(30,-40),(38,-30),(38,24),(30,34),(-40,34)],(250,250,250),3.4,sombra=((190,190,206),(0,-40),(0,34)));[p.forma(R_(-62,q-5,-40,q+5),(200,204,212),2.4,suave=False) for q in(-20,14)]
        if rot:p.forma(R_(-28,-20,30,14),(255,226,120),2.2,suave=False);rotulo(c,rot,1,-3,18,(110,40,50))
    return f
def bateria(pc,co=(220,60,56),y=300):
    def f(c,a,u):
        z=1+.06*S(a*12);c.translate(W/2,y);c.scale(z,z);p=Pena(c,2);p.forma(R_(-180,-70,180,70),(40,42,54),9,suave=False);p.forma(R_(180,-30,206,30),(40,42,54),7,suave=False);p.forma(R_(-162,-52,-162+max(10,324*pc/100),52),co,3,suave=False);texto(c,f'{pc}%',0,0,84,(255,255,255))
    return f
def espada_g(c,p):c.save();c.scale(1.7,1.7);p.forma([(-6,-14),(-5.4,-112),(0,-132),(5.4,-112),(6,-14)],(206,214,222),2.2,suave=False,sombra=((120,130,150),(6,0),(-8,0)));p.risco([(0,-18),(0,-108)],1.4,(110,120,140));p.forma(R_(-22,-18,22,-10),OURO,2,suave=False);tubo(p,[(0,-8),(0,14)],6,(110,62,36),3);c.restore()
# ---------- noe
def cupim(c,p,x=0,y=0,k=1.,a=0.):
    c.save();c.translate(x,y);c.scale(k,k)
    for j in(-1,0,1):
        for s in(-1,1):p.risco([(j*13,-6),(j*13+s*4+4*S(a*22+j*2),0),(j*13+s*2+8*S(a*22+j*2),7)],2.6,(90,56,44),n=3)
    p.forma(C_(-20,-13,17,9,.78),(232,196,140),2.4,sombra=((176,130,90),(-10,-26),(-30,0)));p.forma(C_(4,-14,12,8),(222,180,124),2.2);p.forma(C_(24,-17,14,9),(206,140,90),2.4);olhos(c,p,28,-21,5,2,.4,0);p.risco([(34,-10),(42,-8),(38,-3)],2.6);[p.risco([(26+s*5,-30),(32+s*8,-44)],2,n=3) for s in(-1,1)];c.restore()
def cupins(n=16,vx=60,larg=900,y=6,k=1.3,sem=1):
    def f(c,p,a):
        r=np.random.default_rng(sem)
        for i in range(n):x=(r.uniform(0,larg)+vx*a*r.uniform(.8,1.2))%larg-larg/2;cupim(c,p,x,y+r.uniform(-4,150),k*r.uniform(.7,1.1),a+i)
    return f
def viga(c,p):q=p.forma([(-26,-520),(28,-512),(24,0),(-22,6)],(150,102,64),4,sombra=((90,58,46),(26,0),(-26,0)));p.dentro(q);[p.risco([(-14+i*13,-515),(-12+i*13,0)],2.4,(84,52,40),n=3) for i in range(3)];[p.forma(C_(x,y,9,7),(50,30,28),2) for x,y in((-6,-420),(8,-300),(-8,-180),(6,-90))];p.fora()
def lupa(k=1.,dentro=None):
    def f(c,p,a):
        c.scale(k,k);tubo(p,[(48,48),(104,108)],20,(150,92,52),7);p.forma(C_(0,0,70,20),(214,170,80),4);q=p.forma(C_(0,0,57,20),(214,236,238),3)
        if dentro:p.dentro(q);dentro(c,p,a);p.fora()
    return f
def castor(c,p,a,roe=0):
    y=-4*abs(S(a*5));p.forma([(-52,4),(-96,-10),(-108,-34),(-90,-50),(-50,-34)],(96,62,52),3.2);[p.risco([(-96+i*14,-40),(-90+i*14,-8)],1.8,(60,36,34)) for i in range(4)];p.forma([(-54,4),(-60,-60+y),(-40,-116+y),(0,-130+y),(40,-116+y),(58,-60+y),(52,4)],(152,98,62),3.6,sombra=((96,58,46),(50,-90),(-50,0)));p.forma([(-30,2),(-34,-50+y),(0,-76+y),(34,-50+y),(30,2)],(206,158,108),2.4)
    [p.forma(C_(s*40,-166+y,15),(130,82,56),3) for s in(-1,1)];p.forma([(-54,-120+y),(-48,-162+y),(0,-180+y),(48,-162+y),(54,-120+y),(34,-94+y),(-34,-94+y)],(162,106,66),3.6,sombra=((108,66,50),(40,-160),(-40,-90)));olhos(c,p,0,-146+y,11,3.,0,0,(150,96,60) if a%2.6>2.45 else 0);p.forma([(-26,-114+y),(0,-128+y),(26,-114+y),(16,-98+y),(-16,-98+y)],(224,180,130),2.4);p.forma(C_(0,-124+y,8,8,.7),(40,24,26),2);z=3*S(a*26) if roe else 0;p.forma(R_(-9,-102+y,9,-84+y+z),(255,252,240),2.4,suave=False);p.risco([(0,-101+y),(0,-86+y)],1.6)
    tubo(p,[(50,-74+y),(74,-94+y),(66,-120+y)],11,(152,98,62),5)
def preguica(c,p,a):
    p.risco([(-260,-300),(260,-306)],24,(24,14,14),ponta=(0,0));p.risco([(-260,-300),(260,-306)],17,(140,94,60),ponta=(0,0));tubo(p,[(-60,-300),(-70,-200),(-40,-120)],22,(170,146,118),6);tubo(p,[(70,-300),(76,-200),(40,-120)],22,(170,146,118),6);p.forma([(-70,-60),(-60,-150),(0,-176),(60,-150),(70,-60),(0,-20)],(178,154,124),3.6,sombra=((116,94,86),(50,-140),(-50,-30)));p.forma(C_(0,-190,56,16,.92),(188,164,132),3.6);p.forma(C_(0,-184,42,14,.84),(232,212,180),2.4)
    [p.forma([(s*8,-196),(s*34,-206),(s*40,-184),(s*14,-184)],(110,84,76),2) for s in(-1,1)];olhos(c,p,0,-194,8,4.6,0,0,(110,84,76));p.forma(C_(0,-178,8,7,.7),(50,32,34),2);p.risco([(-18,-164),(0,-156),(18,-164)],2.8);g=min(1,a/1.4);tubo(p,[(60,-90),(120,-90-40*g),(130,-100-110*g)],18,(170,146,118),6);tubo(p,[(130,-100-110*g),(132,-130-120*g)],7,(230,214,190),4)
def picapau(c,p,a,bate=1.):
    z=26*max(0,S(a*30))*bate;c.rotate(z*.5);p.forma([(-20,40),(-34,-20),(-10,-60),(22,-40),(24,10),(4,50)],(40,40,52),3,sombra=((20,20,30),(20,0),(-20,0)));p.forma([(-6,20),(0,-30),(20,-34),(20,10)],(246,240,226),2.2);p.forma(C_(8,-70,26,12),(214,56,50),3);p.forma([(-14,-80),(-34,-104),(-2,-98),(8,-116),(18,-92)],(214,56,50),2.6);olhos(c,p,14,-74,7,1.9,.5,0);p.forma([(30,-78),(82,-66),(30,-60)],(236,190,90),2.6,suave=False)
def jato(a,x0=-520,y0=-330,d=1.):
    def f(c,p,a_):
        u=min(1,max(0,a_/.25));P=[(x0,y0),(x0+300*u,y0-40),(x0+640*u,y0+120*u),(x0+860*u,y0+330*u)];tubo(p,P,58,(110,190,220),9,(40,90,140));tubo(p,[(q,w+10*S(a_*30+i)) for i,(q,w) in enumerate(P)],20,(220,244,250),0);r=np.random.default_rng(int(a_*20));[p.forma(C_(x0+860*u+r.uniform(-90,90),y0+330*u-r.uniform(0,130),r.uniform(5,14),7),(190,228,242),2,contorno=(50,100,140)) for _ in range(9)]
    return f
def balao(s,x,y,co=(226,246,214),t=0,lado=1,tam=46):
    def f(c,a,u):
        if a<t:return
        k=salto(a-t);fo=skia.Font(_t(),tam);w=fo.measureText(s)+64;c.translate(x,y);c.scale(k,k);p=Pena(c,int(x+y)%7);p.forma([(lado*-w/2+lado*20,34),(lado*-w/2-lado*26,64),(lado*-w/2+lado*70,46)],co,4,suave=False);q=[(-w/2,-30),(-w/2+24,-52),(w/2-24,-52),(w/2,-30),(w/2,30),(w/2-24,52),(-w/2+24,52),(-w/2,30)];p.forma(q,co,5,suave=False);rotulo(c,s,0,2,tam,(34,40,40))
    return f
def varias(*F):
    def f(c,a,u):
        for g in F:c.save();g(c,a,u);c.restore()
    return f
# ---------- egito
def sapo_(gravata=False,mic=False,boca=0.,coroa=False):
    def f(c,p,a):
        b=boca(a) if callable(boca) else boca;y=-3*abs(S(a*4.4));g=(112,176,78);s_=(60,116,66)
        for s in(-1,1):p.forma([(s*20,2),(s*56,-34),(s*70,-12),(s*78,4),(s*40,8)],g,3,sombra=(s_,(s*60,-30),(s*30,4)))
        p.forma([(-46,0),(-52,-40+y),(-30,-70+y),(30,-70+y),(52,-40+y),(46,0)],g,3.4,sombra=(s_,(36,-60),(-36,0)));p.forma([(-26,0),(-30,-32+y),(0,-46+y),(30,-32+y),(26,0)],(216,222,150),2.4)
        p.forma([(-58,-72+y),(-46,-100+y),(0,-108+y),(46,-100+y),(58,-72+y),(30,-52+y+18*b),(-30,-52+y+18*b)],(124,188,84),3.4,sombra=(s_,(40,-100),(-40,-50)))
        for s in(-1,1):p.forma(C_(s*27,-112+y,18),(124,188,84),3)
        olhos(c,p,0,-113+y,12.5,4.3,.2,0,(110,170,76) if a%2.4>2.25 else 0)
        if b>.08:p.forma([(-42,-76+y),(0,-70+y),(42,-76+y),(24,-58+y+20*b),(-24,-58+y+20*b)],(120,40,52),2.8)
        else:p.risco([(-44,-78+y),(0,-68+y),(44,-78+y)],3.2)
        if gravata:p.forma([(-9,-50),(9,-50),(6,-40),(-6,-40)],(200,50,56),2.4,suave=False);p.forma([(-6,-40),(6,-40),(13,-10),(0,2),(-13,-10)],(200,50,56),2.4,suave=False)
        if coroa:c.save();c.translate(0,-122+y);c.scale(.62,.62);coroa_(c,p);c.restore()
        if mic:c.save();c.translate(52,-44);c.rotate(-20);microfone(c,p);c.restore()
    return f
def microfone(c,p):tubo(p,[(0,30),(0,-14)],12,(50,52,64),4);p.forma(C_(0,-30,19,12),(150,156,170),3,sombra=((90,94,110),(14,-44),(-14,-18)));[p.risco([(-15,-38+i*8),(15,-38+i*8)],1.4,(70,74,90)) for i in range(3)];p.forma(R_(-17,-16,17,-4),(206,56,56),2.6,suave=False)
def sapos(n=12,larg=1000,y0=-20,y1=220,sem=1,k=.62):
    def f(c,p,a):
        r=np.random.default_rng(sem);L=sorted([(r.uniform(y0,y1),r.uniform(-larg/2,larg/2),r.uniform(0,6),r.uniform(.8,1.15)) for _ in range(n)])
        for y,x,h,z in L:
            q=k*z*(1+(y-y0)/500);v=max(0,S(a*4+h))**2*26;c.save();c.translate(x,y-v);c.scale(q,q);sapo_()(c,p,a+h);c.restore()
    return f
def gafanhotos(n=60,vx=700,sem=2):
    def f(c,a,u):
        r=np.random.default_rng(sem);p=Pena(c,2)
        for i in range(n):x=(r.uniform(0,1500)+vx*a*r.uniform(.7,1.2))%1500-200;y=r.uniform(200,1450)+30*S(a*9+i);k=r.uniform(.8,1.9);c.save();c.translate(x,y);c.scale(k,k);p.forma([(-22,2),(0,-8),(22,-6),(30,2),(20,8),(-10,8)],(150,170,70),2.2);p.forma([(-14,-4),(-6,-24*abs(S(a*50+i))-4),(12,-6)],(226,236,206),1.6);p.risco([(0,6),(-14,-12),(-24,10)],2.4,(90,110,50),n=3);bola(c,22,-1,3,(24,16,16));c.restore()
    return f
def faixa_tv(s,sub='AO VIVO',y=1650,t=0):
    def f(c,a,u):
        if a<t:return
        x=-W*(1-min(1,(a-t)/.18))**2;c.translate(x,0);p=Pena(c,3);p.forma(R_(-20,y-66,W+20,y+66),(170,36,44),6,suave=False);p.forma(R_(-20,y-120,330,y-62),(250,244,230),5,suave=False);rotulo(c,sub,150,y-90,44,(170,36,44));bola(c,34,y-91,12,(226,50,50) if a%1<.6 else (120,40,40));z=66;f_=skia.Font(_t(),z);w=f_.measureText(s)
        if w>W-80:z*=(W-80)/w
        rotulo(c,s,W/2,y+2,z,(255,255,255))
    return f
def escuro(olhos_=((540,900),),t=0,t1=99):
    def f(c,a,u):
        if not t<=a<t1:return
        c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=cor((8,6,16))));p=Pena(c,1)
        for x,y in olhos_:olhos(c,p,x,y,44,2.7,.9*S(a*3),0,(8,6,16) if a%1.7>1.55 else 0)
    return f
# ---------- jonas e paulo
def peixao(boca=0.,ofendido=0,k=1.):
    """peixe grande de lado, virado para a direita"""
    def f(c,p,a):
        c.scale(k,k);b=boca(a) if callable(boca) else boca;y=6*S(a*1.8);B=(92,140,170);E=(44,78,120);p.forma([(-470,-240+y),(-640,-420+y),(-600,-240+y),(-650,-60+y),(-470,-180+y)],B,5,sombra=(E,(-500,-400),(-600,-80)))
        q=p.forma([(250,-300+y-30*b),(140,-430+y-40*b),(-60,-500+y),(-300,-430+y),(-480,-250+y),(-480,-170+y),(-300,-40+y),(-40,20+y),(160,0+y+30*b),(262,-120+y+56*b)],B,6,sombra=(E,(0,-480),(0,0)));p.dentro(q);p.forma([(300,-130+y+50*b),(100,-140+y+30*b),(-200,-150+y),(-500,-190+y),(-400,80),(300,120)],(226,226,206),3);[p.risco([(200-i*60,-116+y+30*b*(1-i/9)),(190-i*62,-20+y)],3,(170,166,160)) for i in range(9)];p.fora()
        if b>.05:p.forma([(262,-296+y-30*b),(90,-250+y),(60,-190+y),(100,-140+y),(272,-116+y+56*b)],(120,34,62),5,sombra=((50,12,34),(250,0),(70,0)));p.forma([(230,-126+y+50*b),(120,-150+y),(110,-120+y+10*b),(200,-90+y+50*b)],(226,110,120),3)
        else:p.risco([(270,-210+y),(180,-190+y),(80,-206+y+(-26 if ofendido else 0))],6)
        X,Y=60,-340+y;p.forma(C_(X,Y,40,16),(252,250,240),4);bola(c,X+12,Y+4,19,(24,16,18));bola(c,X+19,Y-4,6,(255,255,255))
        if ofendido:p.forma([(X-48,Y-46),(X+50,Y-14),(X+44,Y-44),(X-40,Y-62)],E,3.4)
        g=(-20 if ofendido else 10*S(a*2.4));c.save();c.translate(-70,-130+y);c.rotate(g);p.forma([(-30,-20),(50,0),(20,110),(-60,130),(-50,40)],mix(B,E,.3),4);c.restore();p.forma([(-90,-496+y),(-190,-600+y),(-250,-540+y),(-260,-446+y)],B,4.6,sombra=(E,(-100,-590),(-240,-450)))
    return f
def alga(c,p):[tubo(p,[(x*9,0),(x*13+6,-16),(x*17,8),(x*20,34+6*(x%2))],5,(84,140,80),4) for x in(-2,-1,0,1,2)]
def estrelas5(n,y=1080,t=0,meia=False,cheias=None):
    def f(c,a,u):
        if a<t:return
        p=Pena(c,4)
        for i in range(5):
            x=W/2-280+i*140;k=salto(a-t-i*.05,.2) if a-t>i*.05 else 0
            if not k:continue
            c.save();c.translate(x,y);c.scale(k,k);estrela5(p,0,0,62,co=(255,206,70) if i<n and not(meia and i==0) else (120,120,136),w=6)
            if meia and i==0:c.clipRect(skia.Rect.MakeLTRB(-80,-80,0,80));estrela5(p,0,0,62,co=(255,206,70),w=6)
            c.restore()
    return f
def peixinho(co=(246,170,80),k=1.):
    def f(c,p):c.scale(k,k);p.forma([(-34,0),(-6,-17),(24,0),(44,-16),(42,16),(24,2),(-6,17)],co,2.6,sombra=(mix(co,(80,20,60),.4),(0,-14),(0,14)));bola(c,-18,-4,4,(20,14,14));p.risco([(-2,-10),(4,0),(-2,10)],1.8)
    return f
def tabua(c,p):q=p.forma([(-190,-16),(180,-20),(196,-4),(184,14),(-184,16),(-200,2)],(170,118,74),3.6,sombra=((108,68,52),(0,-16),(0,16)));p.dentro(q);[p.risco([(-180,-6+i*9),(0,-9+i*9),(180,-6+i*9)],1.8,(94,58,44)) for i in range(3)];p.fora()
def navio(c,p):
    q=p.forma([(-330,-60),(-300,40),(-60,60),(-20,10),(30,54),(260,30),(330,-90),(120,-50),(40,-20),(-20,-44),(-120,-30)],(140,92,60),5,suave=False,sombra=((86,52,44),(0,-60),(0,60)));p.dentro(q);[p.risco([(-330,-30+i*22),(330,-34+i*22)],2.6,(80,48,40)) for i in range(5)];p.fora();tubo(p,[(-60,-40),(20,-330)],17,(130,86,58),6);p.forma([(16,-316),(170,-250),(120,-190),(150,-130),(-20,-140)],(234,222,196),4,sombra=((176,160,150),(100,-280),(0,-140)));p.risco([(90,-250),(80,-200),(96,-160)],3,(150,130,126))
def fogueira(aceso=1.):
    def f(c,p,a):
        if aceso:halo(c,0,-50,230,(255,170,80),170+30*S(a*12))
        for s in(-1,1):tubo(p,[(s*-62,0),(s*50,-22)],19,(120,78,54),6)
        if aceso:[p.forma([(x-w,-10),(x-w*.9,-46),(x-w*.2,-70-h),(x+4*S(a*13+i),-100-h),(x+w*.7,-60),(x+w,-12)],co,w_) for i,(x,w,h,co,w_) in enumerate(((0,46,44+12*S(a*11),(236,96,50),3),(-4,31,20+9*S(a*14),(250,160,60),0),(2,17,-6+7*S(a*17),(255,230,130),0)))]
    return f
def cobrinha(c,p,a):P=[(0,0),(16+4*S(a*14),26),(-12,50),(12+6*S(a*11),76),(-6,104)];tubo(p,P,13,(150,110,60),5);[bola(c,x,y,3,(90,56,40)) for x,y in curva(P,False,3)[1::2]];p.forma([(-14,-4),(-11,-22),(4,-28),(18,-16),(14,2)],(166,124,70),2.6);olhos(c,p,4,-15,4,2);p.risco([(16,-6),(24,-2)],2,(200,40,50))
def cartao(n=4,t=0,y=1090):
    """cartao fidelidade na tela, com carimbos"""
    def f(c,a,u):
        if a<t:return
        k=salto(a-t);c.translate(W/2,y);c.rotate(-4);c.scale(k,k);p=Pena(c,4);p.forma([(-350,-150),(-330,-170),(330,-170),(350,-150),(350,150),(330,170),(-330,170),(-350,150)],(250,238,206),7,suave=False);rotulo(c,'NAUFRÁGIO FIDELIDADE',0,-116,54,(40,70,120))
        for i in range(5):
            x=-250+i*125;p.forma(C_(x,24,52,20),(255,250,236),4)
            if i<n:
                z=1.+1.6*max(0,1-(a-t-.3)/.12) if i==n-1 and a-t>.3 else 1.
                if i==n-1 and a-t<.3:continue
                c.save();c.translate(x,24);c.scale(z,z);c.rotate(-14+i*9);tubo(p,[(-28,8),(-14,24),(16,24),(30,8),(-28,8)],8,(200,50,56),0,n=2);tubo(p,[(0,6),(0,-32),(22,-4),(0,-2)],7,(200,50,56),0,n=1);c.restore()
            elif i==4:rotulo(c,'GRÁTIS',x,25,27,(60,140,80))
        rotulo(c,'5º por nossa conta',0,120,44,(120,80,70))
    return f

# ---------- reparticao
def balcao(w=300,h=205,s=''):
    def f(c,p):
        q=p.forma(R_(-w/2,-h,w/2,0),(168,116,74),4,suave=False,sombra=((112,72,54),(w/2,0),(-w/2,0)));p.dentro(q);[p.risco([(-w/2+i*w/5,-h),(-w/2+i*w/5,0)],2.4,(104,68,50),n=2,ponta=(0,0)) for i in range(1,5)];p.fora();p.forma(R_(-w/2-14,-h-18,w/2+14,-h+6),(206,150,98),4,suave=False,sombra=((150,100,70),(0,-h-18),(0,-h+6)))
        if s:p.forma(R_(-w*.38,-h*.72,w*.38,-h*.42),(250,242,218),3,suave=False);rotulo(c,s,0,-h*.57,27)
    return f
def papel(s1,s2='',k=1.):
    def f(c,p):c.scale(k,k);p.forma([(-62,-90),(58,-94),(62,66),(-58,70)],(250,244,226),3.2,suave=False,sombra=((214,200,176),(50,0),(-60,0)));rotulo(c,s1,0,-62,21,(170,36,44));rotulo(c,s2,0,-38,17) if s2 else None;[p.risco([(-44,y),(42 if i%3<2 else 0,y)],2.4,(130,110,100),200) for i,y in enumerate(range(-12,50,14))]
    return f
def painel(n):
    def f(c,p):p.forma(R_(-86,-58,86,58),(40,42,54),5,suave=False);rotulo(c,'SENHA',0,-30,30,(230,230,220));rotulo(c,str(n),0,18,66,(255,90,80))
    return f
def cones(c,p):
    for x in(-190,0,190):tubo(p,[(x,0),(x,-150)],10,(200,160,80),5);p.forma(C_(x,-158,13),(222,180,90),3);p.forma(C_(x,0,30,12,.3),(150,120,80),3)
    for a,b in((-190,0),(0,190)):tubo(p,[(a,-146),((a+b)/2,-104),(b,-146)],9,(170,40,56),5)
def fita(L=130,co=(240,232,212)):
    """ponta de faixa de pano voando"""
    def f(c,p,a):tubo(p,[(0,0),(-L*.35,14+12*S(a*9)),(-L*.7,6+22*S(a*9+1)),(-L,20+30*S(a*9+2))],13,co,5)
    return f

# ---------- lote 03
def casco(feito=1.):
    """arca em construcao, vista de lado: base no chao, meio em x=0"""
    def f(c,p):
        q=p.forma([(-560,-430),(-470,-60),(-400,0),(400,0),(480,-60),(580,-450),(430,-400),(0,-380),(-420,-396)],(176,122,76),5,suave=False,sombra=((112,72,52),(300,0),(-460,-40)));p.dentro(q)
        for j in range(7):p.risco([(-600,-34-j*62),(620,-34-j*62)],3.4,(92,58,42),n=2,ponta=(0,0))
        for i in range(26):x=-540+i*43;y=-34-62*(i*5%7);p.risco([(x,y),(x,y-62)],3,(92,58,42),n=2,ponta=(0,0))
        p.fora();p.forma([(-250,-386),(-250,-560),(250,-560),(250,-386)],(196,142,90),5,suave=False,sombra=((130,86,60),(240,-400),(-240,-400)));p.forma([(-300,-556),(0,-640),(300,-556)],(150,98,64),5,suave=False)
        for x in(-150,0,150):p.forma(R_(x-34,-510,x+34,-440),(60,40,40),3.4,suave=False)
        for x in(-520,520):tubo(p,[(x,20),(x*.86,-400)],14,(206,160,104),6)
        for y in(-130,-270):p.forma(R_(-620,y,-380,y+16),(214,170,112),3.4,suave=False)
        p.forma([(60,0),(60,-200),(190,-200),(190,0)],(70,46,42),4,suave=False);p.forma([(44,30),(60,-4),(190,-4),(230,30)],(206,160,104),3.6,suave=False)
    return f
def elefante(c,p,a):
    g,s=(150,156,172),(100,102,126);b=3*S(a*2)
    for x in(-70,58):p.forma(R_(x-24,-96,x+24,0),s,4)
    p.forma(C_(0,-150+b*.4,128,88),g,4.6,sombra=(s,(20,-70),(-60,-120)))
    for x in(-96,30):p.forma([(x-26,-120),(x+28,-120),(x+28,-4),(x-28,-4)],g,4.2,suave=False,sombra=(s,(x+20,0),(x-26,0)));[p.risco([(x-14+i*13,-12),(x-10+i*13,-6)],3,(230,226,214)) for i in range(3)]
    tubo(p,[(-126,-170),(-150,-130),(-146+10*S(a*3),-92)],6,g,5);p.forma(C_(130,-206+b,74,70),g,4.6,sombra=(s,(130,-140),(80,-180)))
    tubo(p,[(182,-206+b),(222,-160+b),(216,-104),(244+16*S(a*2.4),-74+12*S(a*2.4))],38,g,8);[p.risco([(204,-170+i*22+b),(232,-174+i*22+b)],2.4,s) for i in range(4)]
    p.forma([(176,-168+b),(196,-140+b),(222,-138+b),(204,-154+b)],(252,246,226),3);e=10*S(a*2.7);p.forma([(104,-262+b),(50-e,-276+b),(20-e,-220+b),(36-e,-156+b),(86,-150+b),(112,-190+b)],mix(g,(230,170,180),.22),4.4,sombra=(s,(40,-160),(100,-200)))
    olhos(c,p,152,-226+b,11,2.1,4,2)
def corvo_(boca=None,bolsa=True,triste=lambda a:0.):
    """corvo entregador, virado para a esquerda; boca(a) de 0 a 1"""
    def f(c,p,a):
        b=2.2*S(a*3);o=boca(a) if boca else 0;tr=triste(a);k,s=(48,46,64),(24,22,38)
        for x in(-10,14):tubo(p,[(x,-26),(x-3,-4)],5,(206,150,70),3.4);[p.risco([(x-3,-4),(x-3+d,2)],4.6,(206,150,70)) for d in(-12,0,10)]
        p.forma([(30,-50),(86,-22),(96,-34),(56,-76)],s,3.6);p.forma([(-34,-60+b),(-26,-104+b),(8,-120+b),(42,-90+b),(50,-52),(24,-24),(-16,-26)],k,4,sombra=(s,(40,-40),(-20,-40)))
        p.forma([(2,-98+b),(40,-90+b),(66,-52+b*2),(50,-44+b*2),(20,-54+b)],s,3.4);[p.risco([(16+i*10,-84+b),(34+i*9,-54+b*1.6)],2.2,(96,92,124)) for i in range(3)]
        if bolsa:p.risco([(-26,-100+b),(10,-70+b),(34,-48+b)],6,(170,60,50));p.forma(R_(4,-66+b,56,-22+b),(206,84,60),3.4,suave=False);rotulo(c,'PÃO',30,-44+b,17,(255,246,226))
        y=-138+b+tr*7;p.forma(C_(-8,y,36,33),k,4,sombra=(s,(-8,y+30),(10,y+10)));[p.risco([(4+i*7,y-32),(14+i*8,y-48+i*4)],4,s,ponta=(0,.7)) for i in range(3)]
        p.forma([(-36,y-8),(-86,y+2),(-38,y+8)],(232,170,70),3.6,sombra=((176,112,50),(-40,y+8),(-60,y)));p.forma([(-36,y+7),(-74,y+8+o*22),(-32,y+15+o*8)],(206,140,60),3.4)
        bola(c,-20,y-9,11.5,(252,250,240));p.risco([(-31,y-9),(-20,y-20),(-9,y-9)],2.6);bola(c,-23,y-7+tr*2,5,(24,14,20));p.risco([(-33,y-15+tr*-3),(-20,y-14),(-7,y-13+tr*4)],7,k)
        p.forma([(-34,y-27),(-26,y-46),(10,y-48),(22,y-28)],(206,84,60),3.4);p.forma([(-30,y-27),(-58,y-24),(-54,y-18),(-28,y-20)],(170,60,50),3)
    return f
def bezerro(nome='ARÃO',brinco=True):
    """bezerro de ouro com cara de bobo, de frente para a esquerda, num pedestal"""
    def f(c,p,a):
        g,s=(246,196,70),(186,120,40)
        p.forma(R_(-130,-70,130,0),(190,180,170),4,suave=False,sombra=((130,120,126),(120,0),(-130,0)));p.forma(R_(-146,-86,146,-66),(214,204,190),4,suave=False);rotulo(c,nome,0,-34,40,(90,70,66))
        for x in(-62,-34,48,74):p.forma([(x-14,-170),(x+14,-170),(x+12,-86),(x-12,-86)],g if x in(-62,74) else s,3.8,suave=False)
        p.forma([(-90,-200),(-60,-236),(40,-232),(96,-214),(100,-170),(70,-146),(-60,-148),(-92,-170)],g,4.4,sombra=(s,(60,-140),(-60,-150)));tubo(p,[(98,-206),(122,-180),(116,-140)],6,g,5);p.forma(C_(116,-136,9,13),s,3)
        for d,z in((-1,-150),(1,-68)):p.forma([(z,-300),(z+d*22,-318),(z+d*20,-346),(z+d*34,-324),(z+d*22,-296),(z,-284)],(255,240,196),3.4);p.forma([(z-d*2,-276),(z+d*36,-284),(z+d*44,-264),(z+d*8,-256)],g,3.6)
        p.forma([(-152,-292),(-108,-308),(-66,-292),(-62,-240),(-76,-196),(-108,-182),(-140,-196),(-156,-240)],g,4.4,sombra=(s,(-80,-190),(-120,-190)));p.forma(C_(-108,-206,36,23),(255,222,130),3.6);[bola(c,x,-210,4.6,(130,76,34)) for x in(-122,-94)];p.risco([(-124,-196),(-108,-190),(-90,-198)],3)
        for x,ox in((-128,4),(-86,-4)):bola(c,x,-256,16,(255,252,240));p.risco([(x+16*math.cos(h),-256+16*math.sin(h)) for h in np.linspace(0,6.283,16)],3);bola(c,x+ox,-254,6.4,(30,18,18))
        if brinco:p.risco([(-36+7*math.cos(h),-249+10*math.sin(h)) for h in np.linspace(0,6.283,14)],5,(230,70,90));bola(c,-36,-236,6,(120,220,230))
        z=(a*.7)%1.6
        if z<.5:estrela_(c,p,-40+60*(int(a/1.6)%2),-226,15*S(z*6.28))
    return f
def estrela_(c,p,x,y,r):r=abs(r)+.1;p.forma([(x+(r if i%2==0 else r*.25)*math.cos(i*math.pi/4),y+(r if i%2==0 else r*.25)*math.sin(i*math.pi/4)) for i in range(8)],(255,255,240),0,suave=False)
def linho(n=7,larg=150,sem=1,mexe=lambda a:0.):
    """monte de feixes de linho, alto o bastante para esconder gente"""
    def f(c,p,a):
        r=np.random.default_rng(sem);m=mexe(a)
        for j in range(5):
            for i in range(n-j):
                x=(i-(n-j-1)/2)*larg*2/n*1.02+r.uniform(-6,6)+m*4*S(a*40+i+j)*(j>1);y=-26-j*46;co=mix((226,206,130),(170,168,92),r.random());q=p.forma([(x-44,y+30),(x-34,y-30),(x-10,y-40),(x+16,y-38),(x+38,y-26),(x+44,y+30)],co,3.6,sombra=(mix(co,(90,76,50),.5),(x+30,y+30),(x-30,y+20)));p.dentro(q);[p.risco([(x-36+k*14,y+30),(x-26+k*11,y-40)],2.2,(120,100,60),180,n=2) for k in range(6)];p.fora();p.risco([(x-40,y+6),(x,y+10),(x+40,y+6)],6,(150,96,60))
    return f
def sol_(oculos=False):
    def f(c,p,a):
        bola(c,0,0,150,(255,236,150),60);bola(c,0,0,118,(255,232,130),90);[p.forma([(math.cos(g+a*.2)*92+math.sin(g+a*.2)*13,math.sin(g+a*.2)*92-math.cos(g+a*.2)*13),(math.cos(g+a*.2)*138,math.sin(g+a*.2)*138),(math.cos(g+a*.2)*92-math.sin(g+a*.2)*13,math.sin(g+a*.2)*92+math.cos(g+a*.2)*13)],(255,206,80),3,suave=False) for g in np.linspace(0,6.283,13)[:-1]]
        p.forma(C_(0,0,80,80),(255,220,96),4,sombra=((246,176,70),(30,70),(-20,60)))
    return f
def noite(k=lambda a:1.,topo=620):
    """escurece a tela e poe lua e estrelas"""
    def f(c,a,u):
        z=k(a)
        if z<=0:return
        c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=cor((14,16,62),170*z)));r=np.random.default_rng(4)
        for i in range(40):bola(c,r.uniform(20,W-20),r.uniform(30,topo),r.uniform(1.6,4.4),(255,250,220),230*z)
        c.saveLayer(None,None);bola(c,820,270,74,(255,248,214),255*z);c.drawCircle(788,252,66,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kDstOut));c.restore()
    return f
def tropa(n,x0=-420,x1=420,anda=0.,sem=3,foge=False):
    """soldados ao fundo, pequenos; anda = pontos por segundo"""
    def f(c,p,a):
        r=np.random.default_rng(sem)
        for i in range(n):
            x=x0+(x1-x0)*((i*.618)%1)+anda*a*(1+.3*((i*7)%3));y=-40+26*(i%4)-30;b=5*abs(S(a*9+i)) if anda else 1.5*S(a*2+i);k=.62+.08*(i%4);c.save();c.translate(x,y-b);c.scale(k*(1 if anda>=0 else -1),k);co=((150,70,60),(90,104,130),(120,110,70))[i%3]
            for s in(-1,1):p.risco([(s*12,-40),(s*12+(14*S(a*9+i)*s if anda else 0),6)],12,(196,146,110))
            p.forma([(-34,-120),(34,-120),(42,-30),(-42,-30)],co,4,sombra=(mix(co,(20,10,30),.45),(30,-30),(-30,-30)));p.forma(C_(0,-150,30,32),(206,152,108),4);p.forma([(-34,-154),(-28,-190),(0,-202),(28,-190),(34,-154)],(176,150,96),4);[bola(c,x_,-146,4,(24,14,14)) for x_ in(4,18)]
            p.risco([(40,-10),(40,-230)],6,(120,80,54)) if not foge else None;p.forma([(30,-228),(40,-262),(50,-228)],(200,206,214),3,suave=False) if not foge else None;c.restore()
    return f
def jarro_tocha(c,p):p.forma([(-30,40),(-44,-6),(-24,-44),(24,-44),(44,-6),(30,40)],(188,112,70),4,sombra=((126,68,54),(30,30),(-30,30)));p.forma([(-26,-44),(-20,-78),(0,-108),(18,-80),(26,-44)],(255,150,50),3);p.forma([(-12,-46),(-6,-68),(2,-82),(12,-46)],(255,228,120),0)
def corneta(c,p):tubo(p,[(-20,10),(30,-10),(70,-34)],14,(230,206,150),5);p.forma([(62,-46),(96,-74),(108,-40),(78,-22)],(230,206,150),4,sombra=((170,130,90),(100,-40),(70,-24)))
def pelo(c,p):
    """pelo de cabrito enrolado no antebraco (origem no pulso, braco para cima no desenho)"""
    r=np.random.default_rng(2);P=[]
    for i in range(26):
        g=i/26*6.283;k=1.22 if i%2 else .92;P.append((31*k*math.cos(g)+r.uniform(-3,3),-34+44*k*math.sin(g)+r.uniform(-3,3)))
    p.forma(P,(126,84,56),3.2,suave=False,sombra=((78,48,38),(24,-10),(-24,-50)))
    for i in range(34):x,y=r.uniform(-24,24),r.uniform(-68,-8);p.risco([(x,y),(x+r.uniform(-3,3),y+9),(x+r.uniform(-6,6),y+19)],3.2,((74,44,34),(172,122,84))[i%2],220,(0,.8),n=4)
pelo.braco=1
def travesseiro(c,p,pele=(168,112,78)):
    """travesseiro listrado pendurado pela ponta; a mao (origem) segura por cima, com os dedos a vista"""
    q=p.forma([(-14,-16),(16,-16),(44,2),(62,20),(56,78),(64,140),(10,132),(-46,142),(-38,80),(-46,22),(-34,0)],(226,232,246),4,sombra=((168,178,212),(50,40),(-30,120)))
    for x in(-22,8,38):p.risco([(x*.5+4,2),(x,50),(x*1.05,126)],7,(126,152,206),200)
    p.risco([(-10,-2),(-22,24)],2.6,(120,130,170));p.risco([(14,-2),(30,22)],2.6,(120,130,170))
    for i,x in enumerate((-15,-4,7,18)):p.forma([(x-6,-22),(x+6,-22),(x+7,-2),(x,5-(i in(0,3))*4),(x-7,-2)],pele,2.6)
def prato(c,p):p.forma([(-54,-6),(54,-6),(36,16),(-36,16)],(196,130,84),4);p.forma([(-44,-6),(-34,-34),(0,-46),(34,-34),(44,-6)],(160,84,54),3.6);[p.risco([(x,-54),(x+8,-68),(x,-82)],4,(255,255,255),170) for x in(-14,14)]
def chuva(k=lambda a:1.,n=120):
    def f(c,a,u):
        z=k(a);r=np.random.default_rng(1)
        for i in range(int(n*z)):x,y,v=r.uniform(-60,W),r.uniform(0,H),r.uniform(1500,2100);y=(y+v*a)%(H+80)-40;c.drawLine(x,y,x-9,y+46,skia.Paint(AntiAlias=True,Color=cor((214,236,255),190),StrokeWidth=4))
    return f
