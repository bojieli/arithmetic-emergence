import math,json
from pathlib import Path
import cert
def make_nodes(n,t):
 out=[]
 for i in range(n+2):
  a,b=0.,math.pi
  for _ in range(55):
   x=(a+b)/2
   phase=(n+1)*x+2*math.atan2(t*math.sin(x),1-t*math.cos(x))
   if phase<i*math.pi:a=x
   else:b=x
  out.append(round(cert.DEN*(1+math.cos(x))/2))
 return sorted(out)
def trace(l,phi):
 a,b=84.79318771573914,35.209983648649875
 eta=1+.04*(-.8+.2*math.log(a))
 i,j,k,z=1.,0.,0.,1.
 for u,g in zip((a,b,b,a),(1,eta,eta,1)):
  f=2+.04*(-.8+.2*math.log(u)-l+2*phi*l*g*2/(1+eta))
  i,j,k,z=f*i-k,f*j-z,i,j
 return math.acos((i+z)/2)
def check(x):
 l=x.mid()
 def odd(h):return (trace(l,-h)-trace(l,h))/(2*h*trace(l,0))
 q=(4*odd(1e-6)-odd(2e-6))/3
 exact=1/cert.target(x).mid()**2
 return dict(l=l,fd=q,analytic=exact,error=q/exact-1)
def conservative(x):
 # exact decimal string with 23 decimal places, rounded down
 y=x.l*10**23//cert.W;return f'{y//10**23}.{y%10**23:023}'
def main():
 tests=[]
 for name,base in [('full',cert.lo),('upper',cert.sub)]:
  xi=(2*cert.edge-base-cert.hi)/(cert.hi-base)
  rate=xi+(xi*xi-1).sqrt()
  print(name,'rate',rate.mid())
  widths=[]
  for n in (1,2,4,8,16,32):
   rows=[]
   for t in [k/40 for k in range(39)]+[1/rate.mid()]:
    nodes=make_nodes(n,t)
    ratio,linear=cert.bound(base,nodes)
    rows.append(dict(t=t,nodes=nodes,certified=conservative(ratio),linear=conservative(linear)))
   win=max(rows,key=lambda r:r['certified'])
   print(n,win['t'],win['certified'],'ordinary',rows[0]['certified'])
   widths.append(dict(n=n,ordinary=rows[0],selected=win))
  controls=[check(base+(cert.hi-base)*k/8) for k in range(9)]
  assert max(abs(r['error']) for r in controls)<1e-7
  tests.append(dict(interval=name,left=base.mid(),right=cert.hi.mid(),edge=cert.edge.mid(),rho=rate.mid(),widths=widths,transfer=controls))
 Path('results.json').write_text(json.dumps(tests,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()
