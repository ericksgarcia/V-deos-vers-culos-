"""Cenarios dos episodios. Cada funcao devolve as camadas (imagem, profundidade) que estudio.fundo desenha. Ao ar livre o horizonte fica em y=-150; dentro de casa o rodape fica em y=-70."""
from estudio import *
GL=lambda y0,y1,*C:skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[cor(k) for k in C]))
def ret(c,x0,y0,x1,y1,pt):c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),pt)
def tubo(p,P,w,co,borda=7,bc=(24,14,14),n=10):
    """traco largo e liso, com contorno"""
    k=caminho(curva(np.asarray(P,float),False,n),False)
    for a,b in(((w+borda,bc),(w,co)) if borda else ((w,co),)):p.c.drawPath(k,skia.Paint(AntiAlias=True,Color=cor(b),Style=skia.Paint.kStroke_Style,StrokeWidth=a,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def halo(c,x,y,r,co,a,modo=skia.BlendMode.kSrcOver):c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,BlendMode=modo,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),r,[cor(co,a),cor(co,a*.35),cor(co,0)],[0,.45,1])))
def nuvem_(p,x,y,k,cc=(252,246,230),cs=(196,206,212)):
    q=p.forma([(x-150*k,y),(x-120*k,y-36*k),(x-70*k,y-44*k),(x-30*k,y-84*k),(x+34*k,y-78*k),(x+66*k,y-42*k),(x+120*k,y-40*k),(x+150*k,y),(x,y+12*k)],cc,2.4,contorno=mix(cs,(40,50,80),.6),sombra=(cs,(0,y-80*k),(0,y+12*k)));p.dentro(q);p.risco([(x-90*k,y-22*k),(x-20*k,y-34*k),(x+40*k,y-24*k)],2,mix(cs,(40,50,80),.3),160);p.fora()
def ceu(cores,sol=(420,-760,(255,248,220)),nuvens=((-560,-900,1.3),(120,-1080,1.),(760,-560,1.2),(-120,-560,.8)),estrelas=0):
    def f(c,p,r):
        ret(c,-1400,-2700,1400,200,GL(-1500,-120,*cores))
        for i in range(estrelas):x,y,z=r.uniform(-900,900),-140-1500*r.random(),r.uniform(1.5,4.5);c.drawCircle(x,y,z,skia.Paint(AntiAlias=True,Color=cor((255,250,226),r.uniform(90,240))))
        if sol:halo(c,sol[0],sol[1],380,(255,236,180),220);c.drawCircle(sol[0],sol[1],58,skia.Paint(AntiAlias=True,Color=cor(sol[2])))
        for n in nuvens:nuvem_(p,*n)
    return camada(-1400,-2700,1400,200,f,1.),.06
def morro(p,c,y,h,co,sem,fim=60,w=2.4,f=1.,claro=(240,214,160)):
    x=np.linspace(-1900,1900,70);Y=y-h*(.5+.3*np.sin(x*.0034*f+sem)+.2*np.sin(x*.009*f+sem*2));c.drawPath(caminho(np.vstack([np.c_[x,Y],[[1900,fim],[-1900,fim]]])),GL(y-h,fim,co,mix(co,claro,.45)));p.risco(np.c_[x,Y],w,mix(co,(40,40,50),.65),suave=False);return x,Y
