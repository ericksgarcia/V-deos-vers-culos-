"""Som dos episodios: corta e trata as vozes, cria efeitos e musica por sintese (sem nada de terceiros) e mixa."""
import numpy as np,subprocess
R=48000;_r=np.random.default_rng(3)
def T(d):return np.arange(int(d*R))/R
def env(n,a=.004,d=.2):t=np.arange(n)/R;return np.minimum(1,t/a)*np.exp(-t/d)
def filtra(x,lo=None,hi=None):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);g=np.ones_like(f)
    if lo:g*=1/(1+(lo/np.maximum(f,1))**4)
    if hi:g*=1/(1+(f/hi)**4)
    return np.fft.irfft(F*g,len(x))
def ruido(d):return _r.normal(0,1,int(d*R))
def tom(f,d,dec=.2,harm=(1,)):
    t=T(d);ph=2*np.pi*np.cumsum(np.broadcast_to(f if not callable(f) else f(t),t.shape))/R;return sum(a*np.sin(ph*(i+1)) for i,a in enumerate(harm))*env(len(t),.003,dec)
def tique():return .8*tom(lambda t:1900-900*t,.09,.018,(1,.4,.3))+.3*filtra(ruido(.09),2000)*env(int(.09*R),.001,.01)
def baque(g=1.):return g*(1.1*tom(lambda t:45+95*np.exp(-t*18),.9,.22)+.5*filtra(ruido(.9),None,420)*env(int(.9*R),.002,.12))
def passo_():return .7*baque(.7)[:int(.4*R)]
def metal(f=520,d=1.):return sum(a*tom(f*k,d,dc) for k,a,dc in((1,.3,.35),(2.76,.3,.25),(5.4,.22,.14),(8.9,.14,.08)))+.35*filtra(ruido(d),1800)*env(int(d*R),.001,.03)
def vento(d=.35,a=400,b=2600):
    x=ruido(d);n=len(x);w=np.sin(np.pi*np.linspace(0,1,n))**1.6;u=np.linspace(0,1,n);return .5*w*(filtra(x,a,b)*(1-u)+filtra(x,a*2.4,b*2.4)*u)
def mola(d=.6):return .5*tom(lambda t:190+130*np.sin(2*np.pi*(9-6*t)*t)+120*t,d,.22,(1,.5,.25))
def estalo():return .5*tom(lambda t:520+900*t*8,.08,.03)
def grilo(d=1.):t=T(d);return .10*np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*26*t)>.1)*((t%.55)<.26)
def susto_():return .5*sum(tom(f,1.1,.4,(1,.6,.4,.25)) for f in(220,311,466,622))
def tremor(d):x=filtra(ruido(d),None,120);return 1.6*x/np.abs(x).max()*np.sin(np.pi*np.linspace(0,1,len(x)))**.5
def piu(d=.5):return .16*tom(lambda t:2500+700*np.sin(2*np.pi*11*t),d,.3)
def dig():return .22*(tom(1209,.09,.2)+tom(697,.09,.2))
def beliscada(f,d=.4):# pizzicato
    return tom(f,d,.11,(1,.55,.3,.16,.08))+.05*filtra(ruido(d),900,4000)*env(int(d*R),.001,.012)
MUS=dict(# acordes (baixo, triade) e melodia de 32 notas
 marcha=([(45,(57,60,64)),(45,(57,60,64)),(40,(56,59,64)),(45,(57,60,64)),(41,(57,60,65)),(45,(57,60,64)),(40,(56,59,62)),(45,(57,60,64))],[76,None,72,71,69,None,72,None,71,68,64,None,69,None,None,None,77,None,76,74,72,None,71,69,68,None,71,None,69,None,64,None]),
 alegre=([(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69)),(48,(60,64,67)),(43,(59,62,67)),(41,(60,65,69)),(43,(59,62,65))],[72,None,76,79,None,76,74,None,72,None,76,81,79,None,None,None,77,None,76,74,72,None,71,72,74,None,71,None,67,None,None,None]),
 deserto=([(45,(57,61,64)),(45,(57,61,64)),(46,(58,62,65)),(45,(57,61,64)),(46,(58,62,65)),(43,(58,62,67)),(46,(58,62,65)),(45,(57,61,64))],[69,70,73,None,74,73,70,None,69,None,70,73,70,69,None,None,76,77,76,None,74,73,74,None,73,70,69,None,69,None,None,None]),
 malandra=([(43,(58,62,65)),(48,(58,63,67)),(43,(58,62,65)),(43,(58,62,65)),(48,(60,63,67)),(43,(58,62,65)),(50,(57,60,66)),(43,(58,62,67))],[None,74,77,74,None,72,70,None,67,None,None,70,72,70,67,None,None,75,79,75,None,74,72,None,74,None,69,None,67,None,None,None]))
