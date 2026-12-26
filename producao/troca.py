"""Troca o video e a legenda de posts ja agendados no Buffer, sem mudar o horario.  uso: troca.py plano.json [valendo]
plano: [{"post","nome","asset","quando" (UTC, o mesmo que ja esta)}...]. A chave nunca fica aqui: o proxy coloca sozinho."""
import json,sys,urllib.request,os
CANAL='6b2f0d7701be4a856cfe9a3e'# TikTok @luzdapalavraamem
L=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/legendas-tiktok.json',encoding='utf8'))
def gql(q,**v):
    r=urllib.request.Request('https://api.buffer.com',json.dumps(dict(query=q,variables=v)).encode(),{'Content-Type':'application/json','Authorization':'Bearer '+os.environ.get('BUFFER_KEY','proxy-injected'),'User-Agent':'agenda/1'})
    try:return json.load(urllib.request.urlopen(r,timeout=60))
    except urllib.error.HTTPError as e:return e.read().decode()[:600]
LER='query($i:PostInput!){post(input:$i){id status dueAt channelId text assets{__typename ... on VideoAsset{id source}}}}'
for p in json.load(open(sys.argv[1])):
    a=gql(LER,i={'id':p['post']});n=(a.get('data') or {}).get('post') if isinstance(a,dict) else None
    if not n or n['status']!='scheduled' or n['channelId']!=CANAL or n['dueAt']!=p['quando']:print('PULEI',p['nome'],str(a)[:400]);continue
    if sys.argv[-1]!='valendo':print(p['nome'],'entra no lugar de',n['text'][:40].replace('\n',' '),n['dueAt'],n['assets']);continue
    i=dict(id=p['post'],text=L[p['nome']],assets=[{'video':{'id':p['asset']}}],mode='customScheduled',dueAt=p['quando'],schedulingType='automatic',aiAssisted=True,metadata={'tiktok':{'isAiGenerated':True}})
    print(p['nome'],str(gql('mutation($i:EditPostInput!){editPost(input:$i){__typename ... on PostActionSuccess{post{id dueAt status}} ... on MutationError{message}}}',i=i))[:300])
    b=gql(LER,i={'id':p['post']});print('   ficou:',str(b)[:420])
