"""Descriptive envelope over all possible one-number normalizations."""
from run import *
def describe(rows,key,model):
 factors={'metric':lambda r:1,'dispersion':lambda r:r['polar'],'curvature':lambda r:r['Dx']**2}
 c=[r['B']/(r[key]*factors[model](r)) for r in rows]
 assert min(c)>0
 a=min(c);b=max(c);n=len(c)
 tries=[]
 for i,q in enumerate(c):
  errors=[abs(q/p-1) for j,p in enumerate(c) if i!=j]
  tries.append(dict(index=rows[i]['index'],max_error=max(errors),passes=sum(v<=.2 for v in errors)))
 return dict(n=n,low=a,high=b,low_id=rows[c.index(a)]['index'],high_id=rows[c.index(b)]['index'],interval=[.8*b,1.2*a],feasible=.8*b<=1.2*a,minimax_coefficient=2*a*b/(a+b),minimax_error=(b-a)/(a+b),all_pass=sum(t['passes']==n-1 for t in tries),passes_worst=min(t['passes'] for t in tries),trials=tries)
def envelope(data):
 out={}
 for name,rows in [('primary',data[:36]),('combined',data)]:
  out[name]={}
  for key in ['T','Tc']:
   out[name][key]={}
   for model in ['metric','dispersion','curvature']:
    out[name][key][model]=describe(rows,key,model)
 return out
if __name__=='__main__':
 f=json.loads(Path('results.json').read_text())
 d=envelope(f['data'])
 for name,t in d.items():
  for key,entries in t.items():
   for model,v in entries.items():print(name,key,model,'minimax error',v['minimax_error'],'all-pass calibrations',v['all_pass'], 'worst count',v['passes_worst'])
 Path('bounds.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
