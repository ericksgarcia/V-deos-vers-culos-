import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from movimentos import *
from personagens import ELENCO
print(len(LISTA),sum(x[2] for x in LISTA));W=(ELENCO["Jesus"],ELENCO["Maria"],ELENCO["Pedro"]);a,b=int(sys.argv[1]),int(sys.argv[2]);s=skia.Surface(2200,1135);c=s.getCanvas();c.clear(cor((104,80,54)));f=skia.Font(skia.Typeface.MakeFromFile(os.path.dirname(os.path.abspath(__file__))+'/fonte/IMFellEnglish-Regular.ttf'),26)
for i,(n,g,d) in enumerate(LISTA[a:b]):
    Q,_=sequencia([(n,g,d*.75)],30);q=Q[-1];x,y=120+218*(i%10),335+365*(i//10);c.save();c.translate(x,y);c.scale(.56,.56);desenhar(c,q,W[i%3],1);c.restore();c.drawString(n,x-f.measureText(n)/2,y+25,f,skia.Paint(AntiAlias=True,Color=cor((250,232,200))))
s.makeImageSnapshot().save(sys.argv[3],skia.kPNG)
