"""Golias liga para o SAC. uso: episodio.py som | quadros parte total [previa] | ver t1,t2,... saida.png"""
import sys,os;EP=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,EP+'/../../personagens2d')
from estudio import *
import som
FPS=30;ap,pu,ab,so=(MAOS[k] for k in('apontar','punho','aberta','solta'));D={n:f for n,f,d in LISTA};SEG=tuple(MAOS['segurar'])
# ---------- vozes: trechos aproveitados da gravacao e tempo de cada palavra (no original)
GR=lambda n:som.le(f'{EP}/bruto-{n}.wav');X={n:GR(n) for n in('golias','atendente','davi')};TEL='highpass=f=420,lowpass=f=3300,acompressor=threshold=0.1:ratio=5:makeup=2'
FALAS=dict(
 g1=('golias',[(1.0,1.9),(2.66,4.95)],1.12,'Moça,@1.1 quero@2.85 denunciar@3.1 uma@3.7 CRIANÇA!@3.93'),
 g2=('golias',[(6.95,8.0),(9.62,10.75)],1.1,'Um@7.0 metro...@7.3 e@9.7 meio.@9.9'),
 g3=('golias',[(12.1,13.5)],1.05,'Isso@12.12 não@12.46 vem@12.66 ao@12.9 CASO!@13.03'),
 g4=('golias',[(15.15,16.1),(16.75,18.0)],1.05,'Estava!@15.2 Com@16.8 uma@17.02 PEDRINHA!@17.2'),
 g5=('golias',[(19.9,23.95),(24.95,25.95)],1.2,'Só@19.95 espada,@20.2 lança,@21.15 escudo,@22.0 capacete@22.95 e...@23.68 armadura.@25.0'),
 g6=('golias',[(26.7,27.2),(27.7,29.0)],1.,'SOCORRO!@27.95'),
 g7=('golias',[(31.4,32.75)],1.,'Ele@31.75 tá@31.98 vindo...@32.18'),
 a1=('atendente',[(0,1.85)],1.1,'Qual@0 a@.24 altura@.35 do@.8 agressor?@1.0'),
 a2=('atendente',[(4.05,5.2)],1.05,'E@4.1 a@4.3 do@4.5 senhor?@4.65'),
 a3=('atendente',[(5.96,7.2)],1.05,'Ele@5.98 estava@6.24 armado?@6.46'),
 a4=('atendente',[(7.8,8.75)],1.,'E@7.85 o@8.02 senhor?@8.12'),
 a5=('atendente',[(9.3,9.95),(10.2,11.1)],1.,'Senhor...@9.35 ele@10.28 está@10.42 aí?@10.7'),
 a6=('atendente',[(11.5,12.05),(12.4,13.05)],1.,'Senhor?@11.55 Senhor?@12.46'),
 d1=('davi',[(0,.75),(.85,2.2)],1.06,'Oi,@0 moço!@.28 Achei@.92 OUTRA!@1.38'),
 d2=('davi',[(2.9,3.55),(3.72,5.5),(6.1,7.17)],1.06,'Moça,@2.95 achei@3.8 um@4.18 GIGANTE!@4.32 Vocês@6.16 vêm@6.5 BUSCAR?@6.74'))
V={}
for k,(q,p,v,w) in FALAS.items():
    y,t=som.fala(X[q],p,v,dict(golias=-2.2,atendente=0,davi=2.6)[q],TEL if q=='atendente' else '');V[k]=dict(q=q,y=y,d=len(y)/som.R,P=[(a.split('@')[0],t(float(a.split('@')[1]))) for a in w.split()],b=som.boca(y,FPS))
# ---------- cenas: nome, folga antes da fala, fala, folga depois
CENAS=[('gancho',.12,'g1',.1),('galo',.05,'a1',.05),('altura',.12,'g2',.1),('gigante',.05,'a2',.12),('caso',.05,'g3',.05),('armado',.04,'a3',.06),('pedrinha',.04,'g4',.45),('senhor',.05,'a4',.35),('armas',.05,'g5',.35),('ai',.05,'a5',.05),('vindo',.1,'g7',.1),('davi',.05,'d1',.2),('corre',.05,'g6',.6),('cai',.0,None,1.25),('alo',.25,'a6',.25),('fim',.3,'d2',.9)]
T0={};TF={};FA=[];t=0.
for n,a,f,b in CENAS:
    T0[n]=t
    if f:FA.append((f,t+a));t+=a+V[f]['d']+b
    else:t+=b
    TF[n]=t
