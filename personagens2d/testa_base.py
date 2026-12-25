"""Garante a base: roda todos os movimentos quadro a quadro e acusa braco impossivel, salto, pe no chao errado ou pano invalido.
uso: testa_base.py parte total"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from movimentos import *
a,n=int(sys.argv[1]),int(sys.argv[2]);k=-(-len(LISTA)//n);L=[(x,f,min(d,1.7)) for x,f,d in LISTA[max(0,a*k-1):(a+1)*k]];Q,N=sequencia(L);J=[esqueleto(q) for q in Q];R={}
def ac(m,t,v):R[(m,t)]=max(R.get((m,t),0),round(float(v),1))
for i,(q,j) in enumerate(zip(Q,J)):
    m=N[i]
    for l in 'ft':
        O,C,P=j['ombro_'+l],j['cotovelo_'+l],j['pulso_'+l];z=j['zr_'+l];c=np.array([*(O-C),-j['zc_'+l]]);d=np.array([*(P-C),j['zp_'+l]-j['zc_'+l]]);g=math.degrees(math.acos(np.clip(c@d/np.linalg.norm(c)/np.linalg.norm(d),-1,1)))
        if g<22:ac(m,'cotovelo fechado demais '+l,22-g)
        e_=np.linalg.norm(j['alvo_'+l]-P)
        if e_>14 and i>36 and N[i-36]==m:# depois de 0,6 s; na troca rapida a mao ainda esta a caminho
            ac(m,'mao nao alcanca o alvo '+l,e_)
        if q['pe_'+l][1]>2:ac(m,'pe abaixo do chao '+l,q['pe_'+l][1])
        w=(j['mang_'+l]-math.degrees(math.atan2(P[1]-C[1],P[0]-C[0]))+180)%360-180
        if abs(w)>86 and np.linalg.norm(P-C)>24:ac(m,'punho torcido '+l,abs(w))
    if not all(np.isfinite(q['sim'][x]).all() for x in('capa','capa_c','f1','b2')):ac(m,'pano invalido',1)
    if abs(q['rot'])<30 and q['sim']['capa'][:,-1,0].max()>j['quadril'][0]+20 and q['sim']['capa'][:,-1,0].max()>j['T']([(-20,40)])[0][0]+12:ac(m,'manto na frente do corpo',q['sim']['capa'][:,-1,0].max()-j['quadril'][0])
    if i>1 and j['lado']==J[i-1]['lado']:
        for x in('cabeca','pulso_f','pulso_t','cotovelo_f','cotovelo_t','joelho_f','joelho_t'):
            s=np.linalg.norm(J[i][x]-2*J[i-1][x]+J[i-2][x])
            if s>16:ac(m,'salto '+x,s)
for (m,t),v in R.items():print(f'{m:24s} {t:34s} {v}')
print('parte',a,'conferidos',len(Q),'quadros;',len(R),'avisos')
