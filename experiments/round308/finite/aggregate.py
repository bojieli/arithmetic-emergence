from choose import *
G=json.loads(Path('forecast.json').read_text());T=json.loads(Path('timing.json').read_text());P=json.loads(Path('phasecheck.json').read_text())
for key in T:
 d,R=key.split('-')
 z=json.loads(Path(key+'.json').read_text())['rows']
 assert len(z)==5*len(G[d+'/'+R]['selected'])
 print(key,'positive / negative',sum(k.startswith('01234/') for k in z),sum(not k.startswith('01234/') for k in z))
 for name in ('fail','fail_smooth','fail_skew'):
  print(name,*[sum(v[name] for k,v in z.items() if k.startswith('01234/')==s) for s in (True,False)])
 print('constant',*[sum(bool(v['failed']) for k,v in T[key].items() if k.startswith('01234/')==s) for s in (True,False)])
 for s in ('linear','gpu'):
  q={k:v for k,v in P[key].items() if k.startswith(s)}
  print('adjusted',s,len(q),sum(v['fail'] for v in q.values()),sum(v['wrongphase'] for v in q.values()))
