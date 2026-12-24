import numpy as np,cv2,struct
from PIL import Image,ImageDraw,ImageFont
rng=np.random.default_rng(7);S=3
def spl(p,closed=False,n=14):
    p=np.array(p,float);N=len(p);o=[]
    for i in range(N if closed else N-1):
        g=(lambda k:p[k%N]) if closed else (lambda k:p[min(max(k,0),N-1)])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False):
            o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(p[-1])
    return np.array(o)
class M:
    def __init__(s,x0,y0,w,h): s.o=(x0,y0);s.a=np.zeros((h*S,w*S),np.float32)
    def q(s,p): return np.round((np.asarray(p)-s.o)*S*16).astype(np.int32)
    def fill(s,p,v): cv2.fillPoly(s.a,[s.q(p)],float(v),cv2.LINE_AA,4)
    def line(s,p,v,w=1.6,closed=False):
        m=np.zeros_like(s.a);cv2.polylines(m,[s.q(p)],closed,1.0,max(1,int(w*S)),cv2.LINE_AA,4)
        s.a=np.maximum(s.a*(1-m),m*v) if v else s.a*(1-m)
    def shape(s,p,f,v,w=1.6): s.fill(p,f);s.line(p,v,w,True)
    def pts(s,n,g):
        w=(s.a**1.25).ravel();c=np.cumsum(w);i=np.searchsorted(c,rng.random(n)*c[-1])
        y,x=np.divmod(i,s.a.shape[1])
        return np.c_[x/S+s.o[0]+rng.random(n)/S,y/S+s.o[1]+rng.random(n)/S,.35+.65*s.a.ravel()[i]*rng.uniform(.5,1.3,n),np.full(n,g)]
def ell(cx,cy,rx,ry,ang=0,n=40,a0=0,a1=360):
    t=np.radians(np.linspace(a0,a1,n));a=np.radians(ang);x=rx*np.cos(t);y=ry*np.sin(t)
    return np.c_[cx+x*np.cos(a)-y*np.sin(a),cy+x*np.sin(a)+y*np.cos(a)]
# ---- ovelha
b=M(-20,-260,330,270)
for x,k in((66,.35),(158,.35),(48,1),(176,1)):
    b.shape(spl([(x-9,-85),(x-7,-45),(x-7,-8),(x-9,0),(x+9,0),(x+7,-8),(x+7,-45),(x+10,-85)],True),.16*k,.8*k,1.4)
bod=[ell(112+88*np.cos(t),-118+50*np.sin(t),23+3*np.sin(5*t),23) for t in np.linspace(0,2*np.pi,17)[:-1]]
bod+= [ell(190,-150,26,26),ell(180,-128,28,30),ell(16,-122,13,17)]
for c in bod:b.line(c,.95,1.6,True)
for c in bod:b.fill(ell(*((c.max(0)+c.min(0))/2),*((c.max(0)-c.min(0))/2-1.2)),.13)
b.fill(ell(112,-118,88,50),.13)
for _ in range(70):
    t=rng.uniform(0,6.28);r=rng.random()**.5;x=112+92*r*np.cos(t);y=-118+54*r*np.sin(t)
    q=rng.uniform(7,14);a=rng.uniform(150,260);b.line(ell(x,y,q,q*.85,0,24,a,a+rng.uniform(170,290)),rng.uniform(.4,.75)*(1.0-.25*np.sin(t)*r),1.2)
h=M(150,-250,140,140)
h.shape(spl([(196,-196),(214,-204),(234,-190),(252,-166),(263,-150),(261,-138),(248,-134),(230,-142),(208,-150),(196,-166)],True),.30,1,1.6)
h.shape(spl([(204,-186),(190,-184),(172,-170),(166,-158),(180,-158),(198,-168)],True),.35,1,1.5)
tu=[(188,-190,11),(198,-198,10),(209,-202,9),(200,-190,9)]
for q in tu:h.line(ell(q[0],q[1],q[2],q[2]),.9,1.4,True)
for q in tu:h.fill(ell(q[0],q[1],q[2]-1,q[2]-1),.25)
h.line(ell(231,-174,6.5,5.2),1,1.3,True);h.fill(ell(231,-174,5.6,4.4),0);h.fill(ell(233,-175.5,1.7,1.7),1)
h.line(spl([(262,-147),(255,-146),(249,-141)]),.0,1.2);h.line(spl([(258,-138),(246,-142),(238,-146)]),.9,1)
# ---- pastor
p=M(-200,-720,380,740)
staff=np.r_[[(122,6),(121,-300),(120,-610)],ell(88,-622,32,40,0,30,0,-205)]
robe=spl([(-30,-520),(-58,-478),(-60,-390),(-56,-300),(-68,-180),(-86,-60),(-96,-2),(-30,5),(50,5),(122,-2),(112,-110),(98,-240),(92,-340),(98,-430),(84,-486),(48,-520)],True)
p.shape(robe,.15,.95,2)
for l in([(-30,-330),(-44,-180),(-58,-4)],[(-5,-325),(-14,-170),(-22,2)],[(20,-325),(20,-170),(16,3)],[(45,-325),(56,-170),(54,3)],[(68,-330),(82,-180),(90,0)]):
    p.line(spl(l),.55,1.6);p.line(spl(np.array(l)+(9,0)),.28,3)
