import yaml, re
d=yaml.safe_load(open('template_user_v8.yaml'))
v7=yaml.safe_load(open('template_final_v7.txt'))
rows=lambda x:x['body']['content'][0]['content']
def items(r): return r['content'][0]['content']
def is_marche(r): return any('R-Pass' in str(i.get('content','')) for i in items(r)) and any('Marché' in str(i) or 'Market' in str(i) or 'Mercado' in str(i) or 'Markt' in str(i) or 'Mercato' in str(i) for i in items(r))
pm=[r for r in rows(d) if is_marche(r)]; vm=[r for r in rows(v7) if is_marche(r)]
print(len(pm),len(vm))
vmap={r['condition']:r for r in vm}
for r in pm:
    v=vmap[r['condition']]
    a,b=items(r),items(v)
    assert [i['type'] for i in a]==[i['type'] for i in b], r['condition']
    for x,y in zip(a,b):
        if x['type'] in ('text','text-button'):
            x['content']=y['content']
            if 'text' in y: x['text']=y['text']
# IT footer support tu -> Lei
for r in rows(d):
    for i in items(r):
        c=i.get('content')
        if isinstance(c,str) and 'Hai un problema con l’applicazione' in c:
            i['content']=c.replace('Hai un problema con l’applicazione o con il nostro sito web','Ha un problema con l’applicazione o con il nostro sito web').replace('Contatta il nostro team di supporto','Contatti il nostro team di supporto')
        if isinstance(c,str):
            c2=i['content'].replace('Nella media</a>😐','Nella media</a> 😐').replace('Da migliorare</a>👎','Da migliorare</a> 👎').replace('Voor verbetering vatbaar</a>👎','Voor verbetering vatbaar</a> 👎').replace('Het hele Michelin Truckfly team','Het hele Michelin Truckfly-team').replace('Fuentes: AS24 · Economie Matin','Fuentes: AS24 · Économie Matin')
            i['content']=c2
# FR nbsp: only in FR-conditioned rows/items, text nodes only
NB=' '
def frfix(h):
    def sub(m):
        t=m.group(0)
        t=re.sub(r' ([!?:;»])',NB+r'\1',t)
        t=re.sub(r'« ','«'+NB,t)
        return t
    return re.sub(r'>[^<]+<',sub,h)
def frbars(h):
    return re.sub(r'>(\d+)%<',lambda m:'>'+m.group(1)+NB+'%<',h)
for r in rows(d):
    rc=r.get('condition','')
    for i in items(r):
        ic=i.get('condition','')
        if '"FR"' in rc+ic and 'EN' not in rc+ic:
            for k in ('content','text'):
                v=i.get(k)
                if isinstance(v,str): i[k]=frbars(frfix(v))
                elif isinstance(v,dict) and isinstance(v.get('text'),str): v['text']=frfix(v['text'])
            if isinstance(i.get('text'),str): i['text']=frfix(i['text'])
s=yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=10**9)
open('template_final_v8.txt','w').write(s)
# checks
assert 'former les conducteurs' not in s and 'formar a los conductores' not in s and 'formare gli autisti' not in s
assert 'WKÖ' not in s and 'nog niet officieel' not in s and s.count('part infrastructure')>=1
assert all(x in s for x in ['6b1190d51ffda8817033f7dc','6b1190ff071c21d9adbf4821','6b11911e8119c5a2e6e9f0bf','6b119145b4d1651e839a8ef1','6b119160071c21d9adbf486f'])
ids=re.findall(r"^\s*id: (\S+)",s,re.M); assert len(ids)==len(set(ids))
print('ok', s.count(NB+'!'), s.count(NB+'?'), s.count(NB+':'))
