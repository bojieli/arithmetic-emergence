from directtest import *
if __name__=='__main__':
 G=json.loads(Path('series.json').read_text());D=json.loads(Path('weights.json').read_text());J=json.loads(Path('refine.json').read_text())
 for k,v in J['series'].items():
  if v['lower']>G[k]['lower']:G[k]=v;D[k]=J['weights'][k]
 out={}
 for rev in ('0','1','2'):
  for key in sorted((s for s in G if s[0]==rev),key=lambda s:G[s]['lower'])[:3]:
   w=np.zeros(260)
   for i,x in D[key]['w'].items():w[int(i)]=x
   v=check(key,w)
   print(key,v,G[key]['lower'],flush=True)
   assert abs(v-G[key]['lower'])<2.e-10
   out[key]=v
 Path('final.json').write_text(json.dumps(out))
