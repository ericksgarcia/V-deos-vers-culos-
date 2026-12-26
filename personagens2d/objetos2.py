"""Objetos e cenarios dos lotes 04 a 06. Origem no meio da base, sempre em nanquim."""
from objetos import *
import cenarios as ce
MAD,MAD_S=(168,116,74),(104,64,50)
def fala_de():
    import filme;return min(1,filme.VOZ[0]*1.5)
def nada(*a):pass
# ---------- coisas
def machado(cabo=True,lam=True,lado=1):
    def f(c,p):
        c.scale(lado,1)
        if cabo:tubo(p,[(0,40),(4,-40),(0,-120)],13,(150,100,62),5)
        if lam:p.forma([(-6,-128),(-58,-150),(-74,-108),(-60,-72),(-6,-94),(14,-92),(14,-128)],(176,186,198),3.6,suave=False,sombra=((108,118,140),(0,-100),(-70,-110)));p.risco([(-62,-142),(-72,-108),(-60,-80)],3,(240,246,250))
    return f
def graveto(c,p):tubo(p,[(-46,6),(0,-4),(44,4)],10,(140,94,60),5);p.risco([(10,-6),(22,-24)],5,(110,70,48))
def saco(txt='',co=(176,130,82),k=1.):
    def f(c,p):c.scale(k,k);q=p.forma([(-18,-96),(18,-96),(14,-80),(48,-50),(56,-10),(40,2),(-40,2),(-56,-10),(-48,-50),(-14,-80)],co,3.6,sombra=(mix(co,(60,20,40),.5),(40,0),(-50,-10)));p.risco([(-22,-80),(0,-76),(22,-80)],6,(110,66,46));rotulo(c,txt,0,-30,30,(90,46,34)) if txt else None
    return f
def queijo(c,p):p.forma([(-60,-4),(56,-30),(60,-2),(56,26),(-56,28)],(250,214,106),3.6,suave=False,sombra=((206,150,60),(0,28),(0,-20)));[p.forma(C_(x,y,r_),(222,170,70),2) for x,y,r_ in((-20,8,8),(18,-4,6),(34,12,7))]
def pote_maos(c,p):c.translate(0,34);pote(p,0,0,.95)
def panela(fumaca=0.,co=(96,92,104)):
    def f(c,p,a):
        p.forma([(-90,-70),(90,-70),(78,-8),(40,6),(-40,6),(-78,-8)],co,4,sombra=((54,50,66),(70,0),(-80,-20)));p.forma(C_(0,-72,92,16,.2),(196,120,70),3.4);tubo(p,[(-90,-52),(-112,-46),(-94,-34)],8,co,5);tubo(p,[(90,-52),(112,-46),(94,-34)],8,co,5)
        z=fumaca(a) if callable(fumaca) else fumaca
        for i in range(int(10*z)):h=(a*.55+i*.21)%1.;c.drawCircle(30*S(i*2.1+h*4),-90-330*h,(18+60*h)*min(1.3,z),skia.Paint(AntiAlias=True,Color=cor((74,66,74),150*(1-h))))
        if 0<z<.3:[p.risco([(x,-96),(x+10*S(a*3+x),-124),(x-6,-152)],5,(255,255,255),170) for x in(-30,8,40)]
    return f
def sal_(c,p):[bola(c,x*9-40+((x*7)%5),4+((x*13)%7),7,(248,246,240)) for x in range(10)]
def moscas(n=9,r_=90,cy=-120):
    def f(c,p,a):
        for i in range(n):x,y=r_*S(a*(3+i*.4)+i*2),cy+r_*.7*S(a*(4.1-i*.2)+i*1.3);c.drawOval(skia.Rect.MakeXYWH(x-9,y-11,9,6),skia.Paint(AntiAlias=True,Color=cor((230,236,246),190)));c.drawOval(skia.Rect.MakeXYWH(x,y-11,9,6),skia.Paint(AntiAlias=True,Color=cor((230,236,246),190)));bola(c,x,y,5,(30,24,30))
    return f
def verme(c,p,a,x=0,y=0,k=1.,t=0.):
    e=4*S(a*7+t);c.save();c.translate(x,y);c.scale(k,k);tubo(p,[(-26,0),(-10,-8-e),(8,0),(24,-12+e)],13,(240,222,170),4.6);olhos(c,p,24,-18+e,4,2);c.restore()