DUR=t;NO=[n for n,*_ in CENAS];d_=lambda n:TF[n]-T0[n];IN=dict(FA)
def pal(f,i):return IN[f]+V[f]['P'][i][1]
def cena(t):return next((n for n in NO if t<TF[n]),NO[-1])
# ---------- atores
import pickle,hashlib
_h=hashlib.md5(b''.join(open(f,'rb').read() for f in(os.path.abspath(__file__),*(EP+'/../../personagens2d/'+m+'.py' for m in('movimentos','rig','som'))))).hexdigest()[:10];_n=[0]
def guarda(*a,**k):
    """calcula os movimentos uma vez e reaproveita entre os processos"""
    _n[0]+=1;f=f'{EP}/quadros/mov-{_h}-{_n[0]}.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    r=sequencia(*a,**k);pickle.dump(r,open(f+str(os.getpid()),'wb'));os.replace(f+str(os.getpid()),f);return r
GOL={**ELENCO['Golias'],'chapeu':None,'armadura':None,'galo':1};DAV=ELENCO['Davi pastor'];ATE={**ELENCO['Marta'],'fone':1};ED=.74
def tel(f,**k):# celular na orelha, com a mao de tras
    def g(t):q=dict(f(t));q.update(mao_f=(-104.,-66.),ang_f=-72.,dedos_f=SEG,obj_f=23.,cam_f=1.,cot_f=1.,cel=10.,cel_e=.78);q.update({a:(v(t) if callable(v) else v) for a,v in k.items()});return q
    return g
def dl(f,s):return lambda t:f(t+s)
tt=lambda f:(lambda t:S(t*f))
chora=lambda t:soma(D['chorar'](t+1.2),quadril=(0,40),cab_y=S(t*13)*2)
aponta=nova(.35,lambda t:dict(mao_t=(S(t*13)*5,0)),mao_t=(104,-96),ang_t=-128,dedos_t=ap,cot_t=1,cam_t=1,sob_ang=1.2,sorriso=-1.1,inclina=.25,cab=5,olhar=(.2,-.9),palp=.8)
punho=nova(.25,lambda t:dict(mao_t=(0,S(t*16)*14),cab_y=S(t*28)*1.5),mao_t=(118,-20),ang_t=-84,dedos_t=pu,tronco=8,sob_ang=-1.2,cab=-5,sorriso=-.6)
belisca=nova(.2,None,mao_t=(104,4),ang_t=-70,dedos_t=[.55,.9,.95,1,.35,0],tronco=5,palp=.55,sob_ang=-.9,olhar=(.8,.2),sorriso=-.6)
disfar=nova(.3,lambda t:dict(olhar=((1. if (t*1.4)%1<.5 else -1.)*1.1,0)),mao_t=(60,96),ang_t=60,sorriso=.1,sob_alt=.9,cab=-3,larg=.6)
def conta(t):# mostra uma arma por palavra, com a mao
    q=pose(mao_t=(112,30),ang_t=-50,dedos_t=ab,tronco=3,sorriso=.7,sob_alt=.5);T_=T0['armas']+t
    for i in(1,2,3,4,6):q=soma(q,mao_t=((-1)**i*10*math.exp(-((T_-pal('g5',i))/.16)**2),34*math.exp(-((T_-pal('g5',i))/.13)**2)),cab=(-1)**i*7*math.exp(-((T_-pal('g5',i)-.05)/.16)**2))
    return respira(q,t)