def chao_(cores,det='areia',y0=-152,x1=2600):
    a,b,c3=cores
    def f(c,p,r):
        ret(c,-1700,y0,x1,900,skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,600)],[cor(a),cor(b),cor(c3)],[0,.28,1])));p.risco([(-1700,y0+1),(x1,y0+1)],2.4,mix(a,(30,20,20),.6),suave=False,ponta=(0,0));Y=lambda e_:y0+6+(740-y0*0)*r.random()**e_;es=mix(b,(50,30,30),.42)
        for i in range(330):y=Y(1.8);k=(y+260)/300;x=r.uniform(-1700,x1);w=r.uniform(10,40)*k;p.risco([(x,y),(x+w*.5,y-3*k),(x+w,y+1)],1.7*k,es,150,n=4)
        for i in range({'areia':110,'grama':60,'praia':40}[det]):y=Y(1.5);k=(y+300)/420;x=r.uniform(-1700,x1);z=r.uniform(3,9)*k;p.forma([(x-z*1.4,y),(x-z,y-z),(x+z*.6,y-z*1.1),(x+z*1.5,y),(x,y+z*.4)],mix(b,(210,206,200),.5),1.5*k,n=4,sombra=(mix(b,(70,60,80),.6),(x+z,y-z),(x-z,y)))
        for i in range({'areia':50,'grama':420,'praia':0}[det]):
            y=Y(1.4);k=(y+300)/420;x=r.uniform(-1700,x1)
            for j in range(5):q=r.uniform(-14,14)*k;p.risco([(x+j*3*k,y),(x+j*3*k+q*.4,y-12*k),(x+j*3*k+q,y-r.uniform(16,30)*k)],2.3*k,mix((96,140,60),(150,170,70),r.random()) if det=='grama' else (140,140,72),n=4)
        if det=='grama':
            for i in range(90):y=Y(1.3);k=(y+300)/420;x=r.uniform(-1700,x1);co=((236,96,96),(250,214,90),(244,240,250),(170,120,210))[i%4];[c.drawCircle(x+6*k*math.cos(q),y-22*k+6*k*math.sin(q),4*k,skia.Paint(AntiAlias=True,Color=cor(co))) for q in np.linspace(0,6.28,6)[:-1]];c.drawCircle(x,y-22*k,3.4*k,skia.Paint(AntiAlias=True,Color=cor((250,230,120))))
        if det=='praia':
            for i in range(26):
                y=Y(1.4);k=(y+300)/420;x=r.uniform(-1700,x1);q=p.forma([(x-11*k,y),(x-8*k,y-11*k),(x,y-14*k),(x+8*k,y-11*k),(x+11*k,y)],((246,206,190),(238,226,200),(226,170,150))[i%3],1.7*k);[p.risco([(x,y),(x+j*5*k,y-11*k)],1.2*k,(150,96,90),200,n=3) for j in(-1,0,1)]
    return camada(-1700,y0-1,x1,900,f,1.4),1.
def copa(p,x,y,k,co,cs,n=9,frutos=None,r=None):
    for i in range(n):
        a=i*2.4;d=70*k*(i/n)**.5*1.5;X,Y_=x+d*math.cos(a)*1.25,y+d*math.sin(a)*.8;R_=(62-i*1.5)*k;p.forma([(X+R_*math.cos(g)*(1+.1*(j%2)),Y_+R_*.86*math.sin(g)) for j,g in enumerate(np.linspace(0,6.283,11,endpoint=False))],mix(co,cs,(i%4)*.12),2.8,sombra=(cs,(X+R_*.4,Y_-R_*.7),(X-R_*.4,Y_+R_*.7)))
    if frutos:
        for i in range(9):a=i*2.1;X,Y_=x+k*(30+i*9)*math.cos(a)*1.1,y+k*(26+i*7)*math.sin(a);p.forma([(X+11*k*math.cos(g),Y_+12*k*math.sin(g)) for g in np.linspace(0,6.28,8)[:-1]],frutos,2.2,sombra=(mix(frutos,(60,10,50),.5),(X+6,Y_-8),(X-6,Y_+8)))
def tronco_(p,x,y,k,h=210):q=p.forma([(x-34*k,y),(x-20*k,y-40*k),(x-17*k,y-h*k),(x+17*k,y-h*k),(x+20*k,y-40*k),(x+40*k,y)],(134,92,62),3,sombra=((78,48,42),(x+20*k,0),(x-24*k,0)));p.dentro(q);[p.risco([(x+j*8*k,y-h*k),(x+j*8*k+5,y-h*k*.5),(x+j*10*k,y)],1.8,(74,46,38),200) for j in(-1,0,1)];p.fora()
def palmeira(p,x,y,k,r):
    X=[(x,y),(x+10*k,y-90*k),(x+4*k,y-190*k),(x+18*k,y-280*k)];tubo(p,X,19*k,(156,112,72),6);[p.risco([(x-2*k+6*k*math.sin(i),y-i*24*k-14*k),(x+14*k+4*k*math.sin(i),y-i*24*k-18*k)],2,(96,62,44)) for i in range(11)]
    for i,a in enumerate((-170,-145,-115,-85,-60,-30,-8)):
        g=math.radians(a);L=130*k;tx,ty=x+18*k,y-280*k;m=(tx+L*.55*math.cos(g),ty+L*.6*math.sin(g)-18*k);e_=(tx+L*math.cos(g),ty+L*.7*math.sin(g)+34*k);p.forma([(tx,ty),(m[0],m[1]-12*k),e_,(m[0],m[1]+14*k)],mix((92,146,72),(120,166,76),i%3/2),2.4,sombra=((48,92,62),(tx,ty-40),(tx,ty+50)))
