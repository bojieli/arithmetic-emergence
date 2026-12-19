import json
D={}
for key in ("small","wide","middle","fine"):
 obj=json.load(open(key+".json"));D[key]={k:v for k,v in obj["data"].items() if v['held']}
 print(key,"null",obj['vacuum'],"spread",max(v['spread'] for v in D[key].values()),'relative spread',max(v['spread']/abs(v['mean']) for v in D[key].values()),'means',min(v['mean'] for v in D[key].values()),max(v['mean'] for v in D[key].values()))
 for k,v in obj['metrics']['held'].items():print(k,v['rms'],v['relative'],v['count'],v['total'])
for a,b in [('small','wide'),('middle','fine'),('wide','fine'),('small','middle')]:
 print(a,b,max(abs(v['mean']-D[b][k]['mean']) for k,v in D[a].items()),max(abs(v['mean']/D[b][k]['mean']-1) for k,v in D[a].items()))
for a,b in [('small','wide'),('middle','fine')]:
 for w in (1,3,5,6):
  print(a,b,w,max(abs(v['mean']/D[b][k]['mean']-1) for k,v in D[a].items() if int(k.split('/')[1])==w))
