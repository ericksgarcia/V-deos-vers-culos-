import numpy as np,scipy.signal as g,scipy.io.wavfile as w
sr=44100;T=17;N=sr*T;r=np.random.default_rng(3);t=np.arange(N)/sr;o=np.zeros((N,2))
f=lambda m:440*2**((m-69)/12)
def add(x,s,p=0,a=1):
    i=(int(s*sr)+np.arange(len(x)))%N   # volta ao inicio: laço sem emenda
    np.add.at(o[:,0],i,x*a*np.cos((p+1)*np.pi/4));np.add.at(o[:,1],i,x*a*np.sin((p+1)*np.pi/4))
def pad(m,s,d,a,br):
    n=int((d+1.6)*sr);u=np.arange(n)/sr
    for dt,p in((-.05,-.7),(.04,.7),(0,0)):
        x=sum(np.sin(2*np.pi*f(m+dt)*k*u+r.random()*6.3+.15*np.sin(2*np.pi*4.7*u+k))*np.exp(-(k-1)/br)/k for k in range(1,9))
        e=np.clip(u/1.2,0,1)*np.clip((d+1.6-u)/1.6,0,1);add(x*e**1.5,s-.4,p,a)
def bell(m,s,a,p):
    u=np.arange(int(2.6*sr))/sr;add((np.sin(2*np.pi*f(m)*u)*np.exp(-u*2.2)+.35*np.sin(2*np.pi*f(m)*2.0*u)*np.exp(-u*4)+.12*np.sin(2*np.pi*f(m)*5.4*u)*np.exp(-u*14))*np.clip(u/.004,0,1),s,p,a)
# Si menor (medo) -> Re maior (presenca)
for ch,s,d,a,b in(((35,47,54,62),0,2.6,.05,1.6),((31,43,50,59,62),2.6,4,.055,1.5),((33,45,52,57,64),6.6,2.7,.055,2.2),((26,38,45,54,57,62,66,69),9.4,2.3,.062,3.2),((31,43,50,59,62,66,71),11.7,1.9,.055,2.8),((33,45,52,57,62,64),13.6,1.1,.05,2.5),((26,38,45,54,57,62),14.7,2.0,.05,2)):
    for m in ch:pad(m,s,d,a,b)
for i,(s,m) in enumerate([(0,66),(.25,69),(.49,71),(.73,69),(.97,66)]+[(2.7+.29*k,m) for k,m in enumerate([62,66,67,66,62,59,62,59,55,54])]+[(6.65+.36*k,m) for k,m in enumerate([64,69,73,76])]+[(8.65,69),(9.07,73),(9.49,74),(9.91,81)]+[(11.35+.28*k,m) for k,m in enumerate([71,74,78,76,74,71,74,76,81])]+[(14.7,78),(14.85,81),(15.0,86)]):
    bell(m,s,.10,(-.5,.5)[i%2])
def hit(s,a):
    u=np.arange(int(2.4*sr))/sr;add(np.sin(2*np.pi*(40*u+9*(1-np.exp(-u*9))))*np.exp(-u*2.4)*np.clip(u/.003,0,1),s,0,a)
hit(0.0,.35);hit(2.65,.28);hit(9.5,.75)
u=np.arange(int(1.5*sr))/sr;x=r.normal(size=len(u));x=g.sosfilt(g.butter(2,[700,6000],'band',fs=sr,output='sos'),x);add(x*(u/1.5)**3,8.0,0,.16)
u=np.arange(int(3*sr))/sr;x=r.normal(size=len(u));x=g.sosfilt(g.butter(2,3500,'high',fs=sr,output='sos'),x);add(x*np.exp(-u*1.8),9.5,0,.05)
u=np.arange(int(2.6*sr))/sr;x=r.normal(size=len(u));x=g.sosfilt(g.butter(2,[250,2200],'band',fs=sr,output='sos'),x);add(x*np.sin(np.pi*u/2.6)**3,14.5,0,.10)
# reverb circular
ir=r.normal(size=(N,2))*np.exp(-t*2.3)[:,None];ir[t>4]=0;ir=g.sosfilt(g.butter(1,3800,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
y=o+.55*np.fft.irfft(np.fft.rfft(o,axis=0)*np.fft.rfft(ir,axis=0),N,axis=0)
y=np.tanh(y/np.percentile(np.abs(y),99.7)*.8)*.9;print(np.abs(y).max(),[round(float(np.sqrt((y[i*sr:(i+1)*sr]**2).mean())),2) for i in range(T)])
w.write('a.wav',sr,(y*32767).astype(np.int16))