# ---------------------------------------------------------------- casa por dentro
def interior(parede,piso,det=None,frente=None,rod=-70,tabuas=False,e=1.45):
    def f(c,p,r):
        a,b=parede;ret(c,-1300,-1500,1300,rod,GL(-1300,rod,b,a));k,l=piso;ret(c,-1300,rod,1300,900,GL(rod,700,k,l))
        for i in range(170):x,y=r.uniform(-1300,1300),r.uniform(-1450,rod-10);w=r.uniform(20,70);p.risco([(x,y),(x+w*.5,y-3),(x+w,y+2)],1.5,mix(a,(30,20,30),.45),70,n=4)
        if tabuas:
            for i in range(-18,19):p.risco([(i*70,rod),(i*70*3.4,900)],2.6,mix(l,(20,10,10),.5),220,n=3,ponta=(0,0))
            for i in range(60):y=rod+900*r.random()**1.5;x=r.uniform(-1200,1200);p.risco([(x,y),(x+30,y-1),(x+60,y+1)],1.6,mix(l,(20,10,10),.4),150,n=4)
        else:
            for i in range(130):y=rod+6+800*r.random()**1.6;q=(y-rod+90)/260;x=r.uniform(-1300,1300);p.risco([(x,y),(x+24*q,y-2*q),(x+50*q,y+1)],1.7*q,mix(k,(30,20,20),.45),130,n=4)
        p.risco([(-1300,rod),(1300,rod)],3.4,suave=False,ponta=(0,0))
        if det:det(c,p,r)
    L=[(camada(-1300,-1500,1300,900,f,e),1.)]
    return L
def janela_(c,p,x,y,w,h,ceu_=((30,44,96),(110,110,150)),fora=None,moldura=(120,78,50)):
    ret(c,x-w/2,y-h/2,x+w/2,y+h/2,GL(y-h/2,y+h/2,*ceu_));c.save();c.clipRect(skia.Rect.MakeLTRB(x-w/2,y-h/2,x+w/2,y+h/2))
    if fora:fora(c,p,x,y)
    c.restore();B=[(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)]
    tubo(p,[B[0],B[1],B[2],B[3],B[0],B[1]],12,moldura,6,n=1)