def musica(d,bpm=118,estilo='marcha',tom_=0):
    """fundo leve de pizzicato com tuba e estalos"""
    o=np.zeros(int((d+2)*R));b=60/bpm;N=lambda m:440*2**((m+tom_-69)/12);C,M=MUS[estilo]
    def poe(x,t,g):
        i=int(t*R)
        if i<len(o):x=x[:len(o)-i];o[i:i+len(x)]+=g*x
    k=0
    while k*b*2<d+1:
        bx,ac=C[k%8];t=k*b*2;poe(tom(N(bx-12 if bx>43 else bx),.45,.17,(1,.6,.35,.15)),t,.42);poe(tom(N(bx-5),.45,.15,(1,.6,.35,.15)),t+b,.34)
        for z in(.5,1.5):[poe(beliscada(N(m)),t+z*b,.11) for m in ac];poe(filtra(ruido(.05),5000)*env(int(.05*R),.001,.012),t+z*b,.10)
        for j in range(4):
            m=M[(k*4+j)%32]
            if m:poe(beliscada(N(m),.5),t+j*b/2,.24)
        k+=1
    return o[:int(d*R)]
# ---- mais efeitos
def agua(d=1.2,a=300,b=2200):x=filtra(ruido(d),a,b);n=len(x);return .45*x/np.abs(x).max()*np.minimum(1,np.arange(n)/(.05*R))*np.exp(-np.arange(n)/R/(d*.45))
def ondas(d=2.):x=filtra(ruido(d),200,1400);t=T(d);return .22*x/np.abs(x).max()*(.55+.45*np.sin(2*np.pi*.45*t[:len(x)]))
def sapo(d=.28):t=T(d);return .5*np.sin(2*np.pi*165*t+3*np.sin(2*np.pi*33*t))*(np.sin(2*np.pi*36*t)>-.2)*env(len(t),.01,.14)
def tesoura():return .35*filtra(ruido(.09),3200)*env(int(.09*R),.002,.03)+np.pad(.25*tom(3900,.05,.015),(0,int(.09*R)-int(.05*R)))
def tesouras(n=4,v=.17):o=np.zeros(int((n*v+.2)*R));[o.__setitem__(slice(int(i*v*R),int(i*v*R)+len(z)),o[int(i*v*R):int(i*v*R)+len(z)]+z) for i in range(n) for z in[tesoura()]];return o
def madeira(d=.5):x=filtra(ruido(d),180,2600)*env(int(d*R),.001,.05);return .9*x+.6*tom(150,d,.08,(1,.6,.4))+np.roll(x,int(.06*R))*.5
def roer(d=1.):t=T(d);return .28*filtra(ruido(d),1500,5000)*(np.sin(2*np.pi*13*t)>.35)
def bica(n=6,v=.09):o=np.zeros(int((n*v+.15)*R));[o.__setitem__(slice(int(i*v*R),int(i*v*R)+int(.08*R)),.7*tom(820,.08,.02,(1,.5,.3))) for i in range(n)];return o
def erro():return .28*np.r_[tom(330,.16,.3,(1,0,.4,0,.25)),tom(247,.34,.3,(1,0,.4,0,.25))]
def plim():return .3*np.r_[tom(1046,.1,.2,(1,.3)),tom(1568,.5,.25,(1,.3))]
def brilho():return sum(np.pad(.12*tom(f,.6,.2,(1,.4)),(int(i*.07*R),int((5-i)*.07*R))) for i,f in enumerate((1318,1568,1976,2349,2637)))
def enxame(d=1.5):t=T(d);return .16*sum(np.sign(np.sin(2*np.pi*f*t+np.sin(2*np.pi*7*t))) for f in(178,193,211))*np.sin(np.pi*np.linspace(0,1,len(t)))**.5
def cobra(d=.7):return .3*filtra(ruido(d),4200)*np.sin(np.pi*np.linspace(0,1,int(d*R)))
def triste():return .3*np.concatenate([tom(f,.28 if i<3 else .8,.4,(1,.5,.35,.2)) for i,f in enumerate((311,293,277,261))])
def tambor():return .8*tom(lambda t:90+60*np.exp(-t*30),.5,.16)
def raspa(d=.3):return .3*filtra(ruido(d),900,3600)*np.sin(np.pi*np.linspace(0,1,int(d*R)))
def ff(x,f,r0=R):
    p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(r0),'-ac','1','-i','-','-af',f,'-ar',str(R),'-ac','1','-f','f32le','-'],input=np.asarray(x,np.float32).tobytes(),capture_output=True,check=True);return np.frombuffer(p.stdout,np.float32).astype(float)
