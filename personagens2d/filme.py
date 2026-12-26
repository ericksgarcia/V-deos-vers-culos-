"""Um episodio e uma lista de cenas. Este arquivo cuida do resto: vozes, boca, movimentos, camera, legenda, som e video.
no episodio:  Filme(...).comando()      no terminal:  python 01-magos.py ver cena1+.5,cena2 saida.png | folha saida.png | som | tudo"""
import sys,json,subprocess,glob,multiprocessing as mp,shutil
from estudio import *
import som
D={n:f for n,f,d in LISTA};SEG=tuple(MAOS['segurar']);AB=tuple(MAOS['aberta']);PU=tuple(MAOS['punho']);AP=tuple(MAOS['apontar']);SO=tuple(MAOS['solta']);FPS=30
class A:
    """ator em cena. mov: nome do movimento ou funcao t->pose. k: controles fixos ou funcoes do tempo. mf/mt: desenho preso na mao f/t"""
    def __init__(s,nome,mov='parado',x=0,y=0,e=1.,esp=False,desde=0.,ritmo=1.,mf=None,mt=None,sombra=True,some=None,corta=None,**k):s.corta=corta;s.nome,s.mov,s.x,s.y,s.e,s.esp,s.desde,s.ritmo,s.mf,s.mt,s.sombra,s.some,s.k=nome,mov,x,y,e,esp,desde,ritmo,mf,mt,sombra,some,k
    def pose(s,t):
        f=D[s.mov] if isinstance(s.mov,str) else s.mov;q=dict(f(t*s.ritmo+s.desde))
        for a,v in s.k.items():q[a]=v(t) if callable(v) else v
        return q
class Cena:
    """falas: ids (ou (id,espera)); cam: ((x,zoom,pe),(x,zoom,pe)) com pe = altura da linha do chao na tela; atores: A(...) ou funcoes (c,cam,a,u) na ordem de desenho"""
    def __init__(s,nome,falas=(),atores=(),cam=((0,2.,1480),),dur=None,antes=.08,depois=.14,fundo=None,placa=None,sons=(),treme=(),mudo=False,tela=None,leg_y=1470,luz=None):
        s.nome,s.falas,s.atores,s.cam,s.dur,s.antes,s.depois,s.fundo,s.placa,s.sons,s.treme,s.mudo,s.tela,s.leg_y,s.luz=nome,falas,atores,cam,dur,antes,depois,fundo,placa,sons,treme,mudo,tela,leg_y,luz