def pote(p,x,y,k,co=(188,112,70)):q=p.forma([(x-14*k,y-78*k),(x+14*k,y-78*k),(x+12*k,y-64*k),(x+36*k,y-36*k),(x+30*k,y-6*k),(x+16*k,y),(x-16*k,y),(x-30*k,y-6*k),(x-36*k,y-36*k),(x-12*k,y-64*k)],co,2.8,sombra=(mix(co,(40,10,30),.5),(x+26*k,0),(x-32*k,0)));p.dentro(q);p.risco([(x-40*k,y-40*k),(x,y-32*k),(x+40*k,y-40*k)],3,(240,214,170),200);p.fora()
def estrela5(p,x,y,r_,g=-90,co=(255,232,150),w=2.4):p.forma([(x+(r_ if i%2==0 else r_*.42)*math.cos(math.radians(g+i*36)),y+(r_ if i%2==0 else r_*.42)*math.sin(math.radians(g+i*36))) for i in range(10)],co,w,suave=False)
def lampiao(c,p,x,y,k=1.):halo(c,x,y,210*k,(255,196,110),120);p.forma([(x-26*k,y+4*k),(x+20*k,y+2*k),(x+34*k,y-6*k),(x+16*k,y+20*k),(x-18*k,y+20*k)],(196,128,76),2.4);p.forma([(x+34*k,y-8*k),(x+28*k,y-22*k),(x+36*k,y-42*k),(x+42*k,y-20*k)],(255,206,90),1.6)
def casa():
    """casa simples em Belem, de noite, com a estrela na janela"""
    def d(c,p,r):
        def fora(c,p,x,y):
            for i in range(26):c.drawCircle(x+r.uniform(-100,100),y+r.uniform(-120,80),r.uniform(1,2.6),skia.Paint(AntiAlias=True,Color=cor((255,250,230),200)))
            halo(c,x+16,y-40,110,(255,236,170),200);estrela5(p,x+16,y-40,34);p.forma([(x-140,y+140),(x-90,y+70),(x-20,y+100),(x+60,y+60),(x+140,y+140)],(60,60,96),2)
        janela_(c,p,-20,-560,200,240,((26,36,86),(96,96,150)),fora)
        for x in(-900,-430,420,900):tubo(p,[(x,-1450),(x+4,-76)],23,(128,84,54))
        for y in(-860,):tubo(p,[(-1300,y),(1300,y+6)],30,(140,94,60))
        for x,y in((-250,-470),(260,-470)):p.forma([(x-80,y),(x+80,y),(x+76,y+14),(x-76,y+14)],(128,84,54),2.6,suave=False)
        pote(p,-290,-470,.75);pote(p,-222,-470,.6,(120,140,120));lampiao(c,p,262,-492,1.);pote(p,-560,-58,1.5);pote(p,560,-54,1.7,(170,120,84));pote(p,650,-40,1.1,(120,130,140))
        p.forma([(-420,34),(420,34),(560,150),(-560,150)],(150,64,62),3,suave=False,sombra=((104,40,52),(0,34),(0,150)));[p.risco([(-470+i*0,58+i*30),(470,58+i*30)],4,(226,180,110),200,n=3) for i in range(3)]
    return interior(((204,160,112),(120,84,78)),((168,122,84),(104,70,60)),d)
def eden():
    def longe(c,p,r):morro(p,c,-150,230,(120,170,150),1.);x,Y=morro(p,c,-140,150,(110,160,96),4.);[copa(p,X,np.interp(X,x,Y)-10,.42,(120,170,84),(56,112,70),7) for X in range(-1500,1501,150)]
    def meio(c,p,r):
        ret(c,-1900,-152,1900,80,GL(-150,0,(128,176,84),(120,170,78)))
        p.forma([(-620,-148),(-420,-150),(-260,-60),(-420,40),(-900,60),(-700,-60)],(112,190,206),2.6,sombra=((70,140,180),(0,-140),(0,40)));[p.risco([(-640+i*40,-110+i*18),(-560+i*40,-114+i*18),(-500+i*40,-108+i*18)],2.4,(220,244,246),220) for i in range(6)]
        for x,k,f in((-760,1.15,None),(-330,.95,(244,176,60)),(330,1.05,None),(760,1.2,(200,70,110)),(1200,1.,None),(-1200,1.,None)):tronco_(p,x,-96,k);copa(p,x,-96-270*k,k*1.05,(128,176,78),(52,106,66),10,f)
    return[ceu([(96,170,206),(168,216,214),(252,240,196)]),(camada(-1900,-520,1900,60,longe,1.3),.22),(camada(-1900,-620,1900,80,meio,1.6),.6),chao_(((132,178,84),(142,186,90),(84,130,66)),'grama')]
def arbusto(k=1.,co=(116,166,76),cs=(48,100,62)):
    def f(c,p):
        for i,(x,y,r_) in enumerate(((-130,-30,60),(130,-34,62),(-70,-70,66),(74,-74,68),(0,-92,70),(-20,-36,74),(66,-20,60),(-90,0,60),(0,0,66),(110,6,54))):p.forma([((x+r_*math.cos(g)*(1+.09*(j%2)))*k,(y+r_*.86*math.sin(g))*k) for j,g in enumerate(np.linspace(0,6.283,12,endpoint=False))],mix(co,cs,(i%4)*.1),3,sombra=(cs,(x*k+30,(y-50)*k),(x*k-20,(y+50)*k)))
        for i in range(18):x,y=-120+(i*53)%240,-100+(i*37)%110;p.risco([(x*k,y*k),((x+7)*k,(y-9)*k),((x+16)*k,(y-7)*k)],2,cs,200,n=4)
    return f
