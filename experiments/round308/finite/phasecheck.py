from score import *
P=json.loads(Path('phasebank.json').read_text())
def study(key):
 d,R=key.split('-')
 bank=[(normvec([row[str(t)][s+2] for t in times]),s,int(radius)) for radius,row in P[d]['bank'].items() for s in range(-2,3)]
 z=load(key);raw=g[key.replace('-','/')]
 out={}
 def test(y,s,tag,name):
  nearest,phase,radius=min((signed(y,v),u,q) for v,u,q in bank)
  out[name]=dict(distance=nearest,fail=(nearest<=rad)!=(tag=='01234'),phase=phase,radius=radius,wrongphase=tag=='01234' and phase!=s)
 for tag,row in P[d]['queries'][R].items():
  for s in range(-2,3):test([row[str(t)][s+2] for t in times],s,tag,f'linear/{tag}/{s}')
 for tag in raw['selected']:
  for A in (0.,.01,-.01,.1,-.1):
   for s in range(-2,3):test([z[tag,A,t,s] for t in times],s,tag,f'gpu/{tag}/{A}/{s}')
 for panel in ('linear','gpu'):
  sub={k:v for k,v in out.items() if k.startswith(panel)}
  bad=[k for k,v in sub.items() if v['fail']]
  print(key,panel,len(sub),'wrong',len(bad),'wrongphase',sum(v['wrongphase'] for v in sub.values()),'closest negative',min((v['distance'],k) for k,v in sub.items() if '/01234/' not in k))
 return out
if __name__=='__main__':
 print('radius',rad)
 keys=sys.argv[1:] or [k.replace('/','-') for k in g]
 O={k:study(k) for k in keys}
 if not sys.argv[1:]:Path('phasecheck.json').write_text(json.dumps(O))