def pote_mana(aberto=0.,podre=False):
    """pote grande; podre=True: o que esta dentro se mexe"""
    def f(c,p,a):
        o=aberto(a) if callable(aberto) else aberto;c.save();c.scale(2.1,2.1);pote(p,0,0,1.);c.restore();p.forma(C_(0,-164,34,14,.3),(90,50,40),3)
        if podre and o>.2:verme(c,p,a,-14,-168-14*o,.9);verme(c,p,a,18,-172-10*o,.8,2.);moscas(8,80,-240)(c,p,a)
        p.forma([(-40-90*o,-166-10*o),(-34-90*o,-184-14*o),(34-90*o,-184-26*o),(40-90*o,-166-22*o)],(214,150,96),3.4,suave=False);p.forma(C_(-90*o,-192-20*o,9),(214,150,96),3)
    return f
def potes_fila(L,y=0,cheio=None):
    """L=[(x,k)...]; cheio(a)=quantos ja tem oleo brilhando"""
    CO=((188,112,70),(120,140,120),(170,120,84),(150,90,96),(120,130,150),(200,150,90))
    def f(c,p,a):
        n=cheio(a) if callable(cheio) else (len(L) if cheio is None else cheio)
        for i,(x,k) in enumerate(L):
            pote(p,x,y,k,CO[i%6])
            if i<n:p.forma(C_(x,y-78*k,14*k,10,.45),(250,206,70),2)
    return f
def jorro(x0,y0,x1,y1,co=(250,206,70),ate=99.):
    def f(c,p,a):
        if a<ate:tubo(p,[(x0,y0),((x0+x1)/2+6*S(a*9),y0+14),(x1,(y0+y1)/2),(x1+2*S(a*13),y1)],13,co,5)
    return f
def talha(co=(196,186,176)):
    """talha de pedra, das grandes"""
    def f(c,p):q=p.forma([(-52,-190),(52,-190),(48,-168),(84,-120),(80,-40),(50,0),(-50,0),(-80,-40),(-84,-120),(-48,-168)],co,4.4,sombra=(mix(co,(60,40,80),.5),(60,0),(-74,-20)));p.dentro(q);[p.risco([(-90,y),(0,y+9),(90,y)],4,mix(co,(60,40,60),.4),200) for y in(-128,-108)];p.fora();p.forma(C_(0,-190,54,14,.26),(120,30,60),3.6)
    return f
def moeda_(c,p):p.forma(C_(0,0,26),(246,206,92),3.4,sombra=((190,136,50),(20,0),(-20,0)));p.forma(C_(0,0,15),(250,222,130),2)
def coroa_mao(c,p):coroa_(c,p)
def trombeta(c,p):p.forma([(-10,-6),(60,-30),(110,-66),(132,-46),(120,-10),(70,2),(-8,8)],(236,214,170),3.6,sombra=((176,140,104),(80,10),(60,-40)));p.forma(C_(127,-34,20,10,1.),(120,80,60),3)
def marmita(c,p,a):p.forma(C_(0,0,64,16,.3),(150,110,80),3.6);p.forma([(-46,-4),(-42,-30),(-10,-44),(26,-40),(46,-20),(46,-2)],(222,160,92),3.6,sombra=((170,104,60),(30,0),(-30,-30)));[p.risco([(-24+i*20,-34),(-16+i*20,-22)],3,(150,90,56)) for i in range(3)];[p.risco([(x,-52),(x+8*S(a*3+x),-74),(x-4,-98)],4.5,(255,255,255),180) for x in(-16,16)]
def linha_vara(c,p):tubo(p,[(0,40),(0,-150)],9,(140,94,60),4)
def lista_(titulo='LISTA',n=6):
    def f(c,p):p.forma([(-52,-110),(50,-114),(54,60),(48,96),(-50,90)],(250,240,214),3.2,suave=False,sombra=((206,186,150),(46,0),(-50,0)));rotulo(c,titulo,0,-86,22,(170,36,44));[p.risco([(-36,-54+i*22),(34 if i%2 else 18,-54+i*22)],3,(120,100,96),210) for i in range(n)]
    return f
def nuvem_negra(k=1.):
    def f(c,p):c.scale(k,k);nuvem_(p,0,0,1.6,(96,100,122),(54,56,80))
    return f