def praia_():
    """praia do mar Vermelho"""
    def mar(c,p,r):
        ret(c,-1900,-210,1900,60,GL(-210,20,(44,120,160),(96,190,196)))
        for i in range(90):y=-206+200*r.random()**1.4;k=(y+260)/200;x=r.uniform(-1900,1900);p.risco([(x,y),(x+26*k,y-5*k),(x+60*k,y)],2.6*k,(226,246,246),220,n=5)
        x=np.linspace(-1900,1900,90);p.forma(np.vstack([np.c_[x,-12+8*np.sin(x*.02)],[[1900,60],[-1900,60]]]),(240,250,248),3,suave=False,contorno=(110,170,180))
    return[ceu([(70,140,184),(160,206,212),(252,230,184)]),(camada(-1900,-420,1900,60,lambda c,p,r:morro(p,c,-196,170,(168,150,150),2.),1.3),.2),(camada(-1900,-212,1900,60,mar,1.5),.62),chao_(((226,196,140),(230,200,144),(180,140,98)),'praia',-30)]
def mar_aberto():
    """caminho seco entre duas paredes de agua"""
    def par(c,p,r):
        for s in(-1,1):
            P=[(s*150,-190),(s*230,-420),(s*330,-900),(s*420,-1500),(s*2000,-1500),(s*2000,300),(s*620,300),(s*300,-60)];q=p.forma(P,(64,150,184),4,sombra=((26,84,136),(s*200,-800),(s*900,-200)));p.dentro(q)
            for i in range(46):
                u=r.random();x=s*(190+900*r.random()**1.2);y=-1400+1500*u;p.risco([(x,y),(x+s*16,y+36),(x+s*8,y+80)],r.uniform(2,5),(180,230,236),150,n=5)
            for i in range(9):
                x,y=s*(360+r.uniform(0,420)),r.uniform(-800,-120);z=r.uniform(.6,1.2);co=((246,170,80),(236,110,110),(250,220,110))[i%3];p.forma([(x-30*z,y),(x-6*z,y-14*z),(x+22*z,y),(x+40*z,y-14*z),(x+38*z,y+14*z),(x+22*z,y+2*z),(x-6*z,y+14*z)],co,2);c.drawCircle(x-16*z,y-3*z,3*z,skia.Paint(AntiAlias=True,Color=cor((20,14,14))))
            p.fora();Y=np.linspace(-1500,-190,40);X=s*np.interp(Y,[-1500,-900,-420,-190],[420,330,230,150]);tubo(p,np.c_[X+9*np.sin(Y*.05),Y],20,(238,250,250),6,(90,150,180));tubo(p,np.c_[X+9*np.sin(Y*.05+.6)+s*26,Y],6,(190,232,238),0)
    return[ceu([(70,140,184),(170,212,214),(255,238,190)],(0,-420,(255,250,226)),()),(camada(-2000,-1500,2000,300,par,1.1),.8),chao_(((206,176,124),(214,184,130),(150,116,84)),'praia')]
def deserto():
    def longe(c,p,r):morro(p,c,-150,240,(226,180,130),1.5,f=.8);morro(p,c,-140,130,(216,166,106),4.4)
    return[ceu([(236,150,90),(246,196,120),(255,232,176)],(300,-700,(255,250,220)),((-500,-900,1.),)),(camada(-1900,-520,1900,60,longe,1.3),.3),chao_(((218,172,108),(224,178,112),(166,116,76)))]
