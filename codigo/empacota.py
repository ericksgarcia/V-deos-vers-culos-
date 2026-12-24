import numpy as np,os,json,shutil
C=np.array([[245,240,226],[236,224,204],[52,43,38],[8,6,5],[240,222,184],[158,66,26],[222,158,52],[214,150,104],[140,86,44],[96,58,32],[44,24,12],[112,62,28],[218,158,148],[30,22,20]],float)
shutil.rmtree('personagens',ignore_errors=True)
T=np.dtype([('p','<f4',3),('n','<f4',3),('c','u1',3)]);man=[]
def grava(ch,nm,r,k):
    os.makedirs(f'personagens/{ch}',exist_ok=True);r=r[::k];a=np.zeros(len(r),T);a['p']=r[:,:3];a['n']=r[:,3:6];a['c']=C[r[:,7].astype(int)]*(.35+.65*np.clip(r[:,6:7],0,1))
    with open(f'personagens/{ch}/{nm}.ply','wb') as f:
        f.write(('ply\nformat binary_little_endian 1.0\nelement vertex %d\n'%len(a)+''.join('property float %s\n'%x for x in('x','y','z','nx','ny','nz'))+''.join('property uchar %s\n'%x for x in('red','green','blue'))+'end_header\n').encode());f.write(a.tobytes())
    man.append(dict(personagem=ch,parte=nm,pontos=len(a),arquivo=f'{ch}/{nm}.ply'))
m=np.memmap('m.bin',np.float32,'r').reshape(-1,9)
fim=0
for l in open('ovelha_partes.txt'):
    n,a,b=l.split();a,b=int(a),int(b);grava('carneiro',n,m[a:b],20 if n=='corpo_la' else 4);fim=b
pa=np.array(m[fim:]);nomes=[]
for l in open('pastor_partes.txt'):
    n,a,b=l.split();grava('pastor',n,pa[int(a):int(b)],8)
json.dump(man,open('personagens/partes.json','w'),indent=1,ensure_ascii=False)