# ---------- bichos
def leao(dorme=0.,k=1.,ronca=False):
    """leao deitado, virado para a esquerda; dorme(a) 0 acordado 1 dormindo"""
    def f(c,p,a):
        z=dorme(a) if callable(dorme) else dorme;b=4*S(a*1.7);g,s=(232,178,96),(176,116,60);J,JS=(162,88,44),(100,48,34)
        c.scale(k,k);tubo(p,[(190,-40),(250,-20),(272+8*S(a*1.3),-66)],15,g,6);p.forma(C_(274+8*S(a*1.3),-74,20,9),J,3.6)
        p.forma([(-40,-10),(-30,-110+b*.5),(60,-138+b),(160,-120+b),(214,-56),(206,-4)],g,4.6,sombra=(s,(120,0),(60,-130)));p.forma([(110,-6),(120,-70),(176,-78),(216,-30),(200,0)],g,4,sombra=(s,(190,0),(130,-70)));p.forma([(60,-26),(190,-24),(196,2),(60,2)],g,3.8)
        p.forma([(-170,-26),(-40,-34),(-20,2),(-176,2)],g,4);[p.risco([(-160+i*14,-16),(-162+i*14,0)],2.6,s) for i in(0,1,2)]
        y=-128+b*.6+34*z;p.forma([(-90+q*math.cos(i*.449),y+q*math.sin(i*.449)) for i in range(14) for q in [(104,86)[i%2]]],J,4.8,sombra=(JS,(-20,y+70),(-130,y-60)));[p.risco([(-90+58*math.cos(i*.7),y+58*math.sin(i*.7)),(-90+84*math.cos(i*.7+.1),y+84*math.sin(i*.7+.1))],3,JS,190) for i in range(9)]
        for d in(-1,1):p.forma(C_(-90+d*52,y-56,19),g,3.6)
        p.forma([(-150,y-10),(-132,y-52),(-90,y-62),(-48,y-52),(-30,y-10),(-52,y+44),(-90,y+56),(-128,y+44)],g,4.2,sombra=(s,(-50,y+40),(-120,y-40)));p.forma(C_(-90,y+26,34,12,.72),(250,226,180),3)
        p.forma([(-104,y+4),(-76,y+4),(-90,y+20)],(110,56,56),2.6);p.risco([(-90,y+20),(-90,y+32)],3);p.risco([(-112,y+34),(-90,y+32),(-68,y+34)],3.4)
        if z>.5 or a%3.1>2.95:[p.risco([(-90+d*30-13,y-12),(-90+d*30,y-6),(-90+d*30+13,y-12)],4.4) for d in(-1,1)]
        else:olhos(c,p,-90,y-14,11,5.2,-.5,.1)
        if ronca and z>.5:
            for i in range(3):h=(a*.45+i/3)%1;rotulo(c,'Z',-40+70*h,y-110-120*h,30+26*h,(250,250,255))
    return f
