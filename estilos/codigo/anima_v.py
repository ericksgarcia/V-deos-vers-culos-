import sys
from comum import *
D=np.load('vit.npz');lab,C,lum,a,rel,vin,first,dist,mx,my=[D[k] for k in('lab','C','lum','a','rel','vin','first','dist','mx','my')];cx,cy=575.,880.;FPS=30;DUR=8.
r=np.random.default_rng(1);N=len(C);S_=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1));ov=(first>110);ps=(first>100)&(first<110);ag=first==4
T0=1.7+dist/560+r.random(N)*.35;T0[ps]=2.05+(1450-my[ps])/1050*1.0+r.random(ps.sum())*.25;T0[ov]=2.3+(mx[ov]-560)/520*.7+r.random(ov.sum())*.2;T0[ag]=2.5+(my[ag]-1455)/330+r.random(ag.sum())*.4
noite=np.array([.10,.20,.52]);cz=C@np.array([.3,.55,.15]);fr=r.random(N)*6.28;A=a[...,None];ANG=np.arctan2(YY-cy,XX-cx);DS=np.hypot(XX-cx,YY-cy)
P=r.random((90,5))
def quadro(t):
    q=S_((t-T0)/.38);pul=np.exp(-np.clip(t-T0-.12,0,9)/.28)*(t>T0);lua=.055+.02*np.sin(t*1.3+fr);n=(cz[:,None]*noite+.012*noite)*lua[:,None]*2.2;n[ov]=(cz[ov,None]*np.array([.42,.58,1.]))*(.20+.02*np.sin(t*2))
    I=q*(1+1.1*pul)*(1+.07*np.sin(t*1.7+fr));I[ag]*=1+.30*np.sin(t*2.4+fr[ag]*3)*q[ag];c=(n*(1-q)[:,None]+C*I[:,None]).astype(np.float32)
    g=S_((t-1.7)/1.8);im=c[lab]*lum[...,None]*(1-.42*S_((t-2)/.6)*np.exp(-((YY-330)/150)**4))[...,None];ray=(.5+.5*np.sin(ANG*9+t*.25))*(.5+.5*np.sin(ANG*17-t*.33+1));ray=ray**1.5*np.exp(-DS/640)*g*.42
    b=brilho(im*(1-A),((8,.30),(30,.26),(110,.32)),.62);o=b*(1-A*.93)+(np.array([.012,.011,.013])+rel[...,None]*np.array([.10,.085,.07])*(.25+.75*g))*A
    o=o+ray[...,None]*np.array([1,.66,.28])*.55;p_=np.zeros((H,W,3),np.float32)
    for u,v,s,k,f in P:
        y=(1750-(v*1700+t*(25+45*s)))%1750;x=u*W+18*np.sin(t*.8+f*6.28);cv2.circle(p_,(int(x*16),int(y*16)),int((1+2.2*s)*16),(1*k*g,.72*k*g,.35*k*g),-1,cv2.LINE_AA,4)
    o=o+cv2.GaussianBlur(p_,(0,0),1.3)*(.5+.5*np.sin(t*2+1));o=(o*vin[...,None]).astype(np.float32)
    z=1.055-.055*S_(t/DUR);M=np.float32([[z,0,(1-z)*cx+0],[0,z,(1-z)*1120]]);i=cv2.warpAffine(srgb(o),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if t<1.75:
        i=texto(i,['Está com medo','do que vem aí?'],{'medo'},t if t<1.45 else 9,-.4,.13,250,104) if t<1.5 else i
    return texto(i,['porque tu','estás comigo;'],{},t,2.15,.34,215,122)
if __name__=='__main__':
    if sys.argv[1]=='q':
        for t in map(float,sys.argv[2:]):cv2.imwrite(f'../estilos/v_{t}.png',quadro(t))
    else:
        cv2.setNumThreads(1);k=int(sys.argv[1])
        for j in range(k,int(FPS*DUR),4):cv2.imwrite(f'q/v_{j:03d}.jpg',quadro(j/FPS),[1,96])
