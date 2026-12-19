from pathlib import Path
import array, cmath, math, json, subprocess, tempfile
from math import pi, log, sin, remainder
N=24
K=.20890894205034952
C=12*(1+K)
U=84.79318771573914
tau=.04
V=U*(1+tau*(-C+.2*log(U)-1))
delta=2*pi/5
dims=(2,3,4,5,6,9,12)
def prediction(d,b):
 t=[10,6,2,-2,-6][b]
 s=3/d
 k={1:K*s,-1:K*s,5:s,-5:s}
 pairs=[(k[x],k[t-x]) for x in k if t-x in k]
 H=20*tau**4*10**3*sum(i*i*j for i,j in pairs)/(40*V*V)
 l=4*s*(K*sin(pi/N)**2+sin(5*pi/N)**2) if d>2 else 0
 G=20*.001*tau**3*10**4*(1-l/C)*sum(i*j for i,j in pairs)/(120*U*U)
 return H,G
def analyze(exe,d,q):
 data=array.array('d',subprocess.check_output([exe,str(d),str(q)]))
 assert len(data)==36*4*N
 rows=[]
 for i in range(36):
  a,b=i//6-1,i%6-1
  def coeff(t,k):
   return 2/N*sum(data[(4*i+t)*N+n]*cmath.exp(-2j*pi*k*n/N) for n in range(N))
  z=[[coeff(t,k) for k in (1,2)] for t in range(4)]
  first=next((t for t in range(3) if min(map(abs,z[t]))>1e-10),None)
  x,y=z[2]
  angle=cmath.phase(-x*x*y.conjugate())
  guess=round(angle/delta)*3%5 if first==2 else None
  truth=q*a*b%5 if min(a,b)>=0 else None
  row=dict(a=a,b=b,truth=truth,guess=guess,first=first,early=max(abs(u) for w in z[:2] for u in w),
           min_signal=min(abs(x),abs(y)),harmonics=[[[v.real,v.imag] for v in w] for w in z])
  if truth!=None:
   H,G=prediction(d,b)
   u=cmath.exp(1j*delta*truth)
   forecast=cmath.phase(-(-H*u**-2+G*u)**2*(-H*u**4).conjugate())
   row.update(ratio=G/H,phase_error=abs(remainder(angle-2*delta*truth,2*pi)),
              angle_miss=abs(remainder(angle-forecast,2*pi)),pred=round(forecast/delta)*3%5,
              G_error=abs(z[3][0]/(G*u)-1))
  rows.append(row)
 active=[r for r in rows if r['truth']!=None]
 stats=dict(correct=sum(r['truth']==r['guess'] for r in active),
            predicted=sum(r['pred']==r['guess'] for r in active),
            blank=sum(r['first']==None and r['truth']==None for r in rows),
            first2=sum(r['first']==2 for r in active),
            early=max(r['early'] for r in rows),min_signal=min(r['min_signal'] for r in active))
 for k in ('angle_miss','phase_error','G_error','ratio'):
  stats[k]=max(r[k] for r in active)
 print(d,q,*stats.values(),flush=True)
 return dict(d=d,q=q,stats=stats,rows=rows)
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/product'
  subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','product.cpp','-o',exe],check=True)
  all_cases=[analyze(exe,d,q) for d in dims for q in [1,-1,0]]
 Path('product.json').write_text(json.dumps(all_cases,indent=1)+'\n')