def salao():
    """salao de beleza antigo"""
    def d(c,p,r):
        for x in range(-1260,1300,90):p.risco([(x,-1400),(x,-74)],10,(236,176,160),120,n=2,ponta=(0,0))
        for x in(-330,330):
            q=p.forma([(x+118*math.cos(g),-420+170*math.sin(g)) for g in np.linspace(0,6.283,20,endpoint=False)],(222,172,74),4,sombra=((150,90,48),(x+90,-560),(x-90,-280)));q=p.forma([(x+98*math.cos(g),-420+148*math.sin(g)) for g in np.linspace(0,6.283,20,endpoint=False)],(196,226,232),3,sombra=((130,170,192),(x+60,-540),(x-60,-300)));p.dentro(q);[p.risco([(x-70+i*34,-330),(x+10+i*34,-510)],9,(240,250,252),150,n=2) for i in range(2)];p.fora()
        p.forma([(-520,-196),(520,-196),(520,-176),(-520,-176)],(150,98,62),3,suave=False)
        for i,x in enumerate((-470,-420,-240,-190,-130,180,240,440,490)):pote(p,x,-196,.55+.12*(i%3),((90,150,150),(200,110,120),(222,190,110),(130,110,170))[i%4])
        p.forma([(-560,-860),(560,-860),(540,-700),(280,-742),(0,-700),(-280,-742),(-540,-700)],(170,56,84),3.4,sombra=((110,30,66),(0,-860),(0,-700)))
    return interior(((246,206,186),(200,140,140)),((176,120,96),(112,70,70)),d,tabuas=True)
def trono():
    def d(c,p,r):
        for x in(-760,-380,380,760):
            q=p.forma([(x-46,-1400),(x+46,-1400),(x+46,-100),(x-46,-100)],(240,224,190),3.4,suave=False,sombra=((170,140,130),(x+40,0),(x-46,0)));p.dentro(q);[p.risco([(x+j,-1400),(x+j,-100)],3,(180,150,130),200,n=2,ponta=(0,0)) for j in(-26,-8,12,30)];p.fora();p.forma([(x-66,-108),(x+66,-108),(x+74,-62),(x-74,-62)],(222,172,74),3.2,suave=False,sombra=((150,96,48),(x+60,0),(x-60,0)))
        for s in(-1,1):p.forma([(s*330,-1400),(s*120,-1400),(s*170,-900),(s*300,-560),(s*334,-560)],(130,40,60),3.4,sombra=((80,20,50),(s*140,0),(s*330,0)));tubo(p,[(s*206,-756),(s*334,-690)],9,(222,172,74),5)
        q=p.forma([(-130,-70),(-130,-420),(-104,-560),(-50,-620),(0,-650),(50,-620),(104,-560),(130,-420),(130,-70)],(222,172,74),4,sombra=((140,84,44),(110,-560),(-120,-100)));p.forma([(-96,-100),(-96,-420),(-60,-540),(0,-580),(60,-540),(96,-420),(96,-100)],(150,44,66),3,sombra=((92,24,54),(80,-500),(-80,-100)));estrela5(p,0,-606,20);[c.drawCircle(x,-470+abs(x),7,skia.Paint(AntiAlias=True,Color=cor((236,200,110)))) for x in(-60,0,60)]
        p.forma([(-150,-70),(150,-70),(420,900),(-420,900)],(160,44,60),3.4,suave=False,sombra=((110,26,50),(0,-70),(0,600)));[p.risco([(s*134,-70),(s*392,900)],8,(222,172,74),n=2,ponta=(0,0)) for s in(-1,1)]
    return interior(((206,176,160),(110,76,110)),((214,190,160),(150,116,110)),d)
