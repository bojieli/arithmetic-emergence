import collections, glob, json, statistics as st, csv
def scan():
    matched=collections.defaultdict(dict)
    for f in sorted(glob.glob('../../round410/formation/res/*.args.json')):
        a=json.load(open(f))
        if a['ic']!='gas':continue
        key=tuple(sorted((k,v) for k,v in a.items() if k not in ('rule','out','freeze','pin')))
        p=f[:-10]
        try: records=[json.loads(l) for l in open(p+'.light.jsonl') if l.endswith('\n')]
        except FileNotFoundError: continue
        if not records or records[-1]['t']!=a['T']:continue
        late=[r for r in records if r['t']>=a['T']*2/3 and 'nl' in r]
        if not late: continue
        q=lambda r: r['N1']+r['N2']
        match=matched[key]
        mode='freeze' if a['freeze'] else a['rule']+('pin' if a['pin'] else 'free')
        match[mode]=dict(file=p.split('/')[-1],E0=records[0]['E'],err=max(abs(r['E']/records[0]['E']-1) for r in records),Q=st.mean(q(r)/q(records[0]) for r in late),C=st.mean(r['C2s'] for r in late),hit=st.mean(int(r['nl']>0) for r in late),Yzero=next((r['t'] for r in records if r['Y0']<=0),-1))
    for key,match in matched.items():
        for tag in ['pin','free']:
            if 'orig'+tag not in match or 'rev'+tag not in match: continue
            yield dict(key)|{'tag':tag}|{m+'_'+k:v for m,row in match.items() if m in ['orig'+tag,'rev'+tag,'freeze'] for k,v in row.items()}
d=list(scan())
with open('archive.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=sorted(set().union(*d)));w.writeheader();w.writerows(d)
for tag in ['pin','free']:
    for speed in sorted(set(r['sigv'] for r in d)):
        g=[r for r in d if r['tag']==tag and r['sigv']==speed]
        if not g: continue
        print(tag,speed,len(g),'E0 relative max',max(abs(r['orig'+tag+'_E0']/r['rev'+tag+'_E0']-1) for r in g))
        for m in ['orig'+tag,'rev'+tag,'freeze']:
            z=[r for r in g if m+'_C' in r]
            if z:print(m,len(z),'maxErr %.5g'%max(r[m+'_err'] for r in z),*[k+' %.4g'%st.median(r[m+'_'+k] for r in z) for k in ['Q','hit','C','Yzero']])