def olha_tras(t):q=dict(D['susto'](t+.05));q['volta']=35-70*e(t,.0,.3);return q
def foge(t):q=correr(t+.1);q.update(volta=42.,boca=.8,sob_alt=1.2,sob_ang=.9,palp=1.3,obj_f=23.,cel_e=.78,cel=40.);return q
LG=[('gancho',tel(chora)),('galo',tel(aponta)),('altura',tel(D['olhar em volta'])),('gigante',tel(D['suspirar'])),('caso',tel(D['parar!'])),('armado',tel(D['raiva'])),('pedrinha',tel(lambda t:punho(t) if t<IN['g4']+V['g4']['P'][1][1]-T0['pedrinha'] else belisca(t-(IN['g4']+V['g4']['P'][1][1]-T0['pedrinha'])))),('senhor',tel(disfar)),('armas',tel(conta)),('ai',tel(D['medo'])),('vindo',tel(D['medo'])),('davi',tel(olha_tras)),('corre',foge),('cai',lambda t:mais(cair(t+.12),obj_f=0.))]
QG,_=guarda([(n,f,d_(n)) for n,f in LG],FPS,troca=.32)
LD=[('davi',lambda t:mais(acenar(t+.25) if t<.75 else pose(mao_t=(116,-60+S(t*20)*5),ang_t=-90,dedos_t=SEG,cot_t=1,cam_t=1,sorriso=1.,sob_alt=.8,cab=4),obj_f=17.)),('corre',lambda t:mais(D['rir'](t+.2),obj_f=17.)),('cai',D['pular']),('alo',lambda t:dict(pegar(t*1.25),obj_t=23. if t*1.25>.95 else 0.,cel_e=1.,cel=0.)),('fim',lambda t:mais(D['parado'](t),volta=20.,mao_t=(98.,-52.),ang_t=-112.,dedos_t=SEG,cam_t=1.,cot_t=1.,obj_t=23.,cel=-10.,cel_e=1.,sorriso=1.,mao_f=(-96.,30.-34*e(t,1.4,1.7)*(.7+.3*S(t*7))) if t>1.3 else (-60.,110.),ang_f=200. if t>1.3 else 88.,dedos_f=tuple(ab) if t>1.3 else tuple(so),cab=S(t*3)*4))]
QD,_=guarda([(n,f,d_(n)) for n,f in LD],FPS,troca=.3)
QA,_=guarda([('a',lambda t:mais(respira(pose(volta=20.,mao_t=(70.,112.),palp=.72,sorriso=.05),t),cab=S(t*1.3)*3,sob_alt=.3*max(0,S(t*1.1))),DUR)],FPS)
def fala_em(Q,quem,i0=0):
    for f,a in FA:
        if V[f]['q']!=quem:continue
        for j,(o,l) in enumerate(V[f]['b']):
            i=int(round(a*FPS))+j-i0
            if 0<=i<len(Q):Q[i]=dict(Q[i],boca=float(o)*1.05,larg=float(l),cab_y=Q[i]['cab_y']-float(o)*4,sob_alt=Q[i]['sob_alt']+float(o)*.35)
    return Q
iD=int(round(T0['davi']*FPS));QG=fala_em(QG,'golias');QD=fala_em(QD,'davi',iD);QA=fala_em(QA,'atendente')
for f in('gancho','galo','altura','gigante','caso','armado','senhor'):
    for i in range(int(T0[f]*FPS),int(TF[f]*FPS)):QG[i]['galo']=1+.07*S(i/FPS*9)+(.35*math.exp(-((i/FPS-T0['galo']-.35)/.16)**2)+.3*math.exp(-((i/FPS-T0['galo']-.95)/.16)**2) if f=='galo' else 0)
