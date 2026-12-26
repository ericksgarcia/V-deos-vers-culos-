"""Junta as falas de todos os episodios de um lote em vozes.json: uma chamada ao Gemini por voz.
uso: python producao/junta_falas.py producao/lote-04   (vozes com mais de 40 falas viram duas gravacoes; nunca passa de 10 chamadas)"""
import sys,os,json,glob,subprocess
VOZ=dict(radialista='pt-br-podcaster-4',esperto='pt-br-training-10',velho='pt-br-csagent-9',comico='pt-br-storyteller-4',nobre='pt-br-storyteller-2',esposa='pt-br-training-2',crianca='pt-br-training-7',maquina='pt-br-csagent-5')
p=sys.argv[1];F={k:[] for k in VOZ}
if glob.glob(p+'/bruto-*.json'):sys.exit('ja ha vozes gravadas neste lote; mudar o texto agora pede gravar de novo')
for a in sorted(glob.glob(p+'/[0-9]*.py')):
    for i,v,t,s in json.loads(subprocess.run([sys.executable,a,'falas'],capture_output=True,text=True,check=True).stdout.splitlines()[-1]):F[v].append([i,t,s])
V={}
for k,L in F.items():
    if not L:continue
    n=-(-len(L)//40)
    if n==1:V[k]=dict(voz=VOZ[k],falas=L);continue
    e=sorted({x[0][:2] for x in L});B=[[] for _ in range(n)]
    for x in L:B[min(n-1,e.index(x[0][:2])*n//len(e))].append(x)# um episodio nunca fica dividido entre duas gravacoes
    for i,b in enumerate(B):V[k+('' if not i else str(i+1))]=dict(voz=VOZ[k],falas=b)
if len(V)>10:sys.exit(f'{len(V)} chamadas: passa do limite diario de 10')
I=[x[0] for v in V.values() for x in v['falas']];assert len(I)==len(set(I)),'fala repetida'
json.dump(dict(modelo='gemini-3.8-flash-tts',vozes=V),open(p+'/vozes.json','w'),ensure_ascii=False,indent=1);print(p,len(I),'falas,',len(V),'chamadas',{k:len(v['falas']) for k,v in V.items()})
