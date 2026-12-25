"""teste da cena 2.5D: Jesus vem andando com a luz, passa pelo perfil, vira e para. uso: mostra.py parte total pasta [passo]"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cena import *
a,n,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];so=[int(k) for k in sys.argv[4].split(',')] if len(sys.argv)>4 else None;fps=30;D={k:f for k,f,d in LISTA};T=10.
def j1(t):q=dict(D['levar a luz'](t));q['volta']=90-55*e(t,2.6,4.4);return q
def j2(t):# para, vira de frente e ergue a luz
    q=chaves(t,[(0,pose(obj_t=1,mao_t=(100,58),ang_t=-6,dedos_t=MAOS['segurar'],fl=1.)),(1.2,pose(obj_t=1,mao_t=(112,2),ang_t=-30,dedos_t=MAOS['segurar'],sorriso=.9,cab=-2,fl=1.)),(9,pose(obj_t=1,mao_t=(112,-2),ang_t=-30,dedos_t=MAOS['segurar'],sorriso=.9,cab=-2,fl=1.))]);q=respira(q,t);q['volta']=35-25*e(t,.2,1.6);q['obj_t']=1;q['fl']=.95+.08*math.sin(t*11)+.05*math.sin(t*17.3);return q
def seg(vel):return lambda t:dict(D['levar a luz'](t+.4),volta=70)
def para(luz):
    def g(t):q=respira(pose(obj_t=1.*luz,mao_t=(100,56) if luz else (64,122),ang_t=-6 if luz else 80,dedos_t=MAOS['segurar'] if luz else MAOS['solta'],sorriso=.8,olhar=(.6,-.1)),t);q['obj_t']=1.*luz;q['fl']=luz*(.95+.08*math.sin(t*12)+.05*math.sin(t*19));q['volta']=62;return q
    return g
Q,_=sequencia([('a',j1,5.6),('b',j2,T-5.6)],fps);Q2,_=sequencia([('c',seg(1),4.7),('c2',para(1),T-4.7)],fps);Q3,_=sequencia([('d',lambda t:dict(D['andar'](t+.9),volta=70),5.1),('d2',para(0),T-5.1)],fps)
cam=Camera();S_=Cena(cam);os.makedirs(o,exist_ok=True)
for i in range(int(T*fps)):
    if (so is not None and i not in so) or (so is None and i%n!=a):continue
    t=i/fps;x=-829+min(t,5.6)*160+16*e(t,5.6,6.3);u=e(t,0,8.);cam.x=-700+u*690;cam.y=330-u*24;cam.z=-1190+u*330;cam.hor=.555;cam.f=1500
    s=skia.Surface(1080,1920);S_.pinta(s.getCanvas(),[(x,0,Q[i],JESUS,1.),(-1010+min(t,4.7)*160+14*e(t,4.7,5.3),165,Q2[i],MULHER,1.),(-1275+min(t,5.1)*160+14*e(t,5.1,5.7),380,Q3[i],HOMEM,1.)],t);s.makeImageSnapshot().save(f'{o}/{i:04d}.jpg',skia.kJPEG,93)