def arca():
    def d(c,p,r):
        for j in range(17):y=-70-j*82;p.risco([(-1300,y),(1300,y)],3.4,(58,34,28),n=2,ponta=(0,0))
        for i in range(60):x,y=r.uniform(-1250,1250),-70-82*r.integers(0,16)-r.uniform(14,66);p.risco([(x,y),(x+50,y-3),(x+110,y+2)],2,(84,52,38),190)
        for x in(-980,-560,-300,300,560,980):tubo(p,[(x,-1450),(x*.98,-90)],43,(150,102,64));[c.drawCircle(x,-120-i*160,6,skia.Paint(AntiAlias=True,Color=cor((60,40,40)))) for i in range(8)]
        def fora(c,p,x,y):
            [p.risco([(x-130+i*13,y-130+(i*47)%90),(x-140+i*13,y-90+(i*47)%90)],2.6,(200,220,236),200,n=2) for i in range(22)];p.forma([(x-140,y+140),(x-140,y+50),(x-60,y+36),(x+10,y+56),(x+80,y+34),(x+140,y+50),(x+140,y+140)],(50,90,124),2.6)
        janela_(c,p,0,-600,230,200,((70,84,110),(130,146,160)),fora,(110,70,46));lampiao(c,p,-430,-470,1.2);lampiao(c,p,430,-470,1.2)
        for x,k in((-640,1.),(640,1.1)):
            q=p.forma([(x-80*k,-160*k),(x+80*k,-160*k),(x+80*k,0),(x-80*k,0)],(170,118,72),3.2,suave=False,sombra=((104,64,48),(x+70,0),(x-80,0)));[p.risco([(x-80*k,-j*40*k),(x+80*k,-j*40*k)],2.6,(74,44,34),n=2) for j in(1,2,3)]
        p.forma([(-560,-160),(-520,-196),(-480,-170),(-440,-200),(-400,-164),(-420,-150),(-540,-150)],(226,190,100),2.4) if 0 else None
    return interior(((170,116,74),(74,48,44)),((150,102,66),(84,54,46)),d,tabuas=True)
def egito():
    def longe(c,p,r):
        for x,h in((-620,330),(-240,430),(330,300)):p.forma([(x-h*.95,-140),(x,-140-h),(x+h*.95,-140)],(232,196,128),3,suave=False,sombra=((190,146,96),(x+h*.3,0),(x-h*.5,0)));p.forma([(x,-140-h),(x+h*.95,-140),(x+h*.2,-140)],(250,220,156),2,suave=False);[p.risco([(x-h*.95*(1-j/8),-140-h*j/8),(x+h*.95*(1-j/8),-140-h*j/8)],1.6,(170,126,84),150,n=2) for j in range(1,8)]
    def nilo(c,p,r):
        ret(c,-1900,-152,1900,70,GL(-152,40,(70,150,170),(110,186,186)));[p.risco([(x,y),(x+34,y-4),(x+70,y)],2.6,(216,242,238),210,n=4) for x,y in((r.uniform(-1900,1900),-148+130*r.random()) for _ in range(70))]
        for x in range(-1800,1801,46):
            for j in range(3):X=x+j*9+r.uniform(-8,8);h=r.uniform(40,90);p.risco([(X,40),(X+4,40-h*.6),(X+r.uniform(-10,14),40-h)],4,(96,140,70),ponta=(0,.4),n=4)
        for x in(-700,-300,340,760):palmeira(p,x,34,1.25,r)
    return[ceu([(80,160,200),(170,214,206),(255,232,172)]),(camada(-1900,-620,1900,60,longe,1.3),.24),(camada(-1900,-640,1900,70,nilo,1.5),.7),chao_(((226,188,122),(232,194,128),(176,130,86)),'areia',-20)]
def peixe_dentro():
    """barriga do peixe grande"""
    def d(c,p,r):
        halo(c,0,-420,900,(236,130,130),120)
        for i in range(-6,7):
            x=i*170;P=[(x*.5,-1450),(x*.86,-900),(x*1.05,-420),(x*.95,-60)];tubo(p,P,46,(238,206,186),12,(70,20,44));tubo(p,[(a-10,b) for a,b in P],8,(255,240,224),0)
        for i in range(40):x,y=r.uniform(-1200,1200),r.uniform(-1300,-90);p.risco([(x,y),(x+16,y+20),(x+6,y+44)],3,(120,34,62),130)
        p.forma([(-1300,-66),(-700,-84),(-200,-62),(300,-86),(800,-64),(1300,-80),(1300,900),(-1300,900)],(176,70,90),3.4,sombra=((110,34,66),(0,-70),(0,600)))
        for x,y,w in((-420,60,150),(330,120,190),(-60,330,260),(520,360,160),(-560,420,190)):p.forma([(x+w*math.cos(g),y+w*.17*math.sin(g)) for g in np.linspace(0,6.283,14,endpoint=False)],(130,196,196),2.6,sombra=((80,140,160),(x,y-20),(x,y+26)));p.risco([(x-w*.5,y-4),(x,y-9),(x+w*.4,y-4)],2.6,(230,250,250),220)
    return interior(((190,80,100),(84,26,56)),((176,70,90),(110,34,66)),d)