# ---------- objetos soltos
def lanca_(c,p):p.risco([(0,150),(0,-210)],10,(24,14,10),ponta=(0,0));p.risco([(0,150),(0,-210)],6.5,(132,86,48),ponta=(0,0));p.forma([(-13,-205),(0,-272),(13,-205),(0,-190)],PRATA,3,suave=False,sombra=(PRATA_S,(10,0),(-12,0)))
def espada_(c,p):c.save();c.scale(1.5,1.5);p.forma([(-6,-14),(-5.4,-112),(0,-132),(5.4,-112),(6,-14)],(206,214,222),2.2,suave=False,sombra=((120,130,150),(6,0),(-8,0)));p.risco([(0,-18),(0,-108)],1.4,(110,120,140));p.forma([(-22,-18),(22,-18),(24,-10),(-24,-10)],OURO,2,suave=False);p.risco([(0,-10),(0,16)],8,(20,14,12),ponta=(0,0));p.risco([(0,-9),(0,15)],5,(110,62,36),ponta=(0,0));c.restore()
def escudo_(c,p):
    for r_,a,b in((92,BRONZE,BRONZE_S),(66,(150,70,52),(96,38,40)),(24,OURO,OURO_S)):p.forma([(r_*math.cos(g),r_*math.sin(g)) for g in np.linspace(0,6.283,18,endpoint=False)],a,3.2,sombra=(b,(r_,-r_),(-r_,r_)))
    for i in range(10):g=i*.628;p.forma([(79*math.cos(g)+5*math.cos(h),79*math.sin(g)+5*math.sin(h)) for h in np.linspace(0,6.283,7,endpoint=False)],OURO,1.6)
def elmo_(c,p):p.forma([(-52,34),(-56,-10),(-34,-52),(0,-62),(36,-52),(58,-10),(54,34),(30,30),(26,4),(-22,4),(-28,30)],BRONZE,3.2,n=6,sombra=(BRONZE_S,(40,-50),(-50,30)));p.forma([(-54,-60),(-20,-92),(30,-92),(56,-62),(30,-58),(0,-66),(-30,-56)],(44,38,46),2.8);p.risco([(-54,-2),(0,-10),(56,-2)],6,OURO,ponta=(0,0))
def couraca_(c,p):
    k=p.forma([(-62,-66),(-30,-74),(-14,-56),(14,-56),(32,-74),(64,-66),(58,0),(50,62),(0,72),(-50,62),(-58,0)],BRONZE,3.4,sombra=(BRONZE_S,(50,-60),(-60,60)));p.dentro(k)
    for j in range(8):
        for i in range(8):x=-66+i*19+(j%2)*9.5;y=-56+j*17;p.forma([(x-9,y),(x+9,y),(x+7,y+13),(x,y+18),(x-7,y+13)],mix(BRONZE,BRONZE_S,(j%3)*.2),1.5)
    p.fora();p.risco([(-62,-66),(-30,-74),(-14,-56),(14,-56),(32,-74),(64,-66)],3.4)
ARMAS=[(1,espada_,-262,-4,97,.0),(2,lanca_,250,-90,-74,.0),(3,escudo_,235,-86,14,.0),(4,elmo_,-190,-38,-12,.0),(6,couraca_,-300,-70,-10,.0)]
def solto(c,cam,f,x,y,g,k=1.,sem=3):c.save();cam.poe(c);c.translate(x,y);c.rotate(g);c.scale(k,k);f(c,Pena(c,sem));c.restore()
def pedrinha_(c,p):p.forma([(-13,6),(-14,-5),(-4,-13),(9,-10),(15,1),(8,9)],(176,166,156),2.6,sombra=((112,100,104),(8,-12),(-10,8)));p.risco([(-5,-8),(3,-9)],2.4,(226,220,210),n=3)
def fone_(c,p):p.forma([(-17,-40),(-12,-45),(12,-45),(17,-40),(17,34),(12,39),(-12,39),(-17,34)],(44,46,58),2.8,n=3);p.forma([(-13,-36),(13,-36),(13,28),(-13,28)],(150,214,236),1.4,suave=False);p.risco([(-7,-26),(7,-26)],3,(60,150,90));p.risco([(-6,20),(6,20)],4.4,(214,60,56))
def sola(c,p,x,k,vira):
    """sola gigante da sandalia do Golias caido"""
    L=lambda P:[(x+vira*a*k,b*k) for a,b in P];q=p.forma(L([(-52,0),(-60,-60),(-48,-130),(-62,-210),(-50,-282),(0,-306),(52,-280),(62,-205),(50,-125),(56,-55),(46,0)]),(122,78,50),4,sombra=((72,42,34),(x+50*k,-300*k),(x-50*k,0)));p.dentro(q);p.risco(L([(-44,-10),(-50,-60),(-38,-130),(-51,-208),(-41,-272),(0,-292),(42,-270),(51,-203),(40,-125),(46,-55),(38,-10)]),2.4,(206,160,108),220)
    for y in(-250,-215,-180,-60,-30):p.risco(L([(-44,y),(0,y+8),(46,y)]),2,(84,50,36),200)
    p.fora()
    for i,(a,b,r_) in enumerate(((-38,-300,19),(-12,-318,17),(11,-320,15),(31,-312,14),(49,-296,13))):p.forma(L([(a+r_*math.cos(g),b+r_*1.1*math.sin(g)) for g in np.linspace(0,6.283,10,endpoint=False)]),GOL['pele'],3.2,sombra=(GOL['pele_s'],(x+a*k,(b-r_)*k),(x+a*k,(b+r_)*k)))