def mula(boca=fala_de,brava=lambda a:0.):
    """mula virada para a direita, com cara de cansada; boca() de 0 a 1"""
    def f(c,p,a):
        o=boca();g,s=(158,128,110),(100,76,76);cr=(84,58,54);b=2.4*S(a*2.1)
        for x in(-96,54):p.forma(R_(x-15,-110,x+15,0),s,4,suave=False);p.forma(R_(x-17,-14,x+17,2),(60,44,48),3,suave=False)
        tubo(p,[(-150,-190),(-184,-150),(-180+14*S(a*2.6),-96)],11,g,5);p.forma(C_(-180+14*S(a*2.6),-84,13,8,1.5),cr,3)
        p.forma([(-150,-150),(-140,-214+b),(-40,-222+b),(70,-222+b),(110,-160),(80,-104),(-120,-102)],g,4.8,sombra=(s,(20,-90),(-20,-210)))
        for x in(-122,78):p.forma([(x-18,-130),(x+20,-130),(x+16,-4),(x-14,-4)],g,4.2,suave=False,sombra=(s,(x+18,0),(x-16,0)));p.forma(R_(x-18,-16,x+20,2),(60,44,48),3.4,suave=False)
        p.forma([(-70,-226+b),(30,-226+b),(44,-150),(-84,-150)],(176,60,64),4,suave=False,sombra=((112,34,56),(0,-150),(0,-220)));p.risco([(-78,-164),(40,-164)],6,(236,190,96))
        p.forma([(50,-206+b),(96,-330+b),(150,-330+b),(150,-250+b),(112,-150)],g,4.6,sombra=(s,(130,-160),(70,-250)));p.forma([(44,-216+b),(82,-338+b),(104,-346+b),(98,-300+b),(66,-206+b)],cr,3.8)
        for d in(0,34):p.forma([(98+d,-346+b),(80+d*1.3,-420+b+4*S(a*3+d)),(104+d*1.2,-438+b+4*S(a*3+d)),(126+d,-352+b)],g,4,sombra=((200,150,150),(112+d,-360),(96+d,-420)))
        q=30*o;p.forma([(150,-272+b+q),(214,-262+b+q),(238,-250+b+q),(226,-232+b+q),(150,-240+b+q)],(196,160,146),4);(p.forma([(168,-280+b),(222,-268+b),(214,-254+b+q*.8),(168,-256+b+q*.7)],(120,44,56),2.6),p.forma(R_(196,-274+b,222,-262+b),(252,248,230),2,suave=False)) if o>.12 else None
        p.forma([(84,-300+b),(96,-352+b),(140,-364+b),(180,-338+b),(236,-306+b),(250,-282+b),(236,-264+b),(180,-268+b),(120,-256+b)],g,4.6,sombra=(s,(160,-256),(120,-350)));p.forma([(196,-322+b),(238,-304+b),(250,-282+b),(236,-264+b),(196,-268+b)],(206,172,158),3.4)
        p.forma(C_(232,-292+b,5,8,1.3),(70,46,52),1.6);olhos(c,p,148,-318+b,14,1.7,.5,.1);[p.forma([(148+d*12-15,-318+b),(148+d*12-13,-335+b),(148+d*12+13,-335+b),(148+d*12+15,-318+b)],s,2.6) for d in(-1,1)]
    return f
# ---------- construcoes
def barco(k=1.,mastro=True):
    """barco de pesca visto de lado; quem esta dentro fica atras do casco"""
    def f(c,p):c.scale(k,k);q=p.forma([(-400,-150),(-360,-60),(-280,30),(270,34),(370,-60),(420,-170),(330,-126),(200,-108),(-200,-104),(-330,-122)],MAD,5.4,sombra=(MAD_S,(0,40),(0,-90)));p.dentro(q);[p.risco([(-420,y-40*(abs(0)/1)),(-200,y+8),(200,y+6),(420,y-46)],3.4,(96,58,48),220) for y in(-78,-44,-10)];p.fora();tubo(p,[(-398,-150),(-330,-120),(-200,-104),(200,-108),(330,-126),(418,-170)],15,(206,152,100),6)
    return f
def mastro(c,p,a):b=14*S(a*1.8);tubo(p,[(0,-60),(4,-760)],17,(140,94,62),6);p.forma([(14,-740),(190+b,-640),(230+b,-420),(170+b,-270),(14,-250)],(240,226,198),4.6,sombra=((190,170,160),(40,-300),(190,-600)));p.risco([(14,-500),(120+b,-470),(222+b,-480)],3,(170,150,140))
def ondas_(y=30,co=(70,150,186),alt=26,vel=1.,x0=-1500,x1=1500,a_=255):
    """faixa de mar que passa na frente"""
    def f(c,p,a):
        x=np.linspace(x0,x1,110);Y=y+alt*np.sin(x*.012+a*2.2*vel)+alt*.5*np.sin(x*.027-a*3.1*vel);k=caminho(np.vstack([np.c_[x,Y],[[x1,1400],[x0,1400]]]));c.drawPath(k,GL(y-alt,y+500,co,mix(co,(16,50,96),.65)));p.risco(np.c_[x,Y],5,(24,40,66),suave=False);p.risco(np.c_[x,Y+13],7,(226,246,250),210,suave=False)
        r=np.random.default_rng(4)
        for i in range(26):u,v=r.uniform(x0,x1),y+50+r.uniform(0,420);p.risco([(u+20*S(a*vel+i),v),(u+40,v-7),(u+86,v)],4,mix(co,(255,255,255),.45),170)
    return f