def le(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(R),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def fala(x,partes,vel=1.,semi=0.,extra=''):
    """junta os trechos bons, muda ritmo e altura; devolve som e a funcao tempo original -> tempo novo"""
    P=[];n=int(.012*R)
    for a,b in partes:y=x[int(a*R):int(b*R)].copy();w=np.linspace(0,1,n);y[:n]*=w;y[-n:]*=w[::-1];P.append(y)
    y=np.concatenate(P);k=2**(semi/12);y=ff(y,f'asetrate={int(R*k)},aresample={R},atempo={vel/k:.5f}'+(','+extra if extra else ''));m=np.sqrt(np.mean(y[np.abs(y)>.02]**2)+1e-9);y=y*.16/m
    def t(s):
        o=0.
        for a,b in partes:
            if s<=b:return (o+max(0,s-a))/vel
            o+=b-a
        return o/vel
    return np.tanh(y*1.1)/1.1,t
def partes(x,a,b,pausa=.16):
    """tira os silencios longos de dentro de uma fala: devolve os trechos com som"""
    y=x[int(a*R):int(b*R)];h=R//100;e=np.sqrt(np.convolve(y**2,np.ones(h*2)/(h*2),'same'))[::h];lim=max(.004,np.percentile(e,92)*.05);v=e>lim;o=[];i=0
    if not v.any():return[(a,b)]
    L=[]
    while i<len(v):
        if v[i]:
            j=i
            while j<len(v) and v[j]:j+=1
            L.append([i,j]);i=j
        else:i+=1
    M=[L[0]]
    for z in L[1:]:
        if z[0]-M[-1][1]<pausa*100+4:M[-1][1]=z[1]
        else:M.append(z)
    M=[z for z in M if z[1]-z[0]>4] or M;n=len(M);return[(a+max(0,z[0]*.01-(.03 if i==0 else pausa/2)),a+min(b-a,z[1]*.01+(.05 if i==n-1 else pausa/2))) for i,z in enumerate(M)]
def boca(y,fps=30):
    """abertura e largura da boca, quadro a quadro, a partir do som"""
    n=R//fps;o=[]
    for i in range(0,len(y)+n,n):
        s=y[max(0,i-n//2):i+n]
        if len(s)<200:o.append((0,1.));continue
        F=np.abs(np.fft.rfft(s*np.hanning(len(s))));f=np.fft.rfftfreq(len(s),1/R);z=(F*f)[f<5000].sum()/(F[f<5000].sum()+1e-6);o.append((np.sqrt(np.mean(s**2)),np.clip(.62+(z-500)/1500*.6,.62,1.18)))
    o=np.array(o);o[:,0]=np.clip(o[:,0]/(np.percentile(o[:,0],88)+1e-6)*.8,0,1);o[o[:,0]<.12,0]=0;return o

def galo():
    """canto de galo: quatro notas rasgadas"""
    o=[]
    for f0,f1,d in((520,700,.13),(700,820,.12),(760,1050,.2),(1050,560,.62)):t=T(d);f=f0+(f1-f0)*t/d;ph=2*np.pi*np.cumsum(f)/R;o.append((np.sin(ph)+.6*np.sin(2*ph)+.45*np.sin(3*ph)+.3*np.sin(4*ph))*np.sin(np.pi*np.clip(t/d,0,1))**.4*(1+.25*np.sin(2*np.pi*38*t)))
    return .22*np.concatenate(o)
