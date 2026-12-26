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
def musica(d,bpm=118):
    """marchinha de pizzicato em la menor, com tuba e estalos"""
    o=np.zeros(int((d+2)*R));b=60/bpm;N=lambda m:440*2**((m-69)/12);C=[(45,(57,60,64)),(45,(57,60,64)),(40,(56,59,64)),(45,(57,60,64)),(41,(57,60,65)),(45,(57,60,64)),(40,(56,59,62)),(45,(57,60,64))]
    M=[76,None,72,71,69,None,72,None,71,68,64,None,69,None,None,None,77,None,76,74,72,None,71,69,68,None,71,None,69,None,64,None]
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
def boca(y,fps=30):
    """abertura e largura da boca, quadro a quadro, a partir do som"""
    n=R//fps;o=[]
    for i in range(0,len(y)+n,n):
        s=y[max(0,i-n//2):i+n]
        if len(s)<200:o.append((0,1.));continue
        F=np.abs(np.fft.rfft(s*np.hanning(len(s))));f=np.fft.rfftfreq(len(s),1/R);z=(F*f)[f<5000].sum()/(F[f<5000].sum()+1e-6);o.append((np.sqrt(np.mean(s**2)),np.clip(.62+(z-500)/1500*.6,.62,1.18)))
    o=np.array(o);o[:,0]=np.clip(o[:,0]/(np.percentile(o[:,0],88)+1e-6)*.8,0,1);o[o[:,0]<.12,0]=0;return o
