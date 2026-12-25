"""folha do elenco: python elenco.py inicio fim saida.png [volta]"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from movimentos import *
from personagens import *
def segura(nome,t=1.4,volta=22.,**k):
    q=dict({a:f for a,f,d in LISTA}['parado'](t));q['volta']=volta;o=OBJ.get(MAO.get(nome,''),0)
    if o:
        alto=o in(2,10,11);q.update(obj_t=float(o),mao_t=(104.,66.) if alto else (92.,92.),ang_t=-18. if alto else -8.,dedos_t=tuple(MAOS['segurar']),fl=1.)
    if ELENCO[nome].get('asas'):q['asa']=.12
    if nome=='Miguel':q['fogo']=1
    q.update(k);return q
if __name__=='__main__':
    N=[n for g in GRUPOS.values() for n in g];a,b=int(sys.argv[1]),int(sys.argv[2]);v=float(sys.argv[4]) if len(sys.argv)>4 else 22.;L=N[a:b];nc=7;w,h=500,660;nl=-(-len(L)//nc);s=skia.Surface(w*nc,h*nl);c=s.getCanvas();c.clear(cor((104,80,54)));d_=os.path.dirname(os.path.abspath(__file__));fo=d_+'/fonte/IMFellEnglish-Regular.ttf';f=skia.Font(skia.Typeface.MakeFromFile(fo),34)
    for i,n in enumerate(L):
        x,y=w*(i%nc)+w*.48,h*(i//nc)+h-62;c.save();c.translate(x,y);k=.98 if n!='Golias' else .78;c.scale(k,k);desenhar(c,segura(n,1.4+i*.1,v),ELENCO[n],i);c.restore();c.drawString(n,x-f.measureText(n)/2,y+44,f,skia.Paint(AntiAlias=True,Color=cor((250,232,200))))
    s.makeImageSnapshot().save(sys.argv[3],skia.kPNG)
