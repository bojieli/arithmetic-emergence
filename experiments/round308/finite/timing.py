from score import *
def evaluate(key):
 f=g[key.replace('-','/')]
 bank=[normvec(v) for v in f['bank'].values()]
 z=load(key)
 out={}
 for tag in f['selected']:
  for A in (0.,.01,-.01,.1,-.1):
   distances=[min(signed([z[tag,A,t,s] for t in times],u) for u in bank) for s in range(-2,3)]
   failures=[i-2 for i,d in enumerate(distances) if (d<=rad)!=(tag=='01234')]
   out[f'{tag}/{A}']=dict(distance=distances,failed=failures)
 print(key,'target/negative offsets',*[([sum(i in v['failed'] for k,v in out.items() if k.startswith('01234/')==pos) for i in range(-2,3)],sum(bool(v['failed']) for k,v in out.items() if k.startswith('01234/')==pos)) for pos in [True,False]])
 print('wrong alternative',[(k,v['failed']) for k,v in out.items() if not k.startswith('01234/') and v['failed']])
 return out
if __name__=='__main__':
 keys=sys.argv[1:] or [k.replace('/','-') for k in g]
 rows={key:evaluate(key) for key in keys}
 if not sys.argv[1:]:Path('timing.json').write_text(json.dumps(rows,indent=1))