def estrela(c,p,x,y,r_,g):p.forma([(x+(r_ if i%2==0 else r_*.45)*math.cos(g+i*.628),y+(r_ if i%2==0 else r_*.45)*math.sin(g+i*.628)) for i in range(10)],(255,220,90),2.4,suave=False)
VALE=None
ZG=1.34
def camera(n,u,t):# u de 0 a 1 dentro da cena
    s=lambda a,b,w=None:a+(b-a)*(e(u,0,1) if w is None else w)
    k=dict(gancho=(s(6,16),s(-318,-352),s(2.1,2.62)),galo=(s(22,34),s(-496,-512),s(2.75,3.3)),altura=(s(10,14),s(-478,-484),s(2.65,2.85)),gigante=(0,s(-330,-300),s(1.25,1.08)),caso=(s(20,26),s(-390,-400),s(2.4,2.6)),armado=(s(24,30),s(-494,-502),s(2.7,2.95)),pedrinha=(26,-385,s(2.2,2.35)),senhor=(s(24,28),s(-505,-512),s(2.95,3.2)),armas=(-14,s(-292,-286),s(1.62,1.52)),ai=(s(18,20),s(-470,-478),s(2.6,2.8)),vindo=(10,-385,s(2.9,3.1)),davi=(s(-88,-80),s(-275,-280),s(1.58,1.66)),cai=(0,0,0),alo=(s(905,908),s(-288,-292),s(2.55,2.65)),fim=(s(918,922),s(-196,-214),s(2.5,2.05))).get(n)
    if n=='corre':x=gx(t);return Cam(x+20-120*(1-e(t,T0['corre'],T0['corre']+.9)),-275,1.6)
    if n=='cai':return Cam(gx(t)+20-230*e(t,T0['cai'],T0['cai']+.7),-230,1.6-.28*e(t,T0['cai'],T0['cai']+.7))
    return Cam(*k)
def gx(t):
    if t<T0['corre']:return 0.
    a=t-T0['corre'];b=d_('corre');v=lambda z:430*1.42*max(0,z-.12);return v(min(a,b))+(60*e(a,b,b+.4) if a>b else 0)
def treme(t):
    o=0.
    for q,k in SOCO:
        if 0<=t-q<.45:o+=k*math.exp(-(t-q)*9)
    return o
SOCO=[(pal('g5',i),13) for i in(1,2,3,4,6)]+[(T0['cai']+.64,46),(pal('g4',0),12),(pal('g3',4),9)]+[(T0['corre']+.15+i*.285,9) for i in range(6)]
ATEND=[('a1','galo'),('a2','gigante'),('a3','armado'),('a4','senhor'),('a5','ai'),('a6','alo')]
def janela(c,t,n):
    """a atendente numa janelinha redonda"""
    if n not in dict((b,a) for a,b in ATEND):return
    a=t-T0[n];r=185;x,y=W-240,300
    k=salto(a,.16);c.save();c.translate(x,y);c.scale(k,k);c.drawCircle(0,0,r+16,skia.Paint(AntiAlias=True,Color=cor((26,16,18))));c.drawCircle(0,0,r+8,skia.Paint(AntiAlias=True,Color=cor((255,214,74))));K=skia.Path();K.addCircle(0,0,r);c.clipPath(K,skia.ClipOp.kIntersect,True);c.drawCircle(0,0,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-r),skia.Point(0,r)],[cor((58,150,160)),cor((26,84,110))])))
    p=Pena(c,2)
    for i in range(3):p.risco([(-r,-120+i*70),(r,-130+i*70)],3,(30,96,116),150,ponta=(0,0),n=3)
    c.translate(-12,560);c.scale(1.62,1.62);desenhar(c,QA[min(len(QA)-1,int(t*FPS))],ATE,5);c.restore();texto(c,'ATENDIMENTO',x,y+r+34,46,(255,255,255),g=-2,k=k)
