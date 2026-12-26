"""Pecas que transformam a base em cada personagem: chapeus, coroas, asas, aureola, armadura, estampas e objetos."""
import math,numpy as np,skia
from tinta import *
from volta import *
OURO=(222,172,74);OURO_S=(132,82,30);PRATA=(178,186,196);PRATA_S=(84,92,112);BRONZE=(188,128,68);BRONZE_S=(98,56,30)
def _cabeca_em(p,F,perfil):
    """centro e meia largura da cabeca (na altura da testa) em cada vista"""
    if p.psi>116:return rampa(p.psi,{116:-8,180:0}),88.
    if perfil:return -19.,84.
    return rampa(p.psi,{0:0,35:5,64:-2}),rampa(p.psi,{0:90,35:88,64:86})
def _anel(cx,R,y,sag,a0=-90,a1=90,n=15):return [(cx+R*math.sin(math.radians(a)),y+sag*math.cos(math.radians(a))) for a in np.linspace(a0,a1,n)]
def _gema(p,x,y,r,c):p.forma([(x,y-r*1.2),(x+r,y),(x,y+r*1.2),(x-r,y)],c,1.7,n=4);p.c.drawCircle(*ponto(x-r*.3,y-r*.4),float(r*.28),skia.Paint(AntiAlias=True,Color=cor((255,255,255),220)))
def _faixa(p,A,B,c,cs,w=2.8,cx=0,R=80):p.forma(np.vstack([A,B[::-1]]),c,w,suave=False,sombra=(cs,(cx+R*.4,0),(cx-R,0)))
def chapeu(p,F,perfil=False):
    k=F.get('chapeu')
    if not k:return
    w0=p.w;p.w=None;cx,R=_cabeca_em(p,F,perfil);tr=p.psi>116;g=90. if perfil else p.psi;p.re(14);dz=F.get('chapeu_y',0);bz=0 if F['cabelo'] not in('longo','veu','lenco') else 6;R=R+bz
    if k in('coroa','tiara'):
        c,cs=F.get('metal',(OURO,OURO_S));h=34 if k=='coroa' else 17;y=-214+dz;al=22 if k=='coroa' else 11;R-=2;A=_anel(cx,R,y-al,15);B=_anel(cx,R*.985,y,17);n=10 if k=='coroa' else 1
        if k=='coroa':
            q=[];m=9
            for i in range(m):
                a=(i*360/m+g)%360;a=a-360 if a>180 else a
                if abs(a)<84:q.append(a)
            T=[]
            for a in sorted(q):
                for da,hh in((-15,0),(0,h),(15,0)):s=math.radians(min(90,max(-90,a+da)));T.append((cx+(R+hh*.12)*math.sin(s),y-al+15*math.cos(s)-hh))
            p.forma(np.vstack([[A[0]],T,[A[-1]],B[::-1]]),c,3,suave=False,sombra=(cs,(cx+R*.5,0),(cx-R,0)))
            for a in q:s=math.radians(a);x=cx+(R+4)*math.sin(s);yy=y-al+15*math.cos(s)-h;p.forma([(x,yy-6),(x+5*abs(math.cos(s))+1,yy),(x,yy+6),(x-5*abs(math.cos(s))-1,yy)],mix(c,(255,250,220),.4),1.7);_gema(p,cx+R*math.sin(s),y-al*.5+16*math.cos(s),max(1.6,5.6*math.cos(s)),((190,40,48),(52,96,170),(46,140,96))[int(round((a-g)/40))%3])
        else:
            _faixa(p,A,B,c,cs,2.6,cx,R);a=(g+180)%360-180
            if abs(a)<80:s=math.radians(a);x=cx+R*math.sin(s);p.forma([(x-20*math.cos(s),y-al+14),(x-9*math.cos(s),y-al-4),(x,y-al-20),(x+9*math.cos(s),y-al-4),(x+20*math.cos(s),y-al+14)],c,2.4,suave=False);_gema(p,x,y-al+6,6.4*max(.35,math.cos(s)),F.get('gema',(60,120,190)))
        p.risco(_anel(cx,R*.96,y-3.5,16.5),1.4,cs,220,(0,0));p.risco(_anel(cx+R*.2,R*.5,y-al+3,13,-20,60),2,(255,246,206),200,(.3,.3))
    elif k in('turbante','mitra'):
        c=F.get('chapeu_c',F['manto']);cs=F.get('chapeu_s',F['man_s']);lu=mix(c,(255,250,232),.55);H=0 if k=='turbante' else 26;y=-198+dz;R+=6
        P=_anel(cx,R,y,18)[::-1]+[(cx-R-6,y-30),(cx-R*.92,y-66),(cx-R*.55,y-94-H),(cx,y-104-H),(cx+R*.55,y-94-H),(cx+R*.92,y-66),(cx+R+6,y-30)];q=p.forma(P,c,3.4,sombra=(cs,(cx+R*.3,-300),(cx-R,-190)));p.dentro(q)
        for i in range(4):
            u=i/3;p.dobra([(cx-R-8,y-6-u*62),(cx-R*.4,y+8-u*70),(cx+R*.3,y-8-u*78),(cx+R+8,y-44-u*52)],2.2,cs,lu,4.5,150,(.05,.05))
        for i in range(2):p.dobra([(cx+R+6,y-4-i*26),(cx+R*.5,y+10-i*30),(cx-R*.1,y+4-i*34)],2,cs,lu,4,130,(.05,.6))
        p.fora();a=(g+180)%360-180
        if k=='mitra':
            if abs(a)<85:s=math.radians(a);x=cx+R*math.sin(s);w=34*max(.2,math.cos(s));p.forma([(x-w,y-14),(x+w,y-14),(x+w,y+12),(x-w,y+12)],OURO,2.6,suave=False,sombra=(OURO_S,(x+w,0),(x-w*1.4,0)));[p.risco([(x+j*w*.42,y-7),(x+j*w*.42+w*.1,y),(x+j*w*.42-w*.05,y+6)],1.8,OURO_S,ponta=(0,0),n=3) for j in(-1.4,-.5,.4,1.3)]
        elif F.get('gema') and abs(a)<75:s=math.radians(a);_gema(p,cx+R*math.sin(s),y-24+16*math.cos(s),9*max(.4,math.cos(s)),F['gema'])
    elif k=='elmo':
        c,cs=F.get('metal',(PRATA,PRATA_S));y=-204+dz;R+=3;a=math.radians(g);s_=math.sin(a);cr=F.get('crista')
        if cr:# crista acompanha o eixo da cabeca
            L=26+78*abs(s_);x0=cx-(L if s_>0 else L)*(.95);q=[(cx-L*1.05,y-34),(cx-L*1.22,y-76),(cx-L*.75,y-118),(cx,y-134),(cx+L*.62,y-122),(cx+L*.82,y-92),(cx+L*.6,y-66),(cx,y-60)];k_=p.forma(q,cr,3.2,sombra=(mix(cr,(20,8,14),.55),(cx+L,-340),(cx-L,-240)));p.dentro(k_)
            for i in range(int(8+L/6)):u=(i+.5)/(8+L/6)*2-1;p.risco([(cx+u*L*.55,y-50),(cx+u*L*.95,y-96),(cx+u*L*1.12,y-134)],1.5,a=170)
            p.fora()
        k_=p.forma(_anel(cx,R,y,14)[::-1]+[(cx-R*.99,y-34),(cx-R*.72,y-66),(cx-R*.3,y-80),(cx+R*.3,y-80),(cx+R*.72,y-66),(cx+R*.99,y-34)],c,3.4,sombra=(cs,(cx+R*.4,-280),(cx-R,-210)));p.dentro(k_);p.mancha(cx+R*.35,y-48,16,22,(255,255,255),130,8);p.risco([(cx-R*.2,y-90),(cx-R*.35,y-40),(cx-R*.3,y+20)],1.8,cs,200);p.fora()
        # protetores do rosto
        if not tr:
            if perfil:p.forma([(-22,y+10),(4,y+12),(8,-150),(0,-112),(8,-84),(-14,-66),(-32,-92),(-34,-140)],c,3,sombra=(cs,(10,0),(-40,0)));_gema(p,-16,-170,4,OURO)
            else:
                u=uf_(p);w1=p.w
                for s2,X in((-1,rampa(g,{0:-74,35:-68,64:-50})),(1,rampa(g,{0:74,35:86,64:92}))):
                    if s2>0 and g>30:continue
                    p.forma([(X-s2*(-14),y+4),(X-s2*16,y+10),(X-s2*14,-160),(X-s2*6,-128),(X-s2*14,-96),(X+s2*2,-70),(X+s2*14,-100),(X+s2*17,-150)],c,2.9,sombra=(cs,(X+18,0),(X-24,0)));_gema(p,X+s2*3,-168,3.6,OURO)
        else:p.forma([(cx-R*.86,y+4),(cx-R*.92,-150),(cx-R*.98,-122),(cx,-112),(cx+R*.98,-122),(cx+R*.92,-150),(cx+R*.86,y+4),(cx,y+14)],c,3.2,sombra=(cs,(cx+R*.4,0),(cx-R,0)))
        A=_anel(cx,R+3,y-12,14);B=_anel(cx,R+3,y+2,17);_faixa(p,A,B,F.get('friso',OURO),OURO_S,2.6,cx,R)
        for a_ in range(0,360,30):
            b=(a_+g+180)%360-180
            if abs(b)<82:s=math.radians(b);p.c.drawCircle(*ponto(cx+R*math.sin(s),y-5+15.5*math.cos(s)),2.1,skia.Paint(AntiAlias=True,Color=cor(OURO_S)))
    elif k=='louro':
        for a_ in range(-160,200,20):
            b=(a_+g+180)%360-180
            if abs(b)<88:s=math.radians(b);x=cx+R*math.sin(s);y=-212+17*math.cos(s)+dz;d=1 if a_<20 else -1
            else:continue
            for e in(-1,1):p.forma([(x-d*9,y+e*2),(x-d*1,y+e*11),(x+d*13,y+e*13),(x+d*5,y+e*3)],F.get('metal',(OURO,))[0],1.8,sombra=(OURO_S,(x+8,0),(x-14,0)))
    elif k in('faixa','cordao'):
        c=F.get('chapeu_c',F['manto']);cs=mix(c,(20,8,10),.5);y=-206+dz
        if k=='faixa':_faixa(p,_anel(cx,R-2,y-13,15),_anel(cx,R-2,y+1,17),c,cs,2.6,cx,R);p.risco(_anel(cx,R-3,y-6,16),1.2,mix(c,(255,240,200),.6),200,(0,0))
        else:
            for j in(0,9):p.risco(_anel(cx,R+1,y-4-j,15),7.5,(20,14,14),ponta=(0,0));p.risco(_anel(cx,R+1,y-4-j,15),4.6,c,ponta=(0,0))
    elif k=='nemes':
        y=-206+dz;_faixa(p,_anel(cx,R-1,y-14,14),_anel(cx,R-1,y+2,17),OURO,OURO_S,2.6,cx,R);a=(g+180)%360-180
        if abs(a)<86:s=math.radians(a);x=cx+R*math.sin(s);d=3+9*abs(math.sin(s));p.forma([(x-6,y+8),(x-8,y-14),(x-4,y-36),(x+d,y-44),(x+d+3,y-34),(x+3,y-26),(x+6,y+8)],OURO,2.6,sombra=(OURO_S,(x+10,0),(x-10,0)));p.c.drawCircle(*ponto(x+d*.6,y-37),1.6,skia.Paint(AntiAlias=True,Color=cor((150,30,30))))
    elif k=='espinhos':
        for j in(0,1,2):p.risco([(x,y+5*math.sin(i*1.7+j*2)) for i,(x,y) in enumerate(_anel(cx,R,-212-j*6+dz,16))],4.6,(40,24,16),ponta=(0,0))
        for a_ in range(0,360,24):
            b=(a_+g+180)%360-180
            if abs(b)<84:s=math.radians(b);x=cx+R*math.sin(s);y=-216+16*math.cos(s)+dz;p.risco([(x,y),(x+6*math.sin(s)+3,y-15 if a_%48 else y+13)],3,(40,24,16),ponta=(0,.9),n=3)
    p.w=w0
