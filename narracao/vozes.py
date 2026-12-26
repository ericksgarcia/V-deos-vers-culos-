"""Gera as vozes de um episódio: UMA chamada ao Gemini por voz, uma de cada vez, com todas as falas dela.
uso: GEMINI_API_KEY=... python narracao/vozes.py producao/02-golias [voz]
Lê vozes.json e grava bruto-<voz>.json e bruto-<voz>.wav. Se o arquivo já existe, não chama de novo.
A chave só vem do ambiente ou digitada; nunca salve a chave no repositório."""
import base64,getpass,json,os,sys,urllib.error,urllib.request
P=sys.argv[1];D=json.load(open(P+'/vozes.json',encoding='utf8'));so=sys.argv[2] if len(sys.argv)>2 else None;K=None
for n,v in D['vozes'].items():
    b=f'{P}/bruto-{n}'
    if so and n!=so:continue
    if os.path.exists(b+'.json'):print(n,'já gerada');continue
    K=K or os.environ.get('GEMINI_API_KEY') or getpass.getpass('Chave do Gemini: ')
    C=[dict(type='text',text=t+(' <long pause>' if i<len(v['falas'])-1 else ''),annotations=[dict(type='speech_metadata',style=s)]) for i,(_,t,s) in enumerate(v['falas'])]
    corpo=dict(model=D['modelo'],input=[dict(type='user_input',content=C)],response_format=dict(type='audio'),generation_config=dict(speech_config=[dict(voice=v['voz'])]))
    try:
        with urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions',json.dumps(corpo).encode(),{'x-goog-api-key':K.strip(),'Content-Type':'application/json'}),timeout=240) as r:R=r.read()
    except urllib.error.HTTPError as e:sys.exit(f'{n}: o Gemini recusou ({e.code})\n{e.read().decode(errors="replace")[:900]}')
    open(b+'.json','wb').write(R)# guarda antes de tudo, para nunca gastar outra chamada
    J=json.loads(R);A=[c['data'] for p in J.get('steps',[]) if p.get('type')=='model_output' for c in p.get('content',[]) if c.get('type')=='audio']
    if not A:sys.exit(f'{n}: resposta sem áudio, veja {b}.json')
    open(b+'.wav','wb').write(b''.join([base64.b64decode(A[0])]) if len(A)==1 else base64.b64decode(A[-1]));print(n,'ok',len(A),'blocos',J.get('usage'))