for d in(0,9):p.line(spl([(-56,-338+d),(10,-326+d),(92,-340+d)]),.8,1.6)
p.line(spl([(-20,-515),(10,-440),(60,-370),(92,-335)]),.7,1.8);p.line(spl([(4,-515),(34,-450),(74,-395),(94,-372)]),.45,1.6)
p.line(spl([(-30,-505),(-24,-430),(-30,-345)]),.45,1.5)
sl=spl([(-34,-505),(-74,-450),(-112,-385),(-140,-334),(-128,-300),(-104,-268),(-84,-290),(-62,-350),(-44,-410)],True)
p.shape(sl,.18,.95,1.8);p.line(spl([(-46,-470),(-84,-390),(-112,-300)]),.5,1.5);p.line(spl([(-50,-440),(-78,-370),(-94,-290)]),.4,1.4)
p.shape(spl([(-134,-326),(-150,-316),(-164,-296),(-170,-278),(-162,-276),(-152,-290),(-154,-272),(-146,-272),(-138,-292),(-124,-306)],True),.45,1,1.3)
sr=spl([(66,-500),(96,-470),(118,-420),(128,-378),(116,-352),(96,-330),(82,-350),(72,-410)],True)
p.shape(sr,.18,.95,1.8);p.line(spl([(84,-470),(100,-410),(104,-350)]),.45,1.4)
p.shape(ell(122,-372,11,13),.5,1,1.4)
hood=spl([(-34,-572),(-40,-606),(-18,-640),(18,-646),(46,-622),(54,-580),(62,-530),(76,-490),(30,-478),(-10,-490),(-26,-524)],True)
p.shape(hood,.17,.95,2)
p.fill(spl([(-34,-600),(-38,-572),(-34,-550),(-22,-528),(-4,-534),(8,-562),(4,-598),(-14,-612)],True),.55)
p.line(spl([(-24,-616),(2,-604),(10,-566),(-2,-532),(-20,-520)]),.7,1.5)
p.line(spl([(-38,-608),(0,-618),(48,-606)]),.7,1.5)
p.line(spl([(22,-600),(28,-550),(48,-495)]),.5,1.5)
c=M(-200,-720,380,740);c.line(staff,1,5)
P=np.r_[b.pts(26000,0),h.pts(9000,1),p.pts(62000,2),c.pts(9000,3)].astype(np.float32)
P.tofile('pts.bin');print(len(P))
# ---- texto
F='/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
G={'medo','comigo;','consolam.','23:4','Salmo'}
B=[(92,[['Está','com','medo'],['do','que','vem','aí?']],-1,.3,2.45,410,'H'),
 (84,[['Ainda','que','eu','andasse'],['pelo','vale','da'],['sombra','da','morte,']],2.7,.29,6.45,360,''),
 (100,[['não','temeria'],['mal','algum,']],6.65,.36,8.4,420,''),
 (112,[['porque','tu'],['estás','comigo;']],8.65,.42,11.2,400,''),
 (90,[['a','tua','vara'],['e','o','teu','cajado'],['me','consolam.']],11.35,.28,14.55,360,''),
 (112,[['Salmo','23:4']],14.7,.15,16.65,410,''),
 (50,[['Envie','para','quem','precisa','ouvir','isso.']],15.0,.0,16.65,560,'')]
f=open('txt.bin','wb');n=0
for sz,lines,t0,st,out,y,tag in B:
    fo=ImageFont.truetype(F,sz);fo.set_variation_by_axes([700 if sz>60 else 600]);k=0;sp=fo.getlength(' ')
    for li,ws in enumerate(lines):
        W=[fo.getlength(w) for w in ws];x=540-(sum(W)+sp*(len(ws)-1))/2
        if x<100: print('LARGO',ws,x)
        for w,l in zip(ws,W):
            t=t0+k*st
            if tag=='H': t=-1 if k<3 else .25+(k-3)*.24
            pad=40;im=Image.new('L',(int(l)+2*pad,int(sz*1.4)+2*pad));ImageDraw.Draw(im).text((pad,pad),w,font=fo,fill=255)
            a=np.array(im);s=cv2.GaussianBlur(a,(0,0),13);s=np.clip(s*1.9,0,255).astype(np.uint8)
            for q0,q1 in ([(t,out)]+([(16.7,99)] if tag=='H' and k<3 else [])):
                f.write(struct.pack('iiiifff',int(x)-pad,int(y+li*sz*1.22)-pad,a.shape[1],a.shape[0],q0,q1,1. if w in G else 0.));f.write(a.tobytes());f.write(s.tobytes());n+=1
            x+=l+sp;k+=1
print(n)
prev=[np.maximum(b.a,np.pad(h.a,((30,360),(510,60)))[:b.a.shape[0],:b.a.shape[1]]) if 0 else b.a,h.a,np.maximum(p.a,c.a)]
H=max(q.shape[0] for q in prev);cv2.imwrite('fig.png',255*np.hstack([np.pad(q,((H-q.shape[0],0),(0,10))) for q in prev]))

O=np.zeros((760,1000),np.uint8) # x 0..1000, y 660..1420
def put(m,x,v):
    q=cv2.resize((m.a>.03).astype(np.uint8)*255,None,fx=1/S,fy=1/S,interpolation=cv2.INTER_AREA);X=int(m.o[0]+x);Y=int(m.o[1]+1400-660);y0=max(0,-Y)
    r=O[Y+y0:Y+q.shape[0],X:X+q.shape[1]];q=q[y0:y0+r.shape[0],:r.shape[1]];r[q>127]|=v
put(b,215,1);put(h,215,1);put(p,690,2);O.tofile('occ.bin')
