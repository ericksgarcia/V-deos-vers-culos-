import numpy as np,glob
from skimage.measure import marching_cubes
for fn in sorted(glob.glob('g_*.bin')):
    r=np.fromfile(fn,np.float32,7);n=r[:3].astype(int);N=int(n.prod())
    d=np.fromfile(fn,np.float32,N,offset=28).reshape(n);d=np.where(np.isfinite(d)&(abs(d)<5),d,.05);m=np.fromfile(fn,np.uint8,N,offset=28+4*N).reshape(n)
    try:v,f,_,_=marching_cubes(np.pad(d,1,constant_values=.02),0)
    except Exception as e: print(fn,e);continue
    v-=1;i=np.clip(np.round(v).astype(int),0,n-1);mt=m[i[:,0],i[:,1],i[:,2]]
    np.savez(fn[2:-4]+'.npz',v=(v*r[6]+r[3:6]).astype(np.float32),f=f.astype(np.int32),m=mt);print(fn,len(v),np.unique(mt))