def quadro(i):
    global VALE
    VALE=VALE or vale();t=i/FPS;n=cena(t);u=(t-T0[n])/d_(n);a=t-T0[n];cam=camera(n,u,t);z=treme(t);cam.tx+=z*S(t*95);cam.ty+=z*S(t*121+1);s=skia.Surface(W,H);c=s.getCanvas();fundo(c,cam,VALE);g=QG[min(i,len(QG)-1)];d=QD[min(max(0,i-iD),len(QD)-1)]
    if n not in('davi','corre','cai','alo','fim'):
        if n in('armas','ai','vindo'):
            for j,f,x,y,an,_ in ARMAS:
                h=t-(pal('g5',j)-.02);Y=y
                if n=='armas':
                    if h<-.2:continue
                    if h<0:Y=y-900*(h/.2)**2;an+=h*500
                    else:Y=y-26*abs(S(h*16))*math.exp(-h*9);an+=9*S(h*24)*math.exp(-h*7)
                solto(c,cam,f,x,Y,an)
        ator(c,cam,0,g,GOL)
        if n=='armas':
            for j,f,x,y,an,_ in ARMAS:poeira(c,cam,x,0,(t-pal('g5',j))/.5,.8,j)
        if n=='gancho':
            c.save();cam.poe(c);p=Pena(c,4);pedra(p,40,34,2.05);pedra(p,-118,30,.9);c.restore()
            if a<.75:v=a/.1 if a<.1 else 1;X=(-330+300*v,-160-60*v) if a<.1 else (-30-(a-.1)*330,-108-420*(a-.1)+1150*(a-.1)**2);solto(c,cam,pedrinha_,X[0],X[1],a*900,1.15);poeira(c,cam,-30,-88,(a-.1)/.35,.5,3,6)
        if n in('ai','vindo'):# gotas de suor
            for j in range(3):h=(t*1.6+j/3)%1;c.save();cam.poe(c);p=Pena(c,j);x=(-70,96,84)[j]*1.1+(-1 if j==0 else 1)*h*34;y=-480+h*90-30*S(h*3.1);p.forma([(x,y-13),(x+7,y),(x,y+8),(x-7,y)],(170,220,240),2,contorno=(50,100,130));c.restore()
    elif n in('davi','corre','cai'):
        x=gx(t);xd=-232
        if n=='davi':ator(c,cam,52,g,GOL);X=xd-190*(1-e(a,0,.22));ator(c,cam,X,d,DAV,e_=ED,y=-34*abs(S(a*9))*(a<.36))
        if n=='davi' and a>.72:k=salto(a-.72,.2);solto(c,cam,pedrinha_,-161,-226+S((a-.0)*20)*3.5,10*S(a*9),1.25*k)
        else:
            if n=='corre':ator(c,cam,xd,d,DAV,e_=ED)
            for j in range(12):
                q=T0['corre']+.15+j*.2
                if q<TF['corre']:poeira(c,cam,gx(q)-70,0,(t-q)/.6,1.05,j)
            if n=='cai':
                poeira(c,cam,x-190,4,(a-.64)/1.,3.2,40,16)
            ator(c,cam,x+52,g,GOL,y=48*e(a,.35,.78) if n=='cai' else 0,sombra=not(n=='cai' and a<.6 and a>.35))
            if n=='cai':
                poeira(c,cam,x-90,30,(a-.64)/1.1,2.7,41,20)
                h=a-.5
                if h>0:solto(c,cam,fone_,x-120-520*h,-300-500*h+1000*h*h if h<.9 else -10,h*700,.95)
    elif n=='alo':
        # celular chega quicando
        h=a;ator(c,cam,860,d,DAV,e_=1.)
        if int(d.get('obj_t',0))!=23:X=1080-(1080-926)*min(1,h/.42);Y=-20-abs(S(h/.42*PI*1.5))*70*max(0,1-h/.42);solto(c,cam,fone_,X,Y,-h/.42*360*(h<.42)+82*(h>=.42),.9)
    else:
        c.save();cam.poe(c);p=Pena(c,6);c.drawOval(skia.Rect.MakeLTRB(700,-26,1180,30),skia.Paint(AntiAlias=True,Color=cor((74,44,40),150),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8)));sola(c,p,812,1.28,1);sola(c,p,1012,1.28,-1)
        for j in range(4):w=t*3.4+j*1.571;estrela(c,p,912+190*math.cos(w),-486+34*S(w),17+6*S(w),w)
        c.restore();ator(c,cam,915,d,DAV,e_=.92,y=26)
    janela(c,t,n)
    # ---------- textos
    if n=='gancho':placa(c,'GOLIAS, 2,90 m',255,a-.05,96)
    if n=='altura':placa(c,'1,50 m',300,t-pal('g2',2),120)
    if n=='pedrinha' and t>=pal('g4',3)-.05:
        h=t-pal('g4',3)+.05;k=salto(h,.18);x,y=W-290,1090;c.save();c.translate(x,y);c.scale(k,k);c.drawLine(130,130,250,260,skia.Paint(AntiAlias=True,Color=cor((26,16,18)),StrokeWidth=62,StrokeCap=skia.Paint.kRound_Cap));c.drawLine(130,130,250,260,skia.Paint(AntiAlias=True,Color=cor((150,92,52)),StrokeWidth=40,StrokeCap=skia.Paint.kRound_Cap));c.drawCircle(0,0,206,skia.Paint(AntiAlias=True,Color=cor((26,16,18))));c.drawCircle(0,0,196,skia.Paint(AntiAlias=True,Color=cor((214,170,80))));c.drawCircle(0,0,172,skia.Paint(AntiAlias=True,Color=cor((206,232,236))));c.scale(3.4,3.4);c.rotate(6*S(t*8));pedrinha_(c,Pena(c,7));c.restore();placa(c,'TAMANHO REAL',1345,h-.12,64,(255,255,255),3)
    if n=='armas':
        N_=sum(t>=pal('g5',j) for j in(1,2,3,4,6))
        if N_:ul=max(pal('g5',j) for j in(1,2,3,4,6) if t>=pal('g5',j));texto(c,f'ITENS: {N_}',W/2,300,110,(255,214,74),g=-2.5,k=1+.25*math.exp(-(t-ul)*12))
    if n=='fim':placa(c,'ACHADOS E PERDIDOS',250,t-pal('d2',4),92)
    for f,b in FA:
        if b-.02<=t<b+V[f]['d']+.12 and cena(b+.01)==n:legenda(c,V[f]['P'],t-b,1470,86,dict(golias=(255,176,96),atendente=(140,226,240),davi=(180,236,120))[V[f]['q']],aos_poucos=f=='g5')
    acaba(c);return s.makeImageSnapshot()