def val(v,a):return v(a) if callable(v) else v
class Filme:
    def __init__(s,ep,arquivo,papeis,cenas,fundos,fichas={},musica={},pasta=None,aos_poucos=False,ensaio=None):
        s.ap=aos_poucos;s.ens=ensaio or {}
        s.ep,s.arq,s.papeis,s.cenas,s.fundos,s.fichas,s.mus=ep,arquivo,papeis,cenas,fundos,fichas,musica;s.pasta=pasta or AQ+'/../producao/lote-01';s.q=f'{s.pasta}/quadros/{ep}';s._f={};s.f0=next(iter(fundos));s._Q=None;s._u={}
        J={}
        for f in glob.glob(s.pasta+'/falas-*.json'):
            for k,v in json.load(open(f,encoding='utf8')).items():
                if k[:2]==ep:J[k[2:]]=(os.path.basename(f)[6:-5],v)
        X={};s.V={};usadas=[]
        for C in cenas:
            for z in C.falas:
                k=z if isinstance(z,str) else z[0];usadas.append(k)
                if k in s.ens:P=papeis[k[0]];s.V[k]=dict(ator=P.get('ator'),cor=P['cor'],y=np.zeros(int(s.ens[k]['d']*som.R)),**s.ens[k]);continue
                n,v=J[k if k in J else k[:-1]];P=papeis[k[0]] if k not in papeis else papeis[k]
                if n not in X:X[n]=som.le(f'{s.pasta}/bruto-{n}.wav')
                y,t=som.fala(X[n],som.partes(X[n],v['ini'],v['fim'],P.get('pausa',.16)),P.get('vel',1.08),P.get('semi',0),P.get('filtro',''));s.V[k]=dict(ator=P.get('ator'),cor=P['cor'],y=y,d=len(y)/som.R,P=[(w,t(z_)) for w,z_ in v['palavras']],b=som.boca(y,FPS))
        s.sobra=sorted(set(J)-set(usadas)-{k[:-1] for k in usadas});T=0.;s.t0={};s.tf={};s.FA=[]
        for C in cenas:
            s.t0[C.nome]=T;a=C.antes
            for z in C.falas:
                k,w=(z,0.) if isinstance(z,str) else z;a+=w;s.FA.append((k,T+a,C.nome));a+=s.V[k]['d']+.06
            d=C.dur if C.dur and not C.falas else max(C.dur or 0,a+C.depois);T+=round(d*FPS)/FPS;s.tf[C.nome]=T
        s.dur=T;s.C={C.nome:C for C in cenas};s.IN={k:t for k,t,_ in s.FA}
    def quando(s,w,n):
        """momento dentro da cena: numero, ou 'fala:palavra' com ajuste opcional ('m1:2+.1')"""
        if not isinstance(w,str):return s.t0[n]+w
        w,_,m=w.partition('+');k,_,i=w.partition(':');return s.IN[k]+(s.V[k]['P'][min(int(i),len(s.V[k]['P'])-1)][1] if i else 0)+float(m or 0)
    def rel(s,w,n):return s.quando(w,n)-s.t0[n]
    def cena(s,t):return next((C for C in s.cenas if t<s.tf[C.nome]-1e-6),s.cenas[-1])
    def _seq(s,nome,CS):
        L=[];M=[]
        for C in CS:
            for a in C.atores:
                if isinstance(a,A) and a.nome==nome:L.append((C.nome,a.pose,s.tf[C.nome]-s.t0[C.nome]))
        Q,N=sequencia(L,FPS,troca=.28);o={}
        for q,n in zip(Q,N):o.setdefault(n,[]).append(q)
        for k,t,n in s.FA:
            if s.V[k]['ator']!=nome or n not in o:continue
            i0=int(round((t-s.t0[n])*FPS))
            for j,(b,l) in enumerate(s.V[k]['b']):
                if 0<=i0+j<len(o[n]):q=o[n][i0+j];o[n][i0+j]=dict(q,boca=float(b)*1.05,larg=float(l),cab_y=q['cab_y']-float(b)*4,sob_alt=q['sob_alt']+float(b)*.35)
        return o
    def movimentos(s,so=None):
        CS=[C for C in s.cenas if so is None or C.nome in so];
        N=list(dict.fromkeys(a.nome for C in CS for a in C.atores if isinstance(a,A)))
        with mp.get_context('fork').Pool(4,_ini,(s,CS)) as p:return dict(zip(N,p.map(_mov,N,1)))
    def fundo(s,n):
        if n not in s._f:s._f[n]=s.fundos[n]()
        return s._f[n]
    def quadro(s,i,MV):
        t=i/FPS+1e-4;C=s.cena(t);n=C.nome;a=t-s.t0[n];d=s.tf[n]-s.t0[n];u=a/d;K=C.cam if not callable(C.cam) else (C.cam(a),);k0,k1=K[0],K[-1];w=u*u*(3-2*u) if len(K)>1 else 0;x,z,pe=(p*(1-w)+r*w for p,r in zip(k0,k1));cam=Cam(x,-(pe-H/2)/z,z)
        g=sum(f*math.exp(-(t-q)*9) for q,f in((s.quando(q,n),f) for q,f in C.treme) if 0<=t-q<.45);cam.tx+=g*S(t*95);cam.ty+=g*S(t*121+1)
        VOZ[0]=0.
        for k,b,m in s.FA:
            if m==n and k[0]!='z' and s.V[k]['ator'] is None:
                j=int((t-b)*FPS);B=s.V[k]['b']
                if 0<=j<len(B):VOZ[0]=float(B[j][0])
        o=skia.Surface(W,H);c=o.getCanvas();c.clear(cor((20,14,18)));SOL[0]=C.luz or (255,214,140,95)
        SOL[:]=[SOL[0][:3],SOL[0][3]];fundo(c,cam,s.fundo(val(C.fundo or s.f0,a)))
        for b in C.atores:
            if not isinstance(b,A):c.save();b(c,cam,a,u);c.restore();continue
            if b.some and not b.some(a):continue
            L=MV[b.nome][n];q=L[min(len(L)-1,int(a*FPS))];X,Y=val(b.x,a),val(b.y,a);F=s.fichas.get(b.nome) or ELENCO[b.nome]
            c.save()
            if b.corta is not None:mt=c.getTotalMatrix();cam.poe(c);c.clipRect(skia.Rect.MakeLTRB(-3000,-3000,3000,b.corta));c.setMatrix(mt)
            ator(c,cam,X,q,F,Y,val(b.e,a),sem=sum(map(ord,b.nome))%97,esp=b.esp,sombra=b.sombra,ar=max(0,-Y));c.restore()
            if b.mf or b.mt:
                J=esqueleto(q);ex,ey=F.get('escala',(1,1))
                for h,f in(('f',b.mf),('t',b.mt)):
                    if f:P=J['pulso_'+h];c.save();cam.poe(c);c.translate(X,Y);c.scale(-val(b.e,a) if b.esp else val(b.e,a),val(b.e,a));c.translate((q['x']+P[0])*ex,(q['y']+P[1])*ey);getattr(f,'braco',0) and c.rotate(math.degrees(math.atan2(*(P-J['cotovelo_'+h])[::-1]))-90);c.scale(-1 if b.esp else 1,1);f(*((c,Pena(c,5)) if f.__code__.co_argcount==2 else (c,Pena(c,5),a)));c.restore()
        if C.tela:c.save();C.tela(c,a,u);c.restore()
        if C.placa:
            for p in(C.placa if isinstance(C.placa,list) else [C.placa]):
                s_,w0,*r=p;h=t-s.quando(w0,n);y=r[0] if r else 255;tam=r[1] if len(r)>1 else 92;co=r[2] if len(r)>2 else (255,214,74)
                if h>=0:placa(c,s_,y,h,tam,co)
        for k,b,m in s.FA:
            if m==n and k[0]!='z' and b-.03<=t<b+s.V[k]['d']+.1:legenda(c,s.V[k]['P'],t-b,C.leg_y,86,s.V[k]['cor'],s.ap)
        acaba(c);return o.makeImageSnapshot()
    def trilha(s):
        R=som.R;N=int(s.dur*R)+R;o=np.zeros(N);v=np.zeros(N)
        def poe(x,t,g=1.,b=o):i=max(0,int(t*R));x=x[:max(0,N-i)];b[i:i+len(x)]+=g*x
        for k,t,_ in s.FA:poe(s.V[k]['y'],t,1.,v)
        m=som.musica(s.dur+.5,**s.mus);gm=np.ones(len(m));ts=np.arange(len(m))/R
        for i,C in enumerate(s.cenas):
            if C.mudo:gm[(ts>=s.t0[C.nome])&(ts<s.tf[C.nome])]=0 if C.mudo is True else C.mudo
            if i:poe(som.vento(.2),s.t0[C.nome]-.1,.22)
            for q,f,*g in C.sons:poe(f(),s.quando(q,C.nome),g[0] if g else 1.)
        dv=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));m=m*np.convolve(gm,np.ones(2400)/2400,'same')*(1-.45*np.clip(dv[:len(m)]/.10,0,1));poe(m,0,.30)
        y=(o*.62+v*1.55)[:int(s.dur*R)];y[-int(.1*R):]*=np.linspace(1,0,int(.1*R));return np.tanh(y*1.15)
    def resumo(s):print(f'{s.ep}: {s.dur:.2f}s, {len(s.cenas)} cenas',{k:round(v,1) for k,v in s.t0.items()},'SEM USO:' if s.sobra else '',s.sobra or '')
    def comando(s):
        import scipy.io.wavfile as WV;c=sys.argv[1] if len(sys.argv)>1 else 'resumo';s.resumo()
        if s.ens and c in('tudo','som'):sys.exit('faltam as vozes deste episodio; use folha ou ver')
        if c in('ver','folha'):
            if c=='folha':L=[s.t0[C.nome]+(s.tf[C.nome]-s.t0[C.nome])*f for C in s.cenas for f in(.22,.82)]
            else:L=[float(x) if x[0].isdigit() and '+' not in x and x not in s.t0 else s.t0[x.split('+')[0]]+float((x.split('+')+['.5'])[1]) for x in sys.argv[2].split(',')]
            sa=sys.argv[-1];MV=s.movimentos({s.cena(t+1e-4).nome for t in L});nc=min(8 if c=='folha' else 6,len(L));w_,h_=(300,533) if c=='folha' else (432,768)
            with mp.get_context('fork').Pool(4,_ini,(s,MV)) as p:I=p.map(_um,[int(t*FPS) for t in L],1)
            o=skia.Surface(w_*nc,h_*-(-len(L)//nc));k=o.getCanvas()
            for j,b in enumerate(I):k.drawImageRect(skia.Image.MakeFromEncoded(skia.Data(b)),skia.Rect.MakeXYWH(w_*(j%nc),h_*(j//nc),w_,h_),LIN)
            o.makeImageSnapshot().save(sa,skia.kPNG)
        if c in('som','tudo'):os.makedirs(s.q,exist_ok=True);WV.write(s.q+'/som.wav',som.R,(np.clip(s.trilha(),-1,1)*32000).astype(np.int16))
        if c=='tudo':
            import time;t=time.time();[os.remove(f) for f in glob.glob(s.q+'/*.jpg')];MV=s.movimentos();[s.fundo(n) for n in {val(C.fundo or s.f0,0) for C in s.cenas}];N=int(round(s.dur*FPS))
            with mp.get_context('fork').Pool(4,_ini,(s,MV)) as p:n=sum(p.imap_unordered(_grava,range(N),6))
            assert n==N,(n,N);v=f'{s.pasta}/{s.arq}.mp4';subprocess.run(['ffmpeg','-y','-v','error','-framerate',str(FPS),'-i',s.q+'/%04d.jpg','-i',s.q+'/som.wav','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-shortest','-movflags','+faststart',v],check=True);print('pronto',v,f'{os.path.getsize(v)/1e6:.1f} MB em {time.time()-t:.0f}s')
_G=[]
VOZ=[0.]# abertura da boca de quem fala sem ser ator (bicho, objeto)
def _ini(s,MV):_G[:]=[s,MV]
def _mov(n):return _G[0]._seq(n,_G[1])
def _um(i):return bytes(_G[0].quadro(i,_G[1]).encodeToData(skia.kJPEG,92))
def _grava(i):_G[0].quadro(i,_G[1]).save(f'{_G[0].q}/{i:04d}.jpg',skia.kJPEG,95);return 1
# ---------- ajudas para as cenas
def mundo(f,x=0,y=0,g=0,k=1.,sem=3):
    """objeto parado ou animado no mundo: x,y,g,k podem ser funcoes do tempo da cena"""
    def r(c,cam,a,u):cam.poe(c);c.translate(val(x,a),val(y,a));c.rotate(val(g,a));z=val(k,a);c.scale(z,z);f(c,Pena(c,sem)) if f.__code__.co_argcount==2 else f(c,Pena(c,sem),a)
    return r
def po(x,y,t,k=1.,sem=0,n=9):return lambda c,cam,a,u:poeira(c,cam,x,y,(a-t)/.55,k,sem,n)
def queda(y1,t,h=900,d=.22):
    """altura de algo que cai, bate em y1 no instante t e quica"""
    def f(a):
        z=a-t
        if z<-d:return y1-h*3
        if z<0:return y1-h*(z/d)**2
        return y1-26*abs(S(z*16))*math.exp(-z*9)
    return f
def tela_txt(s,x,y,tam=60,co=(255,255,255),t=0,g=0):return lambda c,a,u:a>=t and texto(c,s,x,y,tam,co,g=g,k=salto(a-t))

def segura(**k):
    """mao da frente (t) segurando algo na altura do peito"""
    return {**dict(mao_t=(92,30),ang_t=-55,dedos_t=SEG,cot_t=1,cam_t=1),**k}
def tras(**k):return {**dict(mao_f=(20,60),ang_f=-40,dedos_f=SEG,cot_f=1,cam_f=1),**k}
def fone(**k):return {**dict(mao_t=(96,-26),ang_t=-70,dedos_t=SEG,obj_t=23.,cam_t=1.,cot_t=1.),**k}
def anda(x0,x1,d,t0=0):
    """posicao que vai de x0 a x1 em d segundos"""
    return lambda a:x0+(x1-x0)*min(1,max(0,(a-t0)/d))
def clarao(t,d=.35,co=(255,250,230)):return lambda c,a,u:t<=a<t+d and c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=cor(co,255*(1-(a-t)/d))))
def feixe(k=1.):
    """luz que desce do alto: momento sincero"""
    def f(c,cam,a,u):
        z=min(1,a/.6)*k;c.drawPath(caminho(np.array([(380,-10),(700,-10),(980,1500),(100,1500)],float)),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,40),Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,1500)],[cor((255,236,180),130*z),cor((255,236,180),10*z)])))
    return f

