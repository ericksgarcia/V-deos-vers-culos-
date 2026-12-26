"""Confere os roteiros guardados em estoque/ e refaz a lista. Uso: python roteiros/confere_estoque.py"""
import re,glob,os
A=os.path.dirname(os.path.abspath(__file__));P=os.path.join(A,'..','personagens2d')
el=set(re.findall(r"^'([^']+)':\w+\(",open(P+'/personagens.py').read(),re.M));cen=set(re.findall(r'(\w+)=',re.search(r'^CEN=dict\((.*)\)',open(P+'/cenarios.py').read(),re.M)[1]))
R=[b for f in sorted(glob.glob(A+'/estoque/*.txt')) for b in re.split(r'^(?=# \d{3} )',open(f).read(),flags=re.M) if b.strip()]
err=[];T=[];L=['# Roteiros guardados','','Estilo aprovado: frase de abertura + diálogo + piada final que retoma o começo. Texto completo em `estoque/`.','','| Nº | Roteiro | Passagem | Cenário | Duração aprox. |','|---|---|---|---|---|']
for i,b in enumerate(R,1):
    h,*l=[x for x in b.strip().split('\n') if x.strip()];c=[x.strip() for x in h[2:].split('|')];e=lambda m:err.append(f'{c[0]}: {m}')
    if len(c)!=5:e('cabecalho');continue
    n,t,pas,ce,ps=c;T.append(t);quem=set()
    if int(n)!=i:e('numero')
    if ce not in cen:e('cenario '+ce)
    for p in ps.split(';'):
        p=p.strip()
        if '(sem fala)' in p:continue
        if '(bicho' in p:quem.add(p.split(' (')[0].capitalize());continue
        a,_,k=p.partition('=');quem.add(k or a)
        if a not in el:e('nao existe no elenco: '+a)
    if not l[0].startswith('z: '):e('sem frase de abertura')
    f=[x.split(': ',1) for x in l[1:]]
    for x in f:
        if len(x)!=2 or x[0] not in quem:e('quem fala? '+x[0][:40])
    for q in quem-{x[0] for x in f}:e('nao fala: '+q)
    pal=sum(len(re.sub(r'\([^)]*\)','',x[-1]).split()) for x in f)+len(l[0].split());d=pal/3.1+len(f)*.45
    if not(12<=len(f)<=20 and 25<=d<=65):e(f'tamanho {len(f)} falas {d:.0f}s')
    L.append(f'| {n} | {t} | {pas} | {ce} | {d:.0f} s |')
if len(set(T))!=len(T):err.append('titulo repetido')
open(A+'/LISTA.md','w').write('\n'.join(L)+'\n');print(len(R),'roteiros,',len(err),'problemas');print('\n'.join(err))
