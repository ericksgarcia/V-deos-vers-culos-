"""o rosto de cada personagem de perto: python folha_rostos.py inicio fim saida.png"""
from elenco import *
if __name__=='__main__':
    N=[n for g in GRUPOS.values() for n in g][int(sys.argv[1]):int(sys.argv[2])];W,H,nc=430,520,8;s=skia.Surface(W*nc,H*-(-len(N)//nc));c=s.getCanvas();c.clear(cor((104,80,54)));f=skia.Font(skia.Typeface.MakeFromFile(os.path.dirname(os.path.abspath(__file__))+'/fonte/IMFellEnglish-Regular.ttf'),34)
    for i,n in enumerate(N):
        x,y=W*(i%nc),H*(i//nc);c.save();c.clipRect(skia.Rect.MakeXYWH(x+8,y+8,W-16,H-70));c.translate(x+W*.47,y+(690 if ELENCO[n].get('chapeu') not in COBRE else 715));k=1.36 if ELENCO[n].get('chapeu') not in COBRE else 1.24;c.scale(k,k);desenhar(c,segura(n,1.4,16.),{**ELENCO[n],'escala':(1.,1.)},i);c.restore();c.drawString(n,x+W/2-f.measureText(n)/2,y+H-22,f,skia.Paint(AntiAlias=True,Color=cor((250,232,200))))
    s.makeImageSnapshot().save(sys.argv[3],skia.kPNG)