def abertura(*L,y=250,tam=70):
    """a frase que diz do que se trata o video: faixa no alto, uma linha por vez. L=[(texto,instante)...]"""
    def f(c,a,u):
        n=len(L);h=tam*1.34;k=salto(a+.1,.16);c.save();c.translate(W/2,y);c.scale(k,k);p=Pena(c,2);p.forma([(-500,-h*.75),(500,-h*.8),(494,h*(n-.38)),(-496,h*(n-.34))],(255,250,236),7,suave=False)
        for i,(s,t) in enumerate(L):
            if a>=t:rotulo(c,s,0,i*h,tam*(1+.14*max(0,1-(a-t)/.12)),(34,24,30) if i%2==0 else (196,40,46))
        c.restore()
    return f
def murro(x,z,pe,z2,pe2,t,x2=None,d=.09):
    """camera parada que da um zoom seco no instante t"""
    def f(a):
        w=min(1,max(0,(a-t)/d));w=w*w*(3-2*w);e=1+.012*a;x2_=x if x2 is None else x2;return(x+(x2_-x)*w,(z+(z2-z)*w)*e,pe+(pe2-pe)*w)
    return f
from objetos import rotulo

def conversa(P,linhas,tras=(),frente=(),meio=(0,1.72,1490),perto=2.5):
    """monta as cenas de um dialogo. P: letra -> dict(n=nome,x=,y=,esp=,m=movimento quieto,k={controles quietos})
    linhas: (nome da cena, falas, plano, {letra:movimento ou (movimento,{controles})}, {opcoes da Cena; +tras,+frente})
    plano: 'D' todos; letra maiuscula = rosto de alguem; letra+'!' = zoom seco na ultima palavra; ou a camera pronta"""
    R=[]
    for i,(nome,falas,plano,mv,*op) in enumerate(linhas):
        op=dict(op[0]) if op else {};falas=falas.split() if isinstance(falas,str) else falas;so=op.pop('com',None)
        if isinstance(plano,str) and plano[0]!='D':
            L=P[plano[0].lower()];so=plano[0].lower() if so is None else so;z=(perto+.12*(i%3-1))*L.get('z',1);pe=960+(L.get('alt',375))*z+L.get('y',0)*0;x=L['x']+(8 if not L.get('esp') else -8)
            pe=L.get('pe',lambda z:1040+z*342)(z)
            cam=murro(x,z,pe,z*1.32,L.get('pe',lambda z:1040+z*342)(z*1.32),op.pop('t',.6)) if plano[1:]=='!' else ((x,z,pe),(x,z*1.08,L.get('pe',lambda z:1040+z*342)(z*1.08)))
        elif isinstance(plano,str):cam=(meio,(meio[0],meio[1]*1.06,meio[2]+36))
        else:cam=plano
        at=list(tras)+list(op.pop('tras',()))
        for l,q in P.items():
            if (so is not None and l not in so and not q.get('fixo')) or l in op.get('sem',''):continue
            m=mv.get(l,q.get('m','parado'));m,k=(m,{}) if not isinstance(m,tuple) else m
            if l in mv and mv[l] is None:continue
            if q.get('n'):at.append(A(q['n'],m,op.get('x_'+l,q['x']),q.get('y',0),q.get('e',1.),q.get('esp',False),**{**(q.get('k',{}) if l not in mv or q.get('sempre') else {}),**k}));at+=q.get('na_frente',())
            else:at.append(q['d'])
        at+=list(frente)+list(op.pop('frente',()));[op.pop(z,None) for z in ['sem']+['x_'+l for l in P]]
        R.append(Cena(nome,falas,at,cam,**op))
    return R
