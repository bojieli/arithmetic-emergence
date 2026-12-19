import json,math
for l in open('snapshot.jsonl'):
 a,d=json.loads(l)
 assert a['rule']=='orig' and a['pin']==1 and all(r[0]==i*10 for i,r in enumerate(d))
 g=[r for r in d if r[3]!=None]
 e=d[0][1]
 print(a['out'],d[-1][0],'Y rms initial,last,max',*[f'{math.sqrt(v):.4g}' for v in (d[0][2],d[-1][2],max(r[2] for r in d))],'E50/E0 initial,last',*[round(r[4]/e,4) for r in (g[0],g[-1])],'peak relative E deviation %.3g'%max(abs(r[1]/e-1) for r in d))
