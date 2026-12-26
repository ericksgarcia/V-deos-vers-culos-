"""Um episodio numa tabela so: texto, tom de voz, gesto e camera na mesma linha.
no terminal:  python 21-ras.py resumo | folha saida.png | ver a1+.5,b2 saida.png | falas | tudo
Sem as vozes gravadas ele funciona em ENSAIO: calcula o tempo de cada fala pelo tamanho do texto. `tudo` so roda com as vozes de verdade."""
import sys,os,json,glob,re
AQUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQUI+'/../personagens2d')
from objetos2 import *;from filme import *
from cenarios import CEN,pote
import cenarios as ce
BR,AM,AZ,RS,VD,LJ=(255,255,255),(255,224,92),(150,220,255),(255,176,206),(180,240,150),(255,190,120)
grilo,dig,susto,tamb,plim,triste,brilho,vento,baque=som.grilo,som.dig,som.susto_,som.tambor,som.plim,som.triste,som.brilho,som.vento,som.baque
seco=dict(palp=.62,sob_ang=0.,sorriso=-.3);feliz=dict(sorriso=1.2,sob_alt=.4);bravo=dict(sob_ang=-.8,sorriso=-.5,palp=.85);do=dict(sob_ang=.8,sorriso=-.2)
VEL=dict(radialista=1.13,crianca=1.05)
NARRA='warm storyteller, fast, amused, deadpan at the end'
def limpa(t):return re.sub(r'<[^>]+>','',t).split()
def _ensaio(t):
    """fala de mentira, com o ritmo medio das vozes ja gravadas"""
    w=limpa(t);s=' '.join(w);d=(.5+.0598*len(s.replace(' ',''))+.38*(s.count(',')+s.count('...')+len(re.findall(r'[.?!] ',s))))/1.12;L=np.cumsum([0]+[len(x)+1.5+3*(x[-1] in '.,?!') for x in w]);n=int(d*30);f=np.arange(n)/30
    return dict(d=d,P=[(x,.06+(d-.2)*a/L[-1]) for x,a in zip(w,L)],b=np.c_[.15+.55*np.abs(np.sin(f*11))*(f<d-.15),np.full(n,.5)])
def ep(n,arq,fundo,z,faixa,P,linhas,abre=None,tras=(),frente=(),fichas={},meio=(0,1.72,1490),pasta=None,**mus):
    """z: frase de abertura; faixa: (linha1,linha2,palavra em que a linha2 entra)
    P: letra->dict(n=personagem ou None,voz=,cor=,x=,y=,esp=,k=,vel=,semi=,d=desenho de quem nao e ator)
    linhas: (quem,texto,tom de voz,gesto,plano,{opcoes}). quem='-' cena sem fala. opcoes: mv={letra:gesto}, junto=True (mesma cena da anterior), e tudo o que a Cena aceita; '@3' = palavra 3 desta fala"""
    pasta=pasta or os.path.dirname(os.path.abspath(sys.argv[0]));T={'z1':('radialista',z,NARRA)};N={};C=[]
    ab=dict(abre or {});cam=ab.pop('cam',((0,1.35,1390),(0,1.55,1440)));mv=ab.pop('mv',{});t2=[99.]
    fx=lambda c,a,u:abertura((faixa[0],0),(faixa[1],t2[0]),tam=faixa[3] if len(faixa)>3 else 60)(c,a,u)
    ab={**dict(antes=.05,depois=.18,sons=[(0,plim,.6)]),**ab};at=ab.get('tela');ab['tela']=(lambda c,a,u:(at(c,a,u),fx(c,a,u))) if at else fx;C.append(['z1',['z1'],cam,mv,ab])
    def arr(v,i):
        if isinstance(v,str) and v[:1]=='@':return i+(':'+v[1:] if v[1:2].isdigit() else v[1:])
        return v
    for q,t,tom,g,*r in linhas:
        pl=r[0] if r else None;o=dict(r[1]) if len(r)>1 else {};mv=dict(o.pop('mv',{}));N[q]=N.get(q,0)+1;i=q+str(N[q]) if q!='-' else 's'+str(N[q])
        if t:T[i]=(P[q]['voz'],t,tom)
        if g and q!='-':mv[q]=g
        for a in('sons','treme'):
            if a in o:o[a]=[(arr(x[0],i),*x[1:]) for x in o[a]]
        if o.pop('junto',0):
            c=C[-1];c[1].append(i);c[3].update({a:b for a,b in mv.items() if a not in c[3]});[c[4].__setitem__(a,list(c[4].get(a,[]))+b if a in('sons','treme','tras','frente') else b) for a,b in o.items()];continue
        pl=pl or q.upper()
        if pl=='D!':w=o.pop('t',.6);z=meio[1];pl=murro(meio[0],z,meio[2],z*1.2,meio[2]+90,w)
        if isinstance(pl,str) and pl[0]!='D' and not (P[pl[0].lower()].get('n') or P[pl[0].lower()].get('d')):o.setdefault('com','')
        C.append([i,[i] if t else [],pl,mv,o])
    if len(sys.argv)>1 and sys.argv[1]=='falas':print(json.dumps([[n+i,*v] for i,v in T.items()],ensure_ascii=False));return
    P=dict(sorted(P.items(),key=lambda x:x[1].get('y',0)))
    PA={q:dict(ator=p.get('n'),cor=p.get('cor',BR),vel=p.get('vel',VEL.get(p['voz'],1.13)),pausa=p.get('pausa',.24),semi=p.get('semi',0),filtro=p.get('filtro','')) for q,p in P.items() if 'voz' in p};PA['z']=dict(ator=None,cor=BR,vel=1.13)
    tem=set();[tem.update(json.load(open(f))) for f in glob.glob(pasta+'/falas-*.json')];EN={i:_ensaio(v[1]) for i,v in T.items() if n+i not in tem}
    CS=conversa({q:{'x':0,**p} for q,p in P.items()},[tuple(c) for c in C],tras,frente,meio)
    F=Filme(n,arq,PA,CS,{f:CEN[f] for f in ([fundo] if isinstance(fundo,str) else fundo)},fichas,mus,pasta=pasta,aos_poucos='fixo',ensaio=EN)
    t2[0]=F.rel(f'z1:{faixa[2]}','z1')-.05
    if EN:print(f'ENSAIO: {len(EN)} falas ainda sem voz')
    F.comando()
