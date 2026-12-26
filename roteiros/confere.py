"""Confere os roteiros antes de animar: python roteiros/confere.py
movimento e personagem existem, ritmo de fala, duracao, troca de movimento e final que volta ao comeco"""
import os,re,sys,glob
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(R,'..','personagens2d'))
from movimentos import LISTA
from personagens import ELENCO
MOV={n for n,_,_ in LISTA};CALMO={'parado','sentar','dormir sentado','pensar','suspirar','sim','não'}
def le(p):
    L=[]
    for l in open(p,encoding='utf8'):
        if re.match(r'^\d',l):
            c=[x.strip() for x in l.split('|')]
            if len(c)!=5:raise SystemExit(f'{p}: linha com {len(c)} colunas: {l}')
            L.append((float(c[0]),[tuple(y.strip() for y in x.split(':',1)) for x in c[1].split(';')],c[2],c[3],c[4]))
    return L
def confere(p):
    L=le(p);E=[];T=sum(x[0] for x in L);todos=[m for x in L for _,m in x[1]]
    for i,(d,M,f,t,_) in enumerate(L,1):
        for q,m in M:
            if q not in ELENCO:E.append(f'linha {i}: personagem "{q}" não existe')
            if m not in MOV:E.append(f'linha {i}: movimento "{m}" não existe')
        n=len(re.findall(r'\w+',''.join(re.findall('"(.*?)"',f))))
        if n>d*3.6+.5:E.append(f'linha {i}: {n} palavras em {d}s, não dá tempo de falar')
        if d>2.6:E.append(f'linha {i}: {d}s sem corte')
        if len(re.findall(r'\w+',t))>6:E.append(f'linha {i}: texto de tela longo')
    n=len(re.findall(r'\w+',''.join(re.findall('"(.*?)"',L[0][2]))))
    if not 1<=n<=9:E.append(f'gancho com {n} palavras')
    if not 20<=T<=35:E.append(f'duração {T:.1f}s')
    if len(set(todos))<9:E.append(f'só {len(set(todos))} movimentos diferentes')
    if sum(m in CALMO for m in todos)>len(todos)*.3:E.append('muita cena parada')
    if any(a[1]==b[1] for a,b in zip(L,L[1:])):E.append('mesmo movimento em duas cenas seguidas')
    fim=re.search(r'^final: *(loop|virada)',open(p,encoding='utf8').read(),re.M)
    if not fim:E.append('falta "final: loop" ou "final: virada"')
    elif fim[1]=='loop' and not set(L[0][1])&set(L[-1][1]):E.append('o final não volta ao começo')
    return T,len(L),len(set(todos)),E
if __name__=='__main__':
    ruim=0
    for p in sorted(glob.glob(R+'/prontos/*.md')):
        T,n,m,E=confere(p);ruim+=bool(E);print(f'{os.path.basename(p):38s} {T:4.1f}s {n:2d} cenas {m:2d} movimentos','OK' if not E else '');[print('   -',e) for e in E]
    p=R+'/IDEIAS.md'
    if os.path.exists(p):
        N=[[c.strip() for c in l.strip().strip('|').split('|')] for l in open(p,encoding='utf8') if re.match(r'^\| *\d+ *\|',l)];t=[x[2] for x in N];print(len(N),'ideias;',len(t)-len(set(t)),'repetidas')
        for x in N:
            for q in x[3].split(','):
                if q.strip() not in ELENCO:ruim+=1;print('   - ideia',x[0],'personagem não existe:',q)
    sys.exit(bool(ruim))
