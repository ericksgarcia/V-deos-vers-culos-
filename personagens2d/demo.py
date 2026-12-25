# uso: demo.py parte total pasta [inicio fim dos movimentos] [escala]
import sys,os,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from movimentos import *
k,n,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];L=LISTA;W,H=1080,1920
if len(sys.argv)>4:L=LISTA[int(sys.argv[4]):int(sys.argv[5])]
L=[(a,f,max(1.35,d*.86)) for a,f,d in L];arq=out+'.pkl';os.makedirs(out,exist_ok=True)
if k<0:pickle.dump(sequencia(L),open(arq,'wb'));sys.exit()
Q,N=pickle.load(open(arq,'rb'));nomes=[x[0] for x in LISTA]
F=lambda a:skia.Font(skia.Typeface.MakeFromFile(os.path.dirname(os.path.abspath(__file__))+'/fonte/IMFellEnglish-Regular.ttf'),a);r=np.random.default_rng(1);bg=skia.Surface(W,H);c=bg.getCanvas();c.clear(cor((52,40,34)));p=Pena(c,5)
for x0,y,R in((540,1190,(440,92)),(275,1735,(235,52)),(805,1735,(235,52))):
    for m,a in((1.5,26),(1.22,40),(1.,150)):c.drawPath(caminho(curva([(x0+R[0]*m*math.cos(t)*r.uniform(.97,1.03),y+R[1]*m*math.sin(t)*r.uniform(.95,1.05)) for t in np.linspace(0,2*PI,14,endpoint=False)],True)),skia.Paint(AntiAlias=True,Color=cor((196,124,58),a)))
for _ in range(90):x,y=r.uniform(0,W),r.uniform(1080,H);p.risco([(x,y),(x+r.uniform(8,34),y+r.uniform(-5,3))],r.uniform(1,2.6),a=110,n=3)
c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(540,1000),1150,[cor((0,0,0),0),cor((8,5,10),215)],[.35,1.])));bg=bg.makeImageSnapshot();s=skia.Surface(W,H);c=s.getCanvas()
quem={x:HOMEM for x in('cair','levantar','tropeçar','carregar peso','medo','raiva','susto','bocejar','dormir sentado','comer','puxar a rede','remar','colher com a foice','empurrar','atirar com força','andar devagar, triste','pular','semear','curioso','andar pé ante pé','gritar')};quem.update({x:MULHER for x in('dançar','rodopiar','chorar','enxugar a lágrima','cobrir o rosto','bater palmas','reverência','rir','beber','partir o pão','não sei','apressado','andar apressado','prostrar-se','mãos à cabeça','acenar')})
for i in range(k,len(Q),n):
    c.drawImage(bg,0,0);q=Q[i];pr=quem.get(N[i],JESUS)
    for x,y,e_,m in((540,1200,1.72,0),(275,1738,.80,1),(805,1738,.80,2)):
        c.save();c.translate(x+e_*(-math.sin(math.radians(q['rot']))*245-q['x']*min(1,abs(q['rot'])/86)),y);c.scale(e_,e_);u=max(.15,1+q['y']/320)
        if abs(q['rot'])<40:c.drawOval(skia.Rect.MakeLTRB(-84*u+q['x'],-10,90*u+q['x'],17),skia.Paint(AntiAlias=True,Color=cor((30,16,12),130*u),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5)))
        if m==1:c.save();c.translate(q['x'],q['y']);c.scale(float(q['lado'])*lados(q['volta'])[1],1);c.rotate(q['rot']);desenha_ossos(c,None,q);c.restore()
        else:desenhar(c,q,pr,1,malha=m==2)
        c.restore()
    f=F(66);t=N[i];w=f.measureText(t);c.drawString(t,540-w/2,150,f,skia.Paint(AntiAlias=True,Color=cor((250,228,190))));f=F(34)
    for x,t in((275,'ossos'),(805,'malha')):c.drawString(t,x-f.measureText(t)/2,1836,f,skia.Paint(AntiAlias=True,Color=cor((214,184,146))))
    s.makeImageSnapshot().save(f'{out}/{i:05d}.jpg',skia.kJPEG,93)
print('ok',len(Q))