def trilha():
    R=som.R;N=int(DUR*R)+R;o=np.zeros(N);v=np.zeros(N)
    def poe(x,t,g=1.,b=o):i=max(0,int(t*R));x=x[:max(0,N-i)];b[i:i+len(x)]+=g*x
    for f,a in FA:poe(V[f]['y'],a,1.,v)
    m=som.musica(DUR+.5);gm=np.ones(len(m));ts=np.arange(len(m))/R
    def corta(a,b,k=0.):gm[(ts>=a)&(ts<b)]=k
    corta(T0['senhor'],T0['armas']);corta(T0['ai'],T0['davi'],0);corta(TF['corre'],T0['fim'],0);x=np.convolve(gm,np.ones(2400)/2400,'same')*m;dv=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));x*=1-.45*np.clip(dv[:len(x)]/.10,0,1);poe(x,0,.30)
    poe(som.vento(.12),0,.7);poe(som.tique(),.1,.9);poe(som.dig(),T0['galo'],.6);poe(som.mola(),T0['galo']+.3,.35);poe(som.mola(),T0['galo']+.92,.28)
    for n in('gigante','armado','senhor','ai','alo'):poe(som.dig(),T0[n],.5)
    for n in('altura','caso','pedrinha','armas','davi','fim'):poe(som.vento(.22),T0[n]-.1,.35)
    poe(som.vento(.7,200,700),T0['gigante'],.6);poe(som.estalo(),pal('g2',2),.8);poe(som.estalo(),pal('g4',3)-.05,1.);poe(som.tique(),pal('g4',3)+.25,.6);poe(som.grilo(1.1),T0['senhor']+.75,1.4)
    for j,f in((1,900),(2,640),(3,330),(4,480),(6,240)):poe(som.vento(.2),pal('g5',j)-.2,.4);poe(som.metal(f),pal('g5',j),.55);poe(som.baque(.5),pal('g5',j),.6)
    for i in range(int((T0['davi']-T0['ai'])/.42)):poe(som.baque(.5),T0['ai']+i*.42,.55);poe(som.baque(.4),T0['ai']+i*.42+.14,.4)
    poe(som.susto_(),T0['davi']+.05,.45);poe(som.estalo(),T0['davi']+.2,.6);poe(som.tremor(d_('corre')),T0['corre'],.35)
    for i in range(6):poe(som.passo_(),T0['corre']+.15+i*.285,.8)
    poe(som.vento(.55,300,1800),T0['cai']+.15,.9);poe(som.baque(1.4),T0['cai']+.64,1.1);poe(som.metal(200,1.4),T0['cai']+.66,.35);poe(som.tremor(1.2),T0['cai']+.64,.5)
    for k in(0,.28,.42):poe(som.tique(),T0['alo']+k,.7)
    poe(som.piu(),T0['fim']+.1,.8);poe(som.piu(),T0['fim']+.7,.6);poe(som.estalo(),pal('d2',4),.8);poe(som.metal(1046,1.6),TF['fim']-.75,.35);poe(som.beliscada(1318),TF['fim']-.75,.6)
    y=(o*.62+v*1.55)[:int(DUR*R)];y[-int(.12*R):]*=np.linspace(1,0,int(.12*R));return np.tanh(y*1.15)
