from matrix import *
def curvature(rows):
 cal=rows[0]
 results=[]
 for a in rows:
  m=independent(a)
  pred=cal['B']*(a['T']/cal['T'])*(a['Dx']/cal['Dx'])**2
  results.append(dict(i=a['index'],analytic=m,ratio=m['beta']/m['Dx'],error_beta=abs(a['beta']/m['beta']-1),error_Dx=abs(a['Dx']/m['Dx']-1),fraction_mix=m['cross']/m['direct'],prediction=pred,error=abs(pred/a['B']-1),future=a['tag']=='primary' and a['target'] in [.58,.73]))
 selected=[r['error'] for r in results if r['future']]
 return dict(results=results,median=statistics.median(selected),passes=sum(x<=.2 for x in selected),n=len(selected),maximum=max(selected))
if __name__=='__main__':
 d=curvature(json.loads(Path('results.json').read_text())['data'])
 Path('curvature.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
 print({k:v for k,v in d.items() if k!='results'})
 for k in ['ratio','error_beta','error_Dx','fraction_mix']:
  print(k,min(a[k] for a in d['results']),max(a[k] for a in d['results']))
