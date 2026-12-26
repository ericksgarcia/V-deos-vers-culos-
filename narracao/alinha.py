"""Acha cada fala e cada palavra dentro da gravacao de uma voz, sem corte manual.
uso: python narracao/alinha.py producao/lote-01 [voz ...]   -> grava falas-<voz>.json
Transcreve no proprio computador (faster-whisper) e casa com o texto que ja sabemos."""
import json,re,subprocess,sys,unicodedata
from difflib import SequenceMatcher
import numpy as np
from faster_whisper import WhisperModel
P=sys.argv[1];D=json.load(open(P+'/vozes.json',encoding='utf8'))['vozes'];R=16000
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
for n in sys.argv[2:] or D:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{P}/bruto-{n}.wav','-ar',str(R),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    F=D[n]['falas'];W=[(i,w) for i,(k,t,_) in enumerate(F) for w in re.sub(r'<[^>]+>','',t).split() if nz(w)]
    H=[(nz(w.word),w.start,w.end) for s in m.transcribe(x,language='pt',word_timestamps=True,condition_on_previous_text=False,initial_prompt=' '.join(w for _,w in W)[:600])[0] for w in s.words if nz(w.word)]
    # programacao dinamica: casa palavra com palavra, aceitando erro de escuta
    A=[nz(w) for _,w in W];a,b=len(A),len(H);C=np.zeros((a+1,b+1));C[:,0]=np.arange(a+1);C[0]=np.arange(b+1);sim=lambda u,v:0. if u==v else 1.6*(1-SequenceMatcher(None,u,v).ratio())
    for i in range(1,a+1):
        for j in range(1,b+1):C[i,j]=min(C[i-1,j-1]+sim(A[i-1],H[j-1][0]),C[i-1,j]+1,C[i,j-1]+1)
    T=[None]*a;i,j=a,b
    while i and j:
        if abs(C[i,j]-C[i-1,j-1]-sim(A[i-1],H[j-1][0]))<1e-9:
            if sim(A[i-1],H[j-1][0])<1.2:T[i-1]=H[j-1][1:]
            i-=1;j-=1
        elif abs(C[i,j]-C[i-1,j]-1)<1e-9:i-=1
        else:j-=1
    # som: energia a cada 10 ms, para aparar o comeco e o fim de cada fala
    e=np.sqrt(np.convolve(x**2,np.ones(320)/320,'same'))[::160];lim=max(.006,np.percentile(e,95)*.05);O={};ruim=[]
    G=[[T[j] for j,(q,_) in enumerate(W) if q==i] for i in range(len(F))];ini=[min((t[0] for t in g if t),default=None) for g in G];fim=[max((t[1] for t in g if t),default=None) for g in G]
    for i,(k,t,_) in enumerate(F):
        ws=[w for q,w in W if q==i];g=G[i];ok=sum(z is not None for z in g)/len(g)
        if ini[i] is None:ruim.append(k);continue
        p=next((fim[q] for q in range(i-1,-1,-1) if fim[q]),0);s=next((ini[q] for q in range(i+1,len(F)) if ini[q]),len(x)/R)
        # estica ate o silencio dos dois lados, sem invadir as vizinhas
        A0=int(ini[i]*100);B0=min(len(e)-1,int(fim[i]*100));la=int((p+(ini[i]-p)*.4)*100) if i else 0;lb=int((fim[i]+(s-fim[i])*.6)*100) if i<len(F)-1 else len(e)-1
        def borda(z,l,d):
            q=0;u=z
            while (u-l)*d<0:
                u+=d;q=q+1 if e[min(len(e)-1,max(0,u))]<lim else 0
                if q>12:return u-d*9
            return u
        a0,b0=borda(A0,la,-1)/100,borda(B0,lb,1)/100
        # palavras sem tempo ganham um lugar entre as vizinhas
        y=[z[0] if z else np.nan for z in g];q=np.arange(len(y));v=~np.isnan(y);y=np.interp(q,np.r_[-1,q[v],len(y)],np.r_[a0,np.array(y)[v],b0])
        O[k]=dict(ini=round(max(0,a0-.03),3),fim=round(min(len(x)/R,b0+.05),3),palavras=[[w,round(float(z),3)] for w,z in zip(ws,y)],certeza=round(ok,2))
        if ok<.6:ruim.append(k)
    json.dump(O,open(f'{P}/falas-{n}.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(n,f'{len(O)}/{len(F)} falas',f'{len(x)/R:.1f}s','conferir:',ruim)
    for k in ruim:print('  ',k,O.get(k),[h for h in H if O.get(k) and O[k]['ini']-.5<h[1]<O[k]['fim']+.5])