def uf_(p):return min(1.,max(0.,1-p.psi/35))
def aureola(p,F,t=0.):
    """disco de luz atras da cabeca"""
    if not F.get('aureola') or p.malha:return
    c=F['aureola'] if isinstance(F['aureola'],tuple) else (255,226,140);C=p.c;x=rampa(p.psi,{0:0,35:4,90:-18,180:0});y=-146;R=150+2.5*math.sin(t*1.6)
    C.drawCircle(x,y,R*1.45,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),R*1.45,[cor(c,170),cor(c,70),cor(c,0)],[.3,.68,1.])))
    for i in range(24):
        a=i*math.pi/12+t*.05;r0,r1=R*.98,R*(1.2 if i%2 else 1.1);p.risco([(x+r0*math.cos(a),y+r0*math.sin(a)),(x+r1*math.cos(a),y+r1*math.sin(a))],3.4,mix(c,(255,255,240),.4),190,(.1,.8),n=3)
    C.drawCircle(x,y,R*.93,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=9,Color=cor((60,34,20),160)));C.drawCircle(x,y,R*.93,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5.5,Color=cor(mix(c,(255,250,220),.35))))
def _pena(p,b,a,L,w,c,cs,fio=True):
    d=np.array([math.cos(a),math.sin(a)]);n=np.array([-d[1],d[0]]);b=np.asarray(b,float);P=[b-n*w*.22,b+d*L*.35-n*w*.46,b+d*L*.8-n*w*.5,b+d*L*.97-n*w*.2,b+d*L+n*w*.12,b+d*L*.8+n*w*.46,b+d*L*.35+n*w*.4,b+n*w*.2];p.forma(P,c,2.1,n=5,sombra=(cs,tuple(b+d*L*.95),tuple(b)))
    if fio and not p.malha:p.risco([b,b+d*L*.5,b+d*L*.92],1.2,mix(cs,(30,20,30),.35),170,(0,.5),n=4)