def arvore(gal=360,xg=-1):
    """arvore grande com um galho para subir; o galho sai na altura gal, para o lado xg"""
    def f(c,p):tronco_(p,0,0,1.9,300);tubo(p,[(0,-gal+30),(xg*120,-gal+12),(xg*270,-gal)],30,(134,92,62),7);copa(p,20,-760,2.5,(126,174,80),(56,110,66),12,(214,110,96))
    return f
def folhas_(x=0,y=0,k=1.):
    def f(c,p):copa(p,x,y,k,(136,184,86),(60,116,68),6)
    return f
def muro(w=1500,h=560,txt=''):
    """muralha com ameias; topo em y=-h"""
    def f(c,p):
        q=p.forma(R_(-w/2,-h,w/2,10),(206,172,128),5,suave=False,sombra=((150,112,96),(0,10),(0,-h)));p.dentro(q);r=np.random.default_rng(3)
        for j in range(int(h/56)+1):
            y=-h+j*56;p.risco([(-w/2,y),(w/2,y)],2.8,(136,100,84),210,suave=False)
            for i in range(int(w/110)+2):x=-w/2+i*110+(55 if j%2 else 0);p.risco([(x,y),(x+r.uniform(-3,3),y+56)],2.6,(136,100,84),200,n=2)
        p.fora()
        for i in range(int(w/150)+1):x=-w/2+20+i*150;p.forma(R_(x-46,-h-62,x+46,-h+4),(216,184,140),4.4,suave=False,sombra=((150,112,96),(x+40,0),(x-40,0)))
    return f
def escombros(w=1300):
    def f(c,p):
        r=np.random.default_rng(8)
        for i in range(34):x,y,k=r.uniform(-w/2,w/2),r.uniform(-60,16),r.uniform(.8,1.5);y=y*(1-abs(x)/w);g=r.uniform(-.5,.5);P=[(x+(u*math.cos(g)-v*math.sin(g))*k,y+(u*math.sin(g)+v*math.cos(g))*k) for u,v in((-46,-24),(46,-28),(50,22),(-48,24))];p.forma(P,mix((206,172,128),(176,140,112),r.random()),4,suave=False,sombra=((140,104,92),(x+30*k,y+20*k),(x-30*k,y-20*k)))
    return f
def forno(c,p):
    """fornalha: boca grande no meio"""
    q=p.forma([(-380,10),(-380,-520),(-300,-660),(0,-740),(300,-660),(380,-520),(380,10)],(176,96,78),5.6,sombra=((112,52,60),(300,0),(-340,-300)));p.dentro(q)
    for j in range(13):
        y=-j*60;p.risco([(-400,y),(400,y)],2.8,(110,54,56),200,n=2);[p.risco([(-400+i*96+(48 if j%2 else 0),y),(-400+i*96+(48 if j%2 else 0),y-60)],2.6,(110,54,56),200,n=2) for i in range(9)]
    p.fora();p.forma([(-290,12),(-290,-400),(-220,-530),(0,-600),(220,-530),(290,-400),(290,12)],(255,176,84),6,sombra=((206,72,44),(0,-560),(0,-60)));halo(c,0,-160,330,(255,236,150),190)
def chamas(x0=-270,x1=270,n=9,h=170,y=6,sem=0):
    def f(c,p,a):
        for i in range(n):
            x=x0+(x1-x0)*i/(n-1);w=(x1-x0)/n*.86;z=h*(.72+.28*S(a*(7+i%3)+i*1.9+sem))
            for q,co,b in((1.,(236,92,48),4),(.66,(250,160,60),0),(.36,(255,232,140),0)):p.forma([(x-w*q,y),(x-w*.8*q,y-z*.4*q),(x-w*.2*q,y-z*.62*q),(x+8*S(a*9+i),y-z*q*1.15),(x+w*.6*q,y-z*.5*q),(x+w*q,y)],co,b)
    return f
def sarca(c,p,a):
    """arbusto que arde e nao se consome"""
    halo(c,0,-120,420,(255,206,110),200+24*S(a*6));tronco_(p,0,0,.7,90);ce.arbusto(1.3)(c,p);c.save();c.translate(0,-20);chamas(-150,150,6,190,-40)(c,p,a);c.restore()