def reparticao():
    """escritorio publico antigo: prateleiras de pergaminho, janela e fila de cordinhas"""
    def d(c,p,r):
        for s in(-1,1):
            x0=s*400
            for j,y in enumerate((-640,-500,-360,-220)):
                p.forma([(x0-190,y),(x0+190,y),(x0+190,y+16),(x0-190,y+16)],(128,88,60),2.6,suave=False)
                for i in range(9):
                    x=x0-168+i*42+r.uniform(-6,6);h=r.uniform(60,96);co=mix((240,222,180),(206,176,130),r.random());q=p.forma([(x-14,y),(x-14,y-h),(x+14,y-h),(x+14,y)],co,2.2,suave=False,sombra=(mix(co,(90,60,50),.4),(x+12,0),(x-14,0)));p.forma([(x+14*math.cos(g),y-h+6*math.sin(g)) for g in np.linspace(0,6.283,10,endpoint=False)],mix(co,(255,250,230),.4),1.8)
            p.forma([(x0-206,-720),(x0-190,-720),(x0-190,-70),(x0-206,-70)],(110,74,52),2.6,suave=False);p.forma([(x0+190,-720),(x0+206,-720),(x0+206,-70),(x0+190,-70)],(110,74,52),2.6,suave=False)
        janela_(c,p,0,-650,190,190,((120,190,220),(230,236,214)),lambda c,p,x,y:nuvem_(p,x-10,y+30,.5))
        p.forma([(-1300,-150),(1300,-150),(1300,-138),(-1300,-138)],(150,120,110),2,suave=False)
    return interior(((214,210,184),(150,150,140)),((176,156,140),(120,100,100)),d)
def tenda():
    """tenda por dentro: pano listrado, mastro, tapete e lampioes"""
    def d(c,p,r):
        for i in range(-9,9):
            x=i*150;p.forma([(x*.35,-1450),((x+75)*.35,-1450),(x+75,-70),(x,-70)],(196,120,84) if i%2 else (170,84,66),2,suave=False)
        for i in range(-5,6):p.risco([(i*90,-1450),(i*262,-70)],3,(96,50,46),160,n=2)
        for x in(-560,560):tubo(p,[(x*.6,-1450),(x,-60)],24,(140,94,62))
        q=p.forma([(-150,-70),(-120,-420),(0,-560),(120,-420),(150,-70)],(120,186,210),4,suave=False);p.dentro(q);p.forma([(-300,-70),(-300,-170),(-60,-210),(120,-180),(300,-220),(300,-70)],(226,190,126),3);p.fora();p.forma([(-150,-70),(-196,-70),(-150,-430),(0,-580),(0,-550),(-116,-416)],(214,150,104),3.4);p.forma([(150,-70),(196,-70),(150,-430),(0,-580),(0,-550),(116,-416)],(214,150,104),3.4)
        lampiao(c,p,-330,-520,1.2);lampiao(c,p,330,-520,1.2);pote(p,-470,-30,1.5);pote(p,480,-26,1.3,(150,120,90))
        p.forma([(-430,20),(430,20),(560,230),(-560,230)],(150,50,56),4,suave=False);[p.risco([(-450-j*26,40+j*56),(450+j*26,40+j*56)],7,(226,180,96),n=2,ponta=(0,0)) for j in range(4)]
    return interior(((190,110,80),(110,56,56)),((206,160,110),(140,92,74)),d)
CEN=dict(tenda=tenda,reparticao=reparticao,casa=casa,eden=eden,praia=praia_,mar_aberto=mar_aberto,deserto=deserto,salao=salao,trono=trono,arca=arca,egito=egito,peixe=peixe_dentro,vale=vale)
