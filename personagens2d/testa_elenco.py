"""Todo o elenco em 12 angulos com movimentos variados + simetria do rosto de frente (deformacao). uso: testa_elenco.py parte total"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from elenco import *
a,n=int(sys.argv[1]),int(sys.argv[2]);er=0;m=0;pior=[]
for i,(nome,F) in enumerate(ELENCO.items()):
    if i%n!=a:continue
    for k in range(12):
        _,f,d=LISTA[(i*7+k*5)%len(LISTA)];q=dict(f(d*((k%4)+.5)/4));q.setdefault('vel',0.);q['volta']=k*30.
        if k%3==0:q['obj_t']=float(10+(i+k)%13)
        s=skia.Surface(700,560);c=s.getCanvas();c.translate(350,420);c.scale(.4,.4);m+=1
        try:
            desenhar(c,q,F,1);A=s.toarray()[...,3]>0;v=A.mean()
            if not .008<v<.62 or A[0].any() and not F.get('aureola'):er+=1;print(nome,k*30,'area',round(float(v),2))
        except Exception as x:er+=1;print('ERRO',nome,k*30,repr(x)[:140])
    # de frente, sem acessorio: contorno da cabeca contra o proprio espelho
    B={k:v for k,v in F.items() if k not in('asas','aureola','chapeu','escala','crista')};s=skia.Surface(500,700);c=s.getCanvas();c.translate(250,560);q=segura('Jó',1.,0.);q['giro']=0.;q['cab']=0.;desenhar(c,q,B,1);J=esqueleto(assenta(q));y0=int(560+J['cabeca'][1]+q['y']);A=s.toarray()[max(0,y0-235):y0-25,:,3]>90
    e=[]
    for L in A:
        x=np.flatnonzero(L)
        if len(x)>20:e.append((x[0]+x[-1])/2)
    x0=np.median(e);d=max(min((A[:,int(x0*2+j)-np.arange(500).clip(int(x0*2+j)-499,int(x0*2+j))]&A).sum()/A.sum(),1) for j in range(-6,7));pior.append((round(float(d),3),nome))
pior.sort();print('parte',a,':',m,'desenhos,',er,'falhas; simetria minima',pior[:4])