if __name__=='__main__':
    c_=sys.argv[1]
    if c_=='som':
        import scipy.io.wavfile as WV;y=trilha();WV.write(EP+'/quadros/som.wav',som.R,(np.clip(y,-1,1)*32000).astype(np.int16));print(f'{DUR:.2f}s',{k:round(v,2) for k,v in T0.items()})
    elif c_=='ver':
        L=[float(x) if x[0].isdigit() else T0[x.split('+')[0]]+float(x.split('+')[1]) for x in sys.argv[2].split(',')];nc=min(6,len(L));s=skia.Surface(540*nc,960*-(-len(L)//nc));c=s.getCanvas()
        for j,t in enumerate(L):c.drawImageRect(quadro(int(t*FPS)),skia.Rect.MakeXYWH(540*(j%nc),960*(j//nc),540,960),LIN)
        s.makeImageSnapshot().save(sys.argv[3],skia.kPNG)
    else:
        a,n=int(sys.argv[2]),int(sys.argv[3]);NQ=int(DUR*FPS)
        for i in [i for i in range(NQ) if i%3==0 and i//3%n==a]+[i for i in range(NQ) if i%3 and i%n==a]*(len(sys.argv)<5):
            f=f'{EP}/quadros/{i:04d}.jpg'
            if not os.path.exists(f):quadro(i).save(f+'.tmp',skia.kJPEG,95);os.replace(f+'.tmp',f)