def casinha(co=(220,180,130),teto=(176,110,70),k=1.,torta=0.):
    def f(c,p,a):
        g=torta(a) if callable(torta) else torta;c.scale(k,k);c.rotate(g)
        q=p.forma(R_(-170,-260,170,10),co,5,suave=False,sombra=(mix(co,(90,40,60),.45),(160,0),(-170,0)));p.dentro(q);[p.risco([(-150+i*70,-230+(i%3)*70),(-110+i*70,-232+(i%3)*70)],3,mix(co,(90,50,50),.5),180) for i in range(5)];p.fora()
        p.forma([(-206,-250),(-150,-350),(150,-350),(206,-250)],teto,5,suave=False,sombra=(mix(teto,(60,20,40),.5),(0,-250),(0,-350)));[p.risco([(-180+i*46,-254),(-140+i*36,-346)],3,mix(teto,(50,20,30),.5),200) for i in range(9)]
        p.forma([(-54,10),(-54,-130),(0,-164),(54,-130),(54,10)],(126,82,58),4.4,sombra=((80,48,42),(40,0),(-50,0)));bola(c,34,-66,7,(240,200,90));p.forma(R_(84,-190,140,-130),(110,170,200),4,suave=False);p.risco([(112,-190),(112,-130)],4,(90,60,50))
    return f
def rochedo(c,p):q=p.forma([(-300,30),(-330,-40),(-250,-120),(-120,-146),(120,-150),(260,-116),(330,-30),(300,34)],(160,150,152),5.4,sombra=((104,94,112),(200,30),(-200,-100)));p.dentro(q);[p.risco(P,3.4,(104,94,112),220) for P in([(-200,-110),(-180,-60),(-230,-10)],[(20,-140),(40,-80),(10,-20)],[(190,-110),(170,-50),(210,0)])];p.fora()
def laje(buraco=lambda a:1.,y=-760):
    """corte da casa: ceu em cima, telhado no meio, com um buraco que abre"""
    def f(c,p,a):
        o=buraco(a);ce.ret(c,-1500,-3000,1500,y,GL(y-900,y,(84,160,196),(236,226,190)));nuvem_(p,-300,y-560,1.);nuvem_(p,330,y-700,1.2)
        for s in(-1,1):
            x0=s*150*o;q=p.forma([(x0,y),(s*1500,y),(s*1500,y+54),(x0+s*14*o,y+54)],(196,150,100),5,suave=False,sombra=((130,88,70),(0,y+54),(0,y)));p.dentro(q);[p.risco([(s*(170+i*60),y),(s*(150+i*60),y+54)],3,(130,88,66),200,n=2) for i in range(22)];p.fora()
        if o>.05:[p.forma([(q_*30-90,y+80+((a*620+q_*70)%560)),(q_*30-74,y+72+((a*620+q_*70)%560)),(q_*30-70,y+92+((a*620+q_*70)%560))],(186,140,96),2.4) for q_ in range(6)] if a<1.1 else None
    return f
def maca_corda(ys,y=-760):
    """maca que desce por cordas ate a altura ys(a)"""
    def f(c,p,a):
        Y=ys(a);[tubo(p,[(x*.8,y-120),(x,Y-14)],8,(214,180,120),4,n=2) for x in(-130,130)];tubo(p,[(-180,Y),(180,Y)],16,(140,94,62),6);p.forma([(-150,Y-18),(150,Y-18),(156,Y+8),(-156,Y+8)],(236,222,190),4,sombra=((186,166,150),(0,Y+10),(0,Y-20)))
    return f
def dedo_luz(k=1.):
    def f(c,cam,a,u):cam.poe(c);halo(c,0,-300,520*k,(255,240,190),150+20*S(a*2))
    return f
def montinho_grama(c,p):[p.risco([(x,0),(x+6,-30),(x+16*((i%3)-1),-60-(i*17)%30)],7,((96,150,70),(130,176,80))[i%2],ponta=(0,.5)) for i,x in enumerate(range(-80,90,12))]
# ---------- cenarios novos
def alto_mar(cores=((70,140,184),(170,212,212),(252,232,190)),mar=((44,120,160),(96,180,196)),sol=(420,-760,(255,248,220)),nv=((-560,-900,1.3),(120,-1080,1.),(760,-560,1.2))):
    """mar aberto de verdade, sem praia"""
    def agua_(c,p,r):
        ret(c,-1900,-210,1900,900,GL(-210,260,*mar))
        for i in range(190):y=-204+760*r.random()**1.7;k=(y+260)/260;x=r.uniform(-1900,1900);p.risco([(x,y),(x+26*k,y-6*k),(x+64*k,y)],2.8*min(2.4,k),mix(mar[1],(255,255,255),.6),200,n=5)
    return[ce.ceu(cores,sol,nv),(camada(-1900,-212,1900,900,agua_,1.3),.7)]
