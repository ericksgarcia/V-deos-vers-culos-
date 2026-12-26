"""Agenda no Buffer os videos ja enviados.  uso: agenda.py plano.json [valendo]
plano: [{"nome","asset","quando" (UTC)}...]. A chave nunca fica aqui: vem do ambiente (o proxy coloca sozinho)."""
import json,sys,urllib.request,os
CANAL='6b2f0d7701be4a856cfe9a3e'# TikTok @luzdapalavraamem
Q='mutation($i:CreatePostInput!){createPost(input:$i){__typename ... on PostActionSuccess{post{id dueAt status}} ... on MutationError{message}}}'
L=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/legendas-tiktok.json',encoding='utf8'))
for p in json.load(open(sys.argv[1])):
    i=dict(channelId=CANAL,text=L[p['nome']],assets=[{'video':{'id':p['asset']}}],mode='customScheduled',dueAt=p['quando'],schedulingType='automatic',needsApproval=False,aiAssisted=True,metadata={'tiktok':{'isAiGenerated':True}})
    if sys.argv[-1]!='valendo':print(p['nome'],p['quando'],p['asset']);continue
    r=urllib.request.Request('https://api.buffer.com',json.dumps(dict(query=Q,variables=dict(i=i))).encode(),{'Content-Type':'application/json','Authorization':'Bearer '+os.environ.get('BUFFER_KEY','proxy-injected'),'User-Agent':'agenda/1'})
    try:print(p['nome'],urllib.request.urlopen(r,timeout=60).read().decode()[:400])
    except urllib.error.HTTPError as e:print(p['nome'],e.code,e.read().decode()[:600])
