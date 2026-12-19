import sys
from config import records,settings
from trial import *
from array import array
def run(tag):
 n,d=settings[tag]
 model=json.loads(Path('designs.json').read_text())[str(d)]
 obs=json.loads(Path(tag+'.json').read_text())
 a=array('d');a.frombytes(Path(tag+'.bin').read_bytes())
 if sys.byteorder!='little':a.byteswap()
 vac=read(d,0.,0.)
 def trace(m,j,k):
  offset=records(tag).index((m,k))*8*(20*d+1)+2*j
  return [a[offset+t*d*8] for t in range(1,21)]
 rows={}
 for j,w in enumerate((0,12,24,36)):
  ref=obs[str(w)]
  diff=[(x-y)-(p-q) for x,y,p,q in zip(trace(1,j,1),trace(1,j,2),trace(0,j,1),trace(0,j,2))]
  assert abs(diff[-1]-ref['signal'])<1.e-15
  p=ref['target']
  result=dict(static=ref['estimated'],target=p,first=ref['initial'],last=ref['final'])
  for k,s in model.items():
   y=[vac[i-1]+diff[i-1] for i in s['js']]
   try:
    u,v=estimate(d,y,s,vac)
    q,avg=trajectory(d,u,v)
    h=read(d,u,v)
    residual=sqrt(fsum((z-x+t)**2 for z,x,t in zip(diff,h,vac))/fsum(z*z for z in diff))
    # Extend the neutral history one extra tick from its initial state.
    f4,_,_,_=params(d)
    z=u-v/(20*d);r=u
    for t in range(20*d):r,z=f4[t%4]*r-z-.04*r**5/d**4,r
    last=.032*r/sqrt(1+r*r)
    result[k]=dict(a=u,drift=v,mean=avg,rel=abs(avg/p-1),first=q[0],last=last,
      first_err=abs(q[0]/ref['initial']-1),last_err=abs(last/ref['final']-1),residual=residual)
   except ArithmeticError:result[k]=None
  rows[w]=result
  print(tag,w,'static',abs(result['static']/p-1),[(k,result[k] and (result[k]['rel'],result[k]['residual'])) for k in model])
 return rows
if __name__=='__main__':
 q={t:run(t) for t in settings}
 rows=[w for v in q.values() for w in v.values()]
 for k in ('fixed','best','all'):
  print(k,'count',sum(1 for v in rows if v[k] and v[k]['rel']<.1),'residual',sum(1 for v in rows if v[k] and v[k]['residual']<.01))
 Path('results.json').write_text(json.dumps(q,indent=1))
