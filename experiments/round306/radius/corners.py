from assess import *
out={}
for key,row in json.loads(Path('held.json').read_text()).items():
 if not key.endswith('/16'):continue
 x=[row[r['ref']][str(t)] for t in times]
 options=[[min(a),max(a)] for a in x]
 base=[a[2] for a in x]
 def dist(v,q):return math.sqrt(max(0,2-2*abs(sum(a*b for a,b in zip(v,q)))/norm(q)))
 idx0=min(range(len(V)),key=lambda i:dist(V[i],base))
 def worst(noise):
  vertices=list(itertools.product(*[[a-noise,b+noise] for a,b in options]))
  assert min(sum(c*y for c,y in zip(V[idx0],p)) for p in vertices)>0
  return max(vertices,key=lambda z:dist(V[idx0],z))
 q=worst(0)
 limit=dist(V[idx0],worst(.00025))
 negative=min(v['noise'] for name,v in json.loads(Path('summary.json').read_text())[key]['labels'].items() if name!=r['ref'])
 print('positive noise distance',limit,'negative tolerance',negative)
 nearest=min(dist(v,q) for v in V)
 skew=[a.index(b)-2 for a,b in zip(x,q)]
 print(key,'template',idx0,'worst corner',dist(V[idx0],q),'nearest',nearest,'limit',rad,'sample',skew)
 out[key]=dict(noisy=limit,negative=negative,template=idx0,worst=dist(V[idx0],q),nearest=nearest,skew=skew)
Path('corners.json').write_text(json.dumps(out,indent=1))