def asas(p,F,J,q,qual='ft'):
    """asas com 3 fileiras de penas presas a um braco articulado. q['asa']: 0 recolhida .. 1 aberta"""
    c=F.get('asas')
    if not c:return
    c=c if isinstance(c,tuple) else (246,240,226);cs=mix(c,F.get('asas_s',(112,112,158)),.62);ab=float(q.get('asa',.62));t=q['t'];psi=p.psi;tr=psi>116;w0=p.w;p.w=None;bat=math.sin(t*1.9)*.07*(1+ab)+math.sin(t*3.1+1)*.02;r=J['T']([(0,30)])[0]
    for l in qual:
        s=-1 if l=='f' else 1;fx=rampa(psi,{0:1,35:1.02 if l=='f' else .8,64:.96 if l=='f' else .12,90:.9 if l=='f' else -.62,116:.8 if l=='f' else -.85,117:1,150:1,180:1});p.re(50+(l=='t'));X=lambda v:np.array([r[0]+s*fx*(14+v[0])+(0 if not 60<psi<=116 else -10),r[1]+v[1]])
        e=ab+bat;B=[X((0,6)),X((46+30*e,-46-50*e)),X((84+82*e,-66-92*e)),X((96+142*e,-20-112*e))];S=curva(B,n=8);m=len(S);sg=np.sign(s*fx) or 1;esc=.4+.6*abs(fx)
        dirs=lambda u,ex=0.:(lambda a:math.atan2(math.sin(a),math.cos(a)*sg*esc))(math.radians(np.interp(u,[0,.45,1],[96,80-10*e,64-52*e])+ex+2.4*math.sin(t*1.9-u*2.2)))
        cc=mix(c,cs,.0 if l=='f' or tr or psi<20 else .22)
        for u,L in zip(np.linspace(1,.05,12),np.linspace(168,96,12)*(.8+.32*ab)):_pena(p,S[int(u*(m-1))],dirs(u),L*np.interp(u,[0,.75,1],[.78,1.08,1]),27,mix(cc,cs,.16),cs)
        for u in np.linspace(.97,.05,11):_pena(p,S[int(u*(m-1))],dirs(u,4),96*(.8+.25*ab)*np.interp(u,[0,.75,1],[.8,1.05,.9]),24,mix(cc,cs,.06),mix(cs,c,.25))
        for u in np.linspace(.95,.04,11):_pena(p,S[int(u*(m-1))],dirs(u,8),50,20,cc,mix(cs,c,.45),False)
        p.risco(S,19,(26,18,26),ponta=(.12,.12));p.risco(S,14,mix(cc,(255,255,255),.25),ponta=(.12,.12));p.risco(S+[0,3.5],4,cs,120,(.2,.2))
    p.w=w0
