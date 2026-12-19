from pathlib import Path
from array import array
from decimal import Decimal as D,localcontext
from acquire import cases
import json,math
L=84
def get(case,ext):
 f=Path('samples')/(''.join(map(str,case))+'.'+ext)
 return array('d',f.read_bytes())
def profile(case):
 u=get(case,'bin')
 assert len(u)==2*L*25
 return [[u[i+j:i+j+L] for i in range(0,len(u),2*L)] for j in (0,L)]
def score():
 X={k:profile(k) for k in cases()}
 out=[]
 for b in range(1,5):
  for a in range(1,5):
   for k in range(1,5):
    a2=(a-k*a*pow(b,-1,5))%5
    pred=1+min((min(15+x,20-x)+1)//2 for x in [a,a2])
    m,u=X[a,b,a*k%5]
    n,v=X[a2,b,0]
    diff=lambda x,y:[max(abs(a-b) for a,b in zip(z,w)) for z,w in zip(x,y)]
    gap=diff(m,n);naive=diff(u,v)
    error=[max(abs((a-b)-(c-d)) for a,b,c,d in zip(z,w,r,s)) for z,w,r,s in zip(m,n,u,v)]
    out.append(dict(b=b,a=a,k=k,a2=a2,pred=pred,first=next((t for t,x in enumerate(gap) if x),None),
     contact=gap[pred],gap=gap,naive=naive,error=error))
 return out
def summary(rows):
 for key in ['contact','pred','first']:
  print(key,min(r[key] for r in rows),max(r[key] for r in rows))
 print('pass',sum(r['pred']==r['first'] for r in rows))
 for t in range(7,25):
  ys=[r['gap'][t] for r in rows]
  print(t,'%.4g %.4g %.4g %.4g'%(min(ys),max(ys),max(r['naive'][t] for r in rows),max(r['error'][t] for r in rows)))
 for i in [15,12,9,6,3]:
  z=[next((t for t,h in enumerate(r['gap']) if h>10**(-i)),None) for r in rows]
  print(i,{str(k):z.count(k) for k in sorted(set(z),key=str)})
def high(case,profiles):
 with localcontext() as c:
  c.prec=56
  def f(x):
   return D('.004')*x*max(D('1e-100'),x*x).ln() if x else D(0)
  a,b,j=case
  first=1+(min(15+a,20-a)+1)//2
  vals=profiles[case][0][first]
  i=max(range(L),key=lambda i:abs(vals[i]))
  z=get(case,'sites')
  def calc(w,u,v,t):
   u,v,t=map(D,[u,v,t])
   return (f(u+v+t)-f(u+t)-f(u+v)+f(u))/5
  h=sum(calc(*z[l:l+4]) for l in range(0,len(z),4) if int(z[l])==i)
  return dict(case=case,tick=first,i=i,measured=vals[i],wide=float(h),err=abs(vals[i]/float(h)-1))
if __name__=='__main__':
 rows=score();summary(rows)
 prof={k:profile(k) for k in cases()}
 checks=[high(c,prof) for c in cases()]
 print('wide',max(r['err'] for r in checks))
 Path('results.json').write_text(json.dumps(dict(rows=rows,checks=checks),indent=2))
