"""elenco em acao: python elenco_acao.py saida.png"""
from elenco import *
C=[('Moisés','erguer o cálice',20),('Gabriel','abençoar',15),('Davi pastor','atirar com força',35),('Maria','ajoelhar e orar',35),('Pedro','puxar a rede',35),('Jesus','acolher de frente',0),('Daniel','orar de pé',10),('Miguel','apontar para o céu',10),('Golias','raiva',0),('Rainha Ester','reverência',35),('Menino','pular',10),('Maria Madalena','chorar',5),('Noé','carregar peso',35),('Soldado romano','parar!',10),('Anja','louvar',0),('João Batista','ensinar',8),('Viúva idosa','andar com cajado',35),('Rei Davi','dançar',20),('Jonas','medo',5),('Tentador','sussurrar',25),('Rute','semear',30)]
if __name__=='__main__':
    D={a:(f,d) for a,f,d in LISTA};nc=7;w,h=520,680;s=skia.Surface(w*nc,h*3);c=s.getCanvas();c.clear(cor((104,80,54)));f=skia.Font(skia.Typeface.MakeFromFile(os.path.dirname(os.path.abspath(__file__))+'/fonte/IMFellEnglish-Regular.ttf'),32)
    for i,(n,m,v) in enumerate(C):
        g,d=D[m];q=dict(g(d*.45));q.setdefault('vel',0.);q['volta']=float(v);x,y=w*(i%nc)+w*.48,h*(i//nc)+h-70;c.save();c.translate(x,y);k=.92 if n!='Golias' else .8;c.scale(k,k);desenhar(c,q,ELENCO[n],i);c.restore();t=n+' – '+m;c.drawString(t,x-f.measureText(t)/2,y+48,f,skia.Paint(AntiAlias=True,Color=cor((250,232,200))))
    s.makeImageSnapshot().save(sys.argv[1],skia.kPNG)
