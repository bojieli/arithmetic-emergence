"""Third variation on the staggered branch. Uses Python standard library and C++17."""
import math as m, cmath, subprocess, tempfile, json
from pathlib import Path
from functools import cache
pi=m.pi
dt=.2
K=.20890894205034952
C=12*(1+K)
A,B=84.79318771573914,35.209983648649875
U=[A,B,-B,-A,-A,-B,B,A]
D=[.8-.2*m.log(abs(u)) for u in U[:4]]
e=[1,1-dt*dt*D[0]]
e+=e[::-1]
def solve(a):
 a=[list(row) for row in a]
 n=len(a)
 for i in range(n):
  k=max(range(i,n),key=lambda k:abs(a[k][i]))
  a[i],a[k]=a[k],a[i]
  assert abs(a[i][i])>1e-12
  a[i]=[v/a[i][i] for v in a[i]]
  for k in range(n):
   if k!=i:a[k]=[v-a[k][i]*w for v,w in zip(a[k],a[i])]
 return [r[-1] for r in a]
def disp(k):
 return 4*(m.sin(2.5*k)**2+K*m.sin(.5*k)**2)
def pot(n,x):
 return 4*K*m.sin(pi*n*x/5)**2
@cache
def modes(n):
 # Even x basis (x=0, ±1, ±2) normalized with square root multiplicities.
 d=[2*K,2*K+pot(n,1),K+pot(n,2)]
 off=[-m.sqrt(2)*K,-K]
 def columns(t):
  x=(t-d[0])/off[0]
  y=((t-d[1])*x-off[0])/off[1]
  return x,y,(t-d[2])*y-off[1]*x
 roots=[]
 for i in range(-1,200):
  a,b=i*.01,(i+1)*.01
  if columns(a)[-1]*columns(b)[-1]<=0:
   r=root(lambda t:columns(t)[-1],a,b)
   x,y,_=columns(r)
   norm=m.sqrt(5/(1+x*x+y*y))
   g=norm/m.sqrt(2)
   roots.append((r,[norm,g*x,g*y,g*y,g*x]))
 assert len(roots)==3
 return roots
def root(f,a,b):
 y=f(a)
 assert y*f(b)<=0
 for j in range(65):
  x=(a+b)/2
  if y*f(x)>0:a=x
  else:b=x
 return (a+b)/2
def theta(l,full=False):
 a,b,c,d=1.,0.,0.,1.
 for v in D:
  t=2-dt*dt*(l+v)
  a,b,c,d=t*a-c,t*b-d,a,b
 ang=m.acos(max(-1,min(1,(a+d)/2)))
 if not full:return ang
 z=(cmath.exp(1j*ang)-a)/b
 w=[z,1.]
 for v in D:
  w.append((2-dt*dt*(l+v))*w[-1]-w[-2])
 return ang,w
def gap(k,i,j,q=0,twist=1):
 return 2*theta(modes(twist)[i][0]+disp(k))-theta(modes(2*twist)[j][0]+disp(2*k-q))
def resonances(i,j,q=0,twist=1):
 f=lambda k:gap(k,i,j,q,twist)
 a=0
 for u in range(1,4097):
  b=u*pi/4096
  if f(a)*f(b)<0:yield root(f,a,b)
  a=b