def temporal():return alto_mar(((30,36,64),(70,80,112),(120,130,150)),((24,54,84),(52,92,120)),None,tuple((*n,(92,98,124),(50,54,82)) for n in((-460,-820,1.7),(260,-900,2.),(700,-640,1.4),(-60,-640,1.2))))
def calmaria():return alto_mar(((54,70,130),(236,150,130),(255,214,160)),((60,96,150),(236,176,150)),(0,-330,(255,240,200)),((-500,-700,1.),(480,-620,.8)))
def cova():
    """cova de pedra, com a luz entrando por cima"""
    def d(c,p,r):
        for i in range(46):x,y,k=r.uniform(-1300,1300),r.uniform(-1300,-90),r.uniform(.7,1.8);p.forma([(x-60*k,y+20*k),(x-50*k,y-26*k),(x+10*k,y-40*k),(x+58*k,y-18*k),(x+54*k,y+26*k)],mix((104,92,110),(130,112,120),r.random()),2.6,sombra=((70,60,84),(x+40*k,y+20*k),(x-40*k,y-20*k)))
        c.drawPath(caminho(np.array([(-170,-1500),(170,-1500),(420,-60),(-420,-60)],float)),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,30),Shader=skia.GradientShader.MakeLinear([skia.Point(0,-1500),skia.Point(0,-60)],[cor((255,236,190),120),cor((255,236,190),20)])))
    return interior(((92,80,100),(60,50,76)),((132,112,108),(76,60,78)),d)
def rua():
    """rua da vila, de noite, com portas e janelas acesas"""
    def casas(c,p,r):
        for i,x in enumerate(range(-1700,1701,340)):
            h=(560,690,610,760,640)[i%5];co=((150,120,140),(132,112,144),(160,128,136))[i%3];p.forma(R_(x-172,-h,x+172,-100),co,4,suave=False,sombra=(mix(co,(40,30,80),.45),(x+160,0),(x-160,0)));p.forma(R_(x-184,-h-26,x+184,-h+6),mix(co,(255,240,220),.15),3.6,suave=False)
            if i%2:halo(c,x,-h+190,170,(255,206,120),130);p.forma([(x-36,-h+240),(x-36,-h+160),(x,-h+130),(x+36,-h+160),(x+36,-h+240)],(255,214,120),4,suave=False);p.risco([(x,-h+130),(x,-h+240)],4,(90,60,60))
    return[ce.ceu(((22,28,66),(54,56,104),(120,100,136)),(420,-900,(250,246,226)),((-560,-1000,1.),),60),(camada(-1900,-900,1900,60,casas,1.4),.6),chao_(((132,112,124),(142,120,126),(86,70,92)),'areia',-110)]
def vale_tempo():return[ce.ceu(((70,76,104),(120,126,146),(170,170,170)),None,tuple((*n,(150,152,168),(96,98,124)) for n in((-460,-820,1.5),(260,-900,1.8),(560,-600,1.2)))),*ce.vale()[1:]]
def cidade_fogo():
    """cidade ao longe em chamas, para tras de quem foge"""
    def longe(c,p,r):
        halo(c,0,-160,900,(255,130,60),210)
        for x in range(-460,461,92):h=80+((x*7)%90);p.forma(R_(x-40,-150-h,x+40,-140),(70,40,56),2.6,suave=False)
        for i in range(40):x,y=r.uniform(-600,600),r.uniform(-700,-250);p.risco([(x,y),(x+14,y+40)],4,(255,200,110),220)
        for x in range(-420,421,84):h=60+((x*3)%70);p.forma([(x-34,-148),(x-30,-170-h*.3),(x-10,-168-h*.5),(x+4,-180-h),(x+16,-170-h*.4),(x+34,-168-h*.2),(x+34,-148)],(255,176,84),0)
    return[ce.ceu(((60,30,52),(170,70,60),(250,160,90)),None,tuple((*n,(110,54,62),(60,30,50)) for n in((-460,-820,1.5),(360,-900,1.7)))),(camada(-1900,-1100,1900,60,longe,1.3),.3),chao_(((190,150,120),(200,160,124),(140,96,90)))]