def estampa(p,F,G,parte='saia'):
    """listras, faixas, pelo ou folhas sobre a tunica; G = malha do tecido (acompanha as dobras)"""
    R,C=G.shape[:2]
    if F.get('listras'):
        K=F['listras'];n=F.get('listras_n',12) if parte!='braco' else 5
        for i in range(n):x=(i+.5)/n*(C-1);j=int(x);w=x-j;Q=G[:,j]*(1-w)+G[:,min(C-1,j+1)]*w;p.risco(Q,F.get('listras_w',9.5),K[i%len(K)],F.get('listras_a',215),(0,0),n=2)
    if F.get('faixas') and parte!='tronco':
        for v in F.get('faixas_v',(.3,.42,.72,.84)):i=min(R-1,int(v*(R-1)));p.risco(G[i],F.get('faixas_w',6),F['faixas'],225,(0,0),n=2)
    if F.get('textura')=='pelo':
        for i in range({'saia':190,'tronco':110,'braco':50}[parte]):a,b=p.r.integers(0,R-1),p.r.integers(0,C);x,y=G[a,b]+p.r.uniform(-5,5,2);p.risco([(x,y),(x+p.r.uniform(-3,3),y+7),(x+p.r.uniform(-6,6),y+15)],2.1,mix(F['tun_s'],(20,10,8),.35) if i%3 else mix(F['tunica'],(255,226,180),.4),190,(.1,.7),n=3)
    if F.get('textura')=='folhas':
        e_=.72 if parte=='braco' else 1.
        for a in range(1,R-(parte=='braco'),2):
            for b in range(0,C,2) if parte!='braco' else (1,4,7):
                x,y=G[a,min(C-1,b+(a//2)%2)]+p.r.uniform(-2,2,2);e=p.r.uniform(-.3,.3);d=np.array([math.sin(e),math.cos(e)])*e_;n=np.array([d[1],-d[0]]);o=np.array([x,y]);p.forma([o-d*14,o-n*11,o+d*17,o+n*11],mix(F['tunica'],F['tun_s'] if (a+b)%4 else (170,190,90),p.r.uniform(.1,.5)),1.9,n=5);p.risco([o-d*11,o+d*13],1.2,a=170,n=3)
    if F.get('textura')=='remendo' and parte!='braco':
        for a,b in((4,5),(9,17),(12,8)) if parte=='saia' else ((6,15),):
            x,y=G[a,b];p.forma([(x-11,y-10),(x+12,y-12),(x+10,y+12),(x-13,y+10)],mix(F['tunica'],F['tun_s'],.55),1.8,suave=False)
            for i in range(4):p.risco([(x-9+i*6,y-14),(x-8+i*6,y-7)],1.3,a=200,n=3)
def malha_tronco(J):return np.array([J['T']([(x,y) for x in np.linspace(-66,66,25)]) for y in np.linspace(4,116,11)])
def malha_braco(O,C,M,larg=15,n=9,m=9):
    u_=(C-O)/(np.linalg.norm(C-O)+1e-6);E=curva([O-u_*11,O*.45+C*.55,C,C*.5+M*.5,M*.9+C*.1],n=4);D=np.gradient(E,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-6;N=np.c_[-D[:,1],D[:,0]];I=np.linspace(0,len(E)-1,n).astype(int);return np.array([[E[i]+N[i]*l*larg*(1+.25*k/n) for l in np.linspace(-1,1,m)] for k,i in enumerate(I)])
def armadura(p,F,J,G):
    """couraca, ombro e tiras de couro"""
    if not F.get('armadura'):return
    c,cs=F.get('metal',(PRATA,PRATA_S));T=J['T'];w0=p.w;p.w=None;R,C=G.shape[:2]
    for j in range(1,C-1,3):
        a,b=G[0,j],G[6,j];d=(b-a)/(np.linalg.norm(b-a)+1e-6);n=np.array([-d[1],d[0]]);k=[a-n*7.5,a+n*7.5,b+n*7.5,b+d*5,b-n*7.5];p.forma(k,F.get('couro',(120,66,38)),2.2,suave=False);p.c.drawCircle(*map(float,b-d*4),2.4,skia.Paint(AntiAlias=True,Color=cor(OURO)))
    p.w=T;k=p.forma([(-25,-4),(-47,8),(-60,40),(-55,78),(-58,112),(0,124),(56,112),(52,78),(57,42),(46,8),(25,-4),(14,10),(0,15),(-13,10)],c,3.4);p.dentro(k)
    if F['armadura']=='escamas':
        for i in range(11):
            for j in range(12):x=-62+j*11+(i%2)*5.5;y=4+i*11;p.forma([(x-6,y-4),(x+6,y-4),(x+5.4,y+5),(x,y+10),(x-5.4,y+5)],mix(c,cs,.12+.35*((62-x)/124)),1.4,n=4)
    elif F['armadura']=='faixas':
        for i in range(6):y=36+i*15;p.forma([(-70,y),(0,y+9),(70,y),(70,y+15),(0,y+24),(-70,y+15)],mix(c,cs,.1+.07*i),2,n=5);p.c.drawCircle(*map(float,T([(8,y+16)])[0]),2,skia.Paint(AntiAlias=True,Color=cor(OURO)))
        p.risco([(-34,-2),(-22,24),(0,34),(22,24),(34,-2)],2.4)
    else:p.risco([(2,16),(3,60),(2,100)],2,cs);p.risco([(-42,54),(-22,66),(2,58),(26,66),(46,54)],2.6,cs);p.risco([(-30,84),(2,88),(34,84)],2,cs);p.risco([(-20,18),(-6,26),(2,40),(12,26),(24,18)],2.4,OURO);p.forma([(2,30),(10,40),(2,52),(-6,40)],OURO,1.8)
    p.mancha(-52,60,18,66,cs,190,10);p.mancha(28,34,14,16,(255,255,255),150,7);p.fora();p.w=w0
def peitoral(p,F,J):
    """peitoral do sumo sacerdote: doze pedras"""
    if not F.get('peitoral'):return
    w0=p.w;p.w=J['T'];p.forma(p.W([(-26,44),(32,44),(32,104),(-26,104)]),OURO,2.8,suave=False,sombra=(OURO_S,(40,0),(-50,0)));K=((190,40,48),(228,166,40),(46,140,96),(52,96,170),(120,60,150),(230,226,210),(210,96,40),(60,160,170),(150,30,70),(90,170,70),(40,60,120),(200,190,90))
    for i in range(12):x,y=-16+(i%3)*19,52+(i//3)*14.5;p.forma(p.W([(x-6,y-4.6),(x+6,y-4.6),(x+6,y+4.6),(x-6,y+4.6)]),K[i],1.6,suave=False)
    for a,b in(((-24,44),(-34,2)),((30,44),(34,2))):p.risco([a,b],3,OURO,ponta=(0,0),n=3)
    p.w=w0
def objeto2(p,k,q,l):
    """novos objetos; a origem e o centro da mao"""
    c=p.c;pend=float(q['sim'].get('pend',0))
    if k==10:# espada
        p.forma([(-6,-14),(-5.4,-112),(0,-132),(5.4,-112),(6,-14)],(206,214,222),2.6,suave=False,sombra=((120,130,150),(6,0),(-8,0)));p.risco([(0,-18),(0,-108)],1.6,(110,120,140));p.forma([(-22,-18),(22,-18),(24,-10),(-24,-10)],OURO,2.4,suave=False);p.risco([(0,-10),(0,14)],8,(20,14,12),ponta=(0,0));p.risco([(0,-9),(0,13)],5,(110,62,36),ponta=(0,0));_gema(p,0,18,5,(190,40,48))
        if q.get('fogo',0) or getattr(p,'fogo',0):
            c.save();c.translate(0,-84);c.scale(.6,1.15);c.translate(0,84);c.drawCircle(0,-84,84,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial(skia.Point(0,-84),84,[cor((255,170,60),170),cor((255,90,20),0)])));c.restore();t=q['t']
            for i in range(9):y=-26-i*12;s=-1 if i%2 else 1;a=10+4*math.sin(t*9+i*2);p.forma([(s*2,y+10),(s*(a+2),y),(s*(a-2),y-14),(s*(a+5),y-26-4*math.sin(t*11+i)),(s*3,y-12)],(255,176-i*7,60),0)
    elif k==11:# lanca
        b=90;p.risco([(0,b),(0,-170)],8.5,(24,14,10),ponta=(0,0));p.risco([(0,b),(0,-170)],5.4,(132,86,48),ponta=(0,0));p.forma([(-9,-168),(0,-214),(9,-168),(0,-156)],PRATA,2.6,suave=False,sombra=(PRATA_S,(8,0),(-10,0)));p.risco([(0,-206),(0,-162)],1.3,PRATA_S)
    elif k==12:# tabuas da lei
        for x in(-30,8):
            k_=p.forma([(x-16,34),(x-16,-28),(x-9,-44),(x+3,-49),(x+15,-44),(x+22,-28),(x+22,34)],(190,184,172),2.8,n=5,sombra=((120,114,112),(x+20,0),(x-26,0)))
            for i in range(5):p.risco([(x-9,-28+i*12),(x+3,-29+i*12),(x+(15 if i%2 else 11),-28+i*12)],2,(84,78,78),ponta=(0,.1),n=3)
    elif k==13:# harpa
        p.risco([(-18,40),(-26,0),(-20,-46),(4,-64)],10,(24,14,10),ponta=(0,0));p.risco([(4,-64),(28,-54),(44,-62)],9,(24,14,10),ponta=(0,0));p.risco([(44,-62),(24,-8),(-18,40)],9,(24,14,10),ponta=(0,0))
        for i in range(7):u=(i+.5)/7;a=np.array([-22,-30])*(1-u)+np.array([40,-60])*u+[0,-6*math.sin(u*3.1)];b_=np.array([-20,34])*(1-u)+np.array([38,-44])*u;p.risco([a,b_],1.3,(246,226,170),n=3,ponta=(0,0))
        for E in([(-18,40),(-26,0),(-20,-46),(4,-64)],[(4,-64),(28,-54),(44,-62)],[(44,-62),(24,-8),(-18,40)]):p.risco(E,6,(196,136,62),ponta=(0,0))
    elif k==14:# trombeta
        p.forma([(-34,8),(10,-6),(52,-26),(86,-52),(98,-30),(96,-6),(60,-8),(14,4),(-32,13)],OURO,2.6,sombra=(OURO_S,(60,-40),(60,6)),n=6);p.forma([(86,-52),(98,-30),(96,-6),(88,-28)],OURO_S,2);p.risco([(14,-6),(17,3)],3,OURO_S,ponta=(0,0),n=3)
    elif k==15:# chaves
        for a in(-14,16):
            c.save();c.rotate(a+pend*.5);p.risco([(0,4),(0,52)],7,(24,14,10),ponta=(0,0));p.risco([(0,4),(0,52)],4,OURO,ponta=(0,0));p.risco([(-9,-6),(0,-15),(9,-6),(0,4)],6.6,(24,14,10),fecha=True);p.risco([(-9,-6),(0,-15),(9,-6),(0,4)],3.6,OURO,fecha=True);p.forma([(1,38),(13,38),(13,43),(7,43),(7,47),(13,47),(13,52),(1,52)],OURO,1.9,suave=False);c.restore()
    elif k==16:# peixe
        c.rotate(pend*.6);P=[(0,2),(12,20),(13,40),(5,58),(14,72),(0,66),(-14,72),(-5,58),(-13,40),(-12,20)];k_=p.forma(P,(150,172,184),2.6,sombra=((78,96,118),(12,0),(-14,0)));[p.risco([(-7,24+i*8),(0,28+i*8),(7,24+i*8)],1.3,a=150,n=4) for i in range(4)];p.c.drawCircle(4,12,1.9,skia.Paint(AntiAlias=True,Color=cor((20,14,14))))
    elif k==17:# funda
        c.rotate(pend);p.risco([(0,0),(-8,30),(-10,58)],2.6,(110,66,38),ponta=(0,0));p.risco([(2,0),(10,30),(10,58)],2.6,(110,66,38),ponta=(0,0));p.forma([(-12,56),(12,56),(8,70),(-8,70)],(130,80,46),2.4);p.forma([(-7,50),(7,50),(8,60),(-7,61)],(160,156,150),2.2)
    elif k==18:# jarro
        k_=p.forma([(-9,-34),(9,-34),(8,-24),(22,-4),(22,22),(10,38),(-10,38),(-22,22),(-22,-4),(-8,-24)],(188,112,70),2.8,sombra=((112,58,38),(20,0),(-26,0)));p.risco([(-20,2),(0,8),(20,2)],2.4,(236,196,140),ponta=(0,0));p.risco([(9,-30),(24,-22),(20,-4)],5,(20,12,10));p.risco([(9,-30),(24,-22),(20,-4)],2.6,(188,112,70))
    elif k==19:# cesto de paes
        k_=p.forma([(-30,0),(30,0),(24,28),(-24,28)],(176,122,66),2.8,suave=False);[p.risco([(-29+i*2,y),(29-i*2,y)],1.8,(110,68,36),ponta=(0,0),n=3) for i,y in enumerate((8,15,22))]
        for x,y in((-16,-5),(4,-9),(18,-4)):p.forma([(x-12,y+6),(x-8,y-6),(x+6,y-7),(x+12,y+4)],(220,158,86),2.2)
    elif k==20:# saco de moedas
        p.forma([(-6,-2),(6,-2),(18,20),(16,38),(-16,38),(-18,20)],(140,94,56),2.6,sombra=((84,50,30),(14,0),(-18,0)));p.risco([(-7,3),(0,5),(7,3)],2.6,OURO,ponta=(0,0));[p.forma([(x-5,y-3),(x+5,y-3),(x+5,y+3),(x-5,y+3)],OURO,1.6) for x,y in((-4,20),(6,26))]
    elif k==21:# ramo / palma
        c.rotate(14);p.risco([(0,20),(2,-40),(10,-104)],4,(86,96,44))
        for i in range(11):y=-8-i*9;s=-1 if i%2 else 1;p.forma([(2,y),(s*20,y-14),(s*34,y-30),(s*14,y-22)],(112,140,66) if i%3 else (142,164,82),1.8,n=5)
    elif k==22:# martelo
        p.risco([(0,22),(0,-34)],8,(24,14,10),ponta=(0,0));p.risco([(0,21),(0,-34)],5,(150,100,58),ponta=(0,0));p.forma([(-20,-46),(18,-46),(18,-30),(-20,-30)],(132,130,136),2.6,suave=False)
    elif k==23:# celular: q['cel']=inclinacao, q['tela']=1 mostra a tela
        c.rotate(float(q.get('cel',0)));c.scale(float(q.get('cel_e',1)),float(q.get('cel_e',1)));k_=p.forma([(-17,-40),(-12,-45),(12,-45),(17,-40),(17,34),(12,39),(-12,39),(-17,34)],(44,46,58),2.8,n=3,sombra=((20,20,30),(14,-40),(-16,36)))
        if q.get('tela',0):p.forma([(-13,-36),(13,-36),(13,28),(-13,28)],(150,214,236),1.4,suave=False);p.risco([(-7,-26),(7,-26)],3,(60,150,90));p.risco([(-6,20),(6,20)],4.4,(214,60,56))
        else:p.forma([(-12,-38),(-2,-38),(-2,-26),(-12,-26)],(26,26,34),1.4,n=3);c.drawCircle(-7,-32,2.6,skia.Paint(AntiAlias=True,Color=cor((120,150,190))));p.risco([(12,-34),(12,24)],1.6,(110,116,136),150)

def galo(p,F,v):
    """calombo na testa: v=tamanho, pulsa quando a cena pede"""
    s=float(v);x,y=26,-186;P=lambda L:[(x+a*s,y+b*s) for a,b in L]
    k=p.forma(P([(-28,8),(-26,-8),(-16,-21),(0,-26),(17,-21),(27,-7),(28,10),(0,18)]),(232,112,104),0,sombra=((186,58,74),(x+20*s,y-26*s),(x-22*s,y+16*s)));p.dentro(k);p.mancha(x+7*s,y-17*s,8*s,6*s,(255,206,190),210,3);p.fora()
    p.risco(P([(-28,8),(-26,-8),(-16,-21),(0,-26),(17,-21),(27,-7),(28,10)]),3.2,ponta=(.1,.1))
    for g in(-1,1):p.c.save();p.c.restore();p.risco(P([(-13,-4*g-6),(13,4*g-6)]),9*s,(238,206,160),ponta=(0,0),n=3);p.risco(P([(-13,-4*g-6),(13,4*g-6)]),1.2,(170,120,84),150,n=3)
def fone(p):
    """fone de atendente"""
    p.risco([(-70,-112),(-66,-190),(-10,-236),(56,-222),(86,-160),(88,-112)],11,(24,22,30),ponta=(0,0));p.risco([(-70,-112),(-66,-190),(-10,-236),(56,-222),(86,-160),(88,-112)],6,(86,92,112),ponta=(0,0))
    for x in(-72,88):p.forma([(x-12,-134),(x+10,-134),(x+12,-92),(x-12,-92)],(58,62,80),3)
    p.risco([(-72,-94),(-56,-58),(-14,-40)],5,(24,22,30),ponta=(0,0));p.forma([(-18,-46),(-2,-46),(-2,-34),(-18,-34)],(40,42,54),2)
def ornato(p,F,G,lb):
    """bordado de festa: losangos na barra e uma faixa bordada no centro da tunica"""
    c=F.get('ornato')
    if not c or p.malha:return
    cs=mix(c,(40,16,10),.6);R,C=G.shape[:2];j=int(C*.6)
    if p.psi<116:p.risco(G[2:,j],17,mix(F['tunica'],F['tun_s'],.75),255,(0,0),n=2)
    for d in(-7.5,7.5) if p.psi<116 else ():p.risco(G[2:,j]+[d,0],2.4,c,255,(0,0),n=2)
    q=curva(G[2:,j],n=4);S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    for s in np.arange(8,S[-1]-4,15.) if p.psi<116 else ():x,y=np.interp(s,S,q[:,0]),np.interp(s,S,q[:,1]);p.forma([(x,y-6),(x+4.6,y),(x,y+6),(x-4.6,y)],c,1.3,suave=False,contorno=cs)
    if lb is not None:
        S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(lb,axis=0),axis=1))];p.risco(lb-[0,8],13,mix(F['tunica'],F['tun_s'],.8),255,(0,0),n=3)
        for d in(1.5,14.5):p.risco(lb-[0,d],2.4,c,255,(0,0),n=3)
        for s in np.arange(6,S[-1],12.):x,y=np.interp(s,S,lb[:,0]),np.interp(s,S,lb[:,1])-8;p.forma([(x-4.4,y),(x,y-4.6),(x+4.4,y),(x,y+4.6)],c,1.2,suave=False,contorno=cs)