def source(k,i,j,q=0,twist=1):
 lo=modes(twist)[i]
 hi=modes(2*twist)[j]
 h=2*k-q
 ta,ma=theta(lo[0]+disp(k),True)
 tb,mb=theta(hi[0]+disp(h),True)
 a=[[x*z for x in lo[1]] for z in ma]
 b=[[x*z.conjugate() for x in hi[1]] for z in mb]
 # Bilinear terms at (2, 2k) and (-1, k-h), with h=2k-q.
 def med(f,g,wave,charge,ang,mult):
  T=-cmath.exp(1j*ang)
  mat=[]
  for t in range(4):
   for x in range(5):
    row=[0j]*21
    f0=5*t+x
    row[f0]=C+D[t]-disp(wave)-pot(charge*twist,x)-2*K-2/dt**2
    for s in [-1,1]:
     row[5*t+(x+s)%5]+=K
     tt=t+s
     row[(tt%4)*5+x]+=T**(tt//4)/dt**2
    row[-1]=mult*.1*f[t+1][x]*g[t+1][x]/U[t]
    mat.append(row)
  w=solve(mat)
  return [[z/T for z in w[-5:]]]+[w[x:x+5] for x in range(0,20,5)]
 aa=med(a,a,2*k,2,2*ta,1)
 ab=med(a,b,k-h,-1,ta-tb,2)
 direct,viaaa,viaab=0j,0j,0j
 hist=[0j]*4
 for t in range(4):
  for x in range(5):
   X,Y=a[t+1][x],b[t+1][x]
   p=e[t]/20
   hist[t]+=(-.2*X*X*Y/U[t]**2+.4*(aa[t+1][x]*Y+ab[t+1][x]*X)/U[t])/5
   direct+=-.2*p*X*X*Y/U[t]**2
   viaaa+=.4*p*aa[t+1][x]*Y/U[t]
   viaab+=.4*p*ab[t+1][x]*X/U[t]
 return [direct,viaaa,viaab],(a,b,aa,ab),[ta,tb],hist
def survey():
 for i in range(3):
  for j in range(3):
   for k in resonances(i,j):
    z,arr,ang=source(k,i,j)
    print(i,j,'%.9f'%k,*['%.4g'%w for w in (2*pi/k,*ang,*map(abs,z),abs(sum(z)))])
def record(k,q=0,i=0,j=2,twist=1):
 parts,_,ang,_=source(k,i,j,q,twist)
 return dict(i=i,j=j,k=k,q=q,twist=twist,phases=ang,gap=2*ang[0]-ang[1],
      terms=parts,coef=sum(parts),magnitude=abs(sum(parts)),
      response=abs(sum(parts))/(disp(q)*sum(r*r for r in e)/4) if q else None)
def evolve(exe,n=36,m1=1,amp=.01,phase=0,s1=1,s2=1,twist=1,carrier=1,charge=1,correct=1,blocks=(16,64),qi=0):
 k=2*pi*m1/n
 q=2*pi*qi/n
 parts,sets,ang,hist=source(k,0,2,q,carrier)
 a,b,aa,ab=sets
 phi=cmath.exp(-1j*phase)
 v=[]
 for t in (0,1):
  for w in range(n):
   for x in range(5):
    for z in range(5):
     ang0=k*w+2*pi*z*charge/5
     R=cmath.exp(1j*ang0)
     P=phi*cmath.exp(1j*q*w)
     # b stores the conjugate second wave.
     lin=(s1*a[t][x]*R+s2*b[t][x]*P*R**-2).real
     quad=(s1*s1*aa[t][x]*R**2+s1*s2*ab[t][x]*P/R).real
     for s in [1,-1]:v.append(2*amp*(lin+amp*s*correct*quad))
 data=f'{n} {twist} {max(blocks)} {qi}\n'+' '.join(map(str,v))
 proc=subprocess.check_output([exe],input=data,text=True).splitlines()
 ans=[]
 delta=2*ang[0]-ang[1]
 for N in blocks:
  src,wr,vr,vi=[float(f)/amp**3 for f in proc[N-1].split()]
  if qi:
   assert s1==s2==twist==charge==1 and phase==0
   prev,cur=0j,0j
   for t in range(4*N):
    f=hist[t%4]*cmath.exp(1j*delta*(t//4))
    prev,cur=cur,(2-dt**2*(D[t%4]+disp(q)))*cur-prev+dt**2*f
   measured=complex(vr,vi)
   approx=2*sum(parts)/(disp(q)*sum(x*x for x in e)/4)
   ans.append(dict(blocks=N,measured=measured,expected=cur,approx=approx,q=q,lam=disp(q),
       relative=abs(measured/cur-1),approx_err=abs(measured/approx-1),angle=N*theta(disp(q))))
   continue
  valid=(charge*twist%5 in (carrier%5,(-carrier)%5)) and correct
  expected=(s1*s1*s2*sum(parts)*phi*sum(cmath.exp(1j*t*delta) for t in range(N))/N).real if valid else None
  ans.append(dict(blocks=N,observed=src,wronskian=wr,expected=expected,
      relative=abs(src/expected-1) if expected and abs(expected)>1e-11 else None))
 return dict(n=n,qi=qi,m=m1,amp=amp,phase=phase,s1=s1,s2=s2,twist=twist,carrier=carrier,charge=charge,correct=correct,delta=delta,windows=ans)

def loops(exe,n,m1,rev=0,both=0,twist=1,first=1,second=1):
 amp=.01
 q=2*pi/n
 M=round(pi/theta(disp(q)))
 _,sets,_,_=source(q*m1,0,2,q,1)
 a,b,_,_=sets
 init=' '.join(f'{s.real} {s.imag}' for t in range(2) for x in range(5) for s in (a[t][x],b[t][x]))
 rows=[]
 for i in range(5):
  for j in range(5):
   data=f'{n} {twist} {M} -1\n{m1} {amp} {i} {j} {rev} {both} {first} {second}\n'+init
   proc=subprocess.check_output([exe],input=data,text=True).splitlines()
   _,_,vr,vi=[float(f)/amp**3 for f in proc[-1].split()]
   v=complex(vr,vi)
   err=[abs(cmath.phase(-v*cmath.exp(-4j*pi*r/5))) for r in range(5)]
   read=err.index(min(err)) if abs(v)>1e-5 else None
   prod=(i*j)%5
   expect=(prod*twist*(1-2*rev)*(1-both))%5
   rows.append(dict(a=i,b=j,amplitude=v,read=read,expected=expect,error=err[expect],product=prod))
 return dict(n=n,m=m1,epsilon=amp,blocks=M,twist=twist,reverse=rev,both=both,first=first,second=second,
    min_amp=min(abs(r['amplitude']) for r in rows),max_amp=max(abs(r['amplitude']) for r in rows),
    max_err=max(r['error'] for r in rows),distinct=len(set(r['amplitude'] for r in rows)),
    num_expected=sum(r['read']==r['expected'] for r in rows),
    num_products=sum(r['read']==r['product'] for r in rows),num_blank=sum(r['read']==None for r in rows),rows=rows)
def arithmetic(exe):
 out=[]
 for kw in [{},{'rev':1},{'both':1},{'twist':0},{'first':0},{'second':0},{'n':838,'m1':22}]:
  d=loops(exe,**({'n':228,'m1':5}|kw))
  print(kw,*[d[k] for k in ['min_amp','max_amp','max_err','distinct','num_expected','num_products','num_blank']],flush=True)
  out.append(d)
 return out
def alias_order(n,p):
 if n%5==0:return "No alias by translation"
 for d in range(1,2*n+1,2):
  for r in range(-d,d+1):
   for s in (d-abs(r),abs(r)-d):
    if (r+2*s)%5==0 and (p*r+(2*p-1)*s-1)%n==0 and (r-2)%5:
     return dict(degree=d,r=r,s=s)
 raise ValueError('No alias found within search')
def main():
 out=dict(modes=[modes(t) for t in range(3)],e=e)
 out['resonances']=[record(k,i=i,j=j,twist=t) for t in [1,0,2] for i in range(3) for j in range(3) for k in resonances(i,j,twist=t)]
 out['near']=[record(next(resonances(0,2,q=q)),q=q) for q in [-1e-2,-1e-3,-1e-4,1e-4,1e-3,1e-2]]
 k=out['resonances'][0]['k']
 out['gap_derivative']=(gap(k+1e-6,0,2)-gap(k-1e-6,0,2))/2e-6
 out['gap_bracket']=[gap(r,0,2) for r in (.17295,.17296)]
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/direct'
  subprocess.run(['c++','-std=c++17','-O3','direct.cpp','-o',exe],check=True)
  settings=[dict(amp=x) for x in [.1,.01,.001]]+[dict(phase=pi),dict(phase=pi/2),dict(s1=0),dict(s2=0),
     dict(twist=0,carrier=0),dict(twist=0),dict(twist=2),dict(twist=2,charge=3),dict(correct=0),
     dict(n=400,m1=11),dict(blocks=(512,1024,2048)),dict(amp=.001,blocks=(512,1024,2048))]
  out['uniform']=[evolve(exe,**kw) for kw in settings]
  pairs=[(122,2),(228,5),(440,11),(838,22)]
  out['alias']={n:alias_order(n,p) for n,p in pairs}
  out['wave']=[evolve(exe,n=n,m1=p,amp=amp,qi=1,blocks=[round(pi/theta(disp(2*pi/n)))],correct=cc)
       for n,p in pairs for amp,cc in [(.01,1),(.03,1),(.01,0)]]
  out['loops']=arithmetic(exe)
  out['exact']=loops(exe,440,11)
  ref=out['exact']['rows'][0]['amplitude']
  out['exact']['max_residual']=max(abs(row['amplitude']/ref-cmath.exp(4j*pi*row['product']/5)) for row in out['exact']['rows'])
  print('Worst corrected half-cycle fractional discrepancy',max(case['windows'][0]['relative'] for case in out['wave'] if case['correct']))
  print('Exact translation check, relative',out['exact']['max_residual'])
 Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False,default=lambda z:[z.real,z.imag])+'\n')
if __name__=='__main__':main()
