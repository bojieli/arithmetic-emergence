from pathlib import Path
import numpy as np
s=Path('../../round1799/sensor/remote.py').read_text()
exec(s[s.index('def maximum'):s.index('def sample')])
import sys
case=sys.argv[1]
n=int(case[0])
stride=int(sys.argv[2])
lag=256//stride
t=np.arange(19201)[::stride]*.125
mask=(t>=100)&(t<=2300)
T=t[mask]
for h in ['.125']:
 for e in ['.02','-.02']:
  for site in [0,1,2]:
   ys=[];rs=[];ok=True;lowest=1.;ret=1.;drift=0
   for scale in ['1.25','1.5']:
    for amp in ['0',e]:
     tag=case+'-'+scale+'-'+amp+'.txt'
     a=np.loadtxt('phase-'+tag)[::stride]
     if case=='60' and stride==4:
      b=np.loadtxt('../../round1806/level/phase-'+scale+'-.125-'+amp+'.txt')
      assert np.array_equal(a,b),np.max(abs(a-b))
     d=np.loadtxt('run-'+tag)
     assert np.array_equal(a[:,0],t) and np.array_equal(d[:,0],np.arange(301)*8)
     drift=max(drift,np.max(abs(d[:,1])))
     ret=min(ret,d[:,4:].min())
     z=a[:,1+site*4:5+site*4:2]+1j*a[:,2+site*4:6+site*4:2]
     p=np.unwrap(np.angle(z),axis=0)
     low=np.min(abs(z/z[0]))
     lowest=min(lowest,low)
     ok &= np.diff(p,axis=0).min()>0 and np.diff(p,axis=0).max()<np.pi and low>.05 and drift<=1e-5 and np.max(abs(d[:,2:4]))<.001 and ret>=.5
     if amp=='0':base=p
     else:
      for k in (0,1):
       ok &= p[mask,k].min()>=base[0,k] and p[mask,k].max()<=base[-1,k]
       rs.append(a[mask,-1] if site==2 else np.full_like(T,10*site))
       ys.append(np.interp(p[mask,k],base[:,k],t))
   def F(x):return x+float(e)*576*np.maximum(0.,1-((x-1200)/576)**2)**n/(2*n/np.sqrt(2*n-1)*((2*n-2)/(2*n-1))**(n-1))
   r=np.column_stack(rs)/np.sqrt(.95/4)
   C=(F(T[:,None]+r)+F(T[:,None]-r))/2
   Y=np.column_stack(ys)
   Y-=Y[:1].copy()
   C-=C[:1].copy()
   err=Y-C
   rates=max(maximum(x,c,lag)[0] for x,c in zip(err.T,C.T))
   pairs=max(maximum(Y[:,k]-Y[:,l],.5*(C[:,k]+C[:,l]),lag)[0] for k in range(4) for l in range(k))
   central=F(T)-F(T[0])
   cm=max(maximum(y-central,central,lag)[0] for y in Y.T)
   spread=np.ptp(Y,axis=1).max()
   print(case,.125*stride,e,site,ok,ok and max(pairs,rates)<=500 and max(spread,abs(err).max())<=.05,*[round(float(v),7) for v in [lowest,ret,rates,pairs,abs(err).max(),spread,cm,abs(Y-central[:,None]).max(),r.min()*np.sqrt(.95/4),r.max()*np.sqrt(.95/4)]],drift)