ce.CEN['deserto_noite']=lambda:[ce.ceu(((236,150,90),(246,196,120),(255,232,176)),None,()),*ce.deserto()[1:]]
ce.CEN.update(alto_mar=alto_mar,temporal=temporal,calmaria=calmaria,cova=cova,rua=rua,vale_tempo=vale_tempo,cidade_fogo=cidade_fogo)
def cordas(n=5,h=150):
    """voltas de corda no corpo de alguem; base = altura da mais baixa"""
    def f(c,p):[tubo(p,[(-62,-i*h/n),(-20,14-i*h/n),(24,14-i*h/n),(62,-4-i*h/n)],10,(216,180,116),4) for i in range(n)]
    return f
def corda_no_chao(c,p):tubo(p,[(-90,0),(-40,-20),(0,4),(40,-18),(90,2)],10,(216,180,116),4);tubo(p,[(-60,16),(0,24),(50,10)],10,(216,180,116),4)
def macaneta(c,p):p.forma(R_(-12,-44,12,30),(150,96,62),3.4,suave=False);bola(c,0,-8,15,(24,14,14));bola(c,0,-8,12,(240,200,90))
def paes(c,p):[(p.forma(C_(x,y,30,12,.55),(222,164,96),3.4,sombra=((170,106,62),(x+20,y+10),(x-20,y-10))),p.risco([(x-10,y-10),(x-4,y+4)],2.6,(160,100,60)),p.risco([(x+6,y-11),(x+12,y+3)],2.6,(160,100,60))) for x,y in((-34,0),(30,-2),(0,-28))]
def goteira(c,p,a):[p.forma([(x,y-9),(x+5,y+2),(x,y+7),(x-5,y+2)],(150,210,240),2) for i,x in enumerate((-70,-34,8,46,76)) for y in [-330+((a*420+i*83)%300)]]
def ceu_cheio(c,cam,a,u):
    """so ceu, de ponta a ponta: para closes de quem esta no alto"""
    c.drawRect(skia.Rect.MakeWH(W,H),GL(0,H,(78,148,192),(178,216,218)));p=Pena(c,5);nuvem_(p,250,430,1.5);nuvem_(p,900,760,1.2)
def bebe(c,p,a):
    p.forma(C_(0,-74,30),(238,190,156),3.4);p.forma([(-34,-72),(-26,-108),(0,-116),(28,-108),(34,-72),(22,-92),(-22,-92)],(250,244,230),3);[p.risco([(x-7,-74),(x,-70),(x+7,-74)],2.6) for x in(-12,12)];p.risco([(-6,-60),(0,-57),(6,-60)],2.4)
    p.forma([(-62,-52),(-30,-66),(34,-64),(62,-50),(52,-30),(-52,-30)],(150,190,220),3.4);p.forma([(-76,-50),(76,-50),(56,-4),(-56,-4)],(160,106,66),4,suave=False,sombra=((104,64,46),(60,0),(-60,0)));[p.risco([(-66+i*5,-34+i*15),(66-i*5,-34+i*15)],2.6,(104,64,46)) for i in(0,1)]
def borda(x0=20,x1=1200,y=-560):
    """beirada de pedra, no alto da cova"""
    def f(c,p):q=p.forma([(x0,y),(x1,y-6),(x1,y+140),(x0+190,y+96),(x0+70,y+66)],(150,130,122),5,sombra=((86,72,86),(0,y+130),(0,y)));p.dentro(q);[p.risco([(x0+80+i*120,y+30),(x0+120+i*120,y+44),(x0+150+i*120,y+30)],3,(86,72,86),200) for i in range(9)];p.fora()
    return f
def zzz(k=1.):
    def f(c,p,a):
        for i in range(3):h=(a*.45+i/3)%1;rotulo(c,'Z',60*h*k,-120*h*k,(34+28*h)*k,(250,250,255))
    return f
def de_sal(F):
    """a ficha inteira em branco de sal"""
    o=dict(F)
    for k,v in F.items():
        if isinstance(v,tuple) and len(v)==3 and all(isinstance(x,(int,float)) and x>1 for x in v):b=sum(v)/3;q=196+b*.2;o[k]=(q,q-2,q-8)
    return o
