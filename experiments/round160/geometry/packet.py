from check import *
examples={'axis3':(3,'100'),'mixed3':(3,'120'),'axis5':(5,'100001'),'pair5':(5,'100002'),'dense5':(5,'112224')}
def constants(B,W):
 d=len(B);E=[band(B,k,W)[0] for k in range(1,5)]
 def sq(k,p,v,r):
  e=1/r;q=[.2*e*p*x for x in v]
  L=3/d*(sp.K0*e**2*E[k-1](q)[0]+4*(1+sp.K0-sp.K0*e**2)*sum(sin(2.5*x)**2 for x in q))
  return (sp.phase(L)/(.8*e))**2
 return sq
def loop(B):
 d=len(B)
 errs=[]
 for s in range(1,5):
  Bs=[[s*x%5 for x in r] for r in B]
  def measure(a,b,z):
   x=(tuple(range(d)),z)
   for i,t in [(0,a),(1,b),(0,-a),(1,-b)]:
    x=alg.group(Bs,x,(tuple(t*(i==j)%5 for j in range(d)),0))
   assert x[0]==tuple(range(d))
   return [exp(1j*tau*(k*pow(s,-1,5)%5)*(x[1]-z)/5)for k in range(1,5)]
  unit=measure(1,1,0)
  for a,b,z in it.product(range(5),repeat=3):
   obs=measure(a,b,z)
   for x,y in zip(obs,unit):
    diff=[abs(x-y**j) for j in range(5)]
    assert diff.index(min(diff))==a*b%5
    errs.append(min(diff))
 return len(errs),max(errs)
def packet(sq,v,r):
 rows=[]
 for i in range(-100,101):
  p=tau*i/256
  if abs(p-.6)>8*.18:continue
  w=exp(-.5*((p-.6)/.18)**2).real
  rows.append((w,[sqrt(sq(k,p,v,r))for k in range(1,5)]))
 norm=sum(w for w,_ in rows)
 def score(t,label):
  return sum(w*abs(sum(exp(1j*(tau*k*label/5-u*t))for k,u in enumerate(freq,1))/4)**2 for w,freq in rows)/norm
 return [score(40,0),min(score(t,0)for t in range(0,41,2)),max(score(40,j)for j in range(1,5)),
         max(max(f)-min(f)for w,f in rows)]
def emit(out,*x):
 print(*(format(u,'.10g') if isinstance(u,float) else u for u in x),file=out)
with open('examples.txt','w')as out, open('speeds.txt','w')as speeds, open('packets.txt','w')as packets:
 print('name perturb delta gap1 gap2 split min_internal_separation min_multiplicity_reduced loop_n loop_error',file=out)
 print('name refinement max_relative_secant_error max_direction_range max_same_p_chi_spread',file=speeds)
 print('name perturb delta refinement F40 Fmin_even wrong_max40 max_abs_frequency_split',file=packets)
 for name,(d,v) in examples.items():
  B=matrix(d,list(map(int,v)))
  count,err=loop(B)
  axis=[0,-2/sqrt(5),1/sqrt(5)] if name=='mixed3' else [0]*(d-1)+[1]
  for perturb,delta in [('unit',0)]+list(it.product(['group','single','ramp'],[.01,.1])):
   W=[1+delta*({'unit':0,'group':i>0 if name=='mixed3' else i<d-1,'single':i==int(name=='mixed3'),'ramp':2*i/(d-1)-1}[perturb]) for i in range(d)]
   vals=[tile(B,k,W)for k in [1,2]]
   assert all(abs(a[0]-b)<1e-9 for a,b in vals)
   a,b=[z[0] for z,g in vals]
   sep=min(next(x-z[0] for x in z if x>z[0]+1e-9)for z,g in vals)
   mult=min(sum(x<z[0]+1e-9 for x in z)for z,g in vals)
   emit(out,name,perturb,delta,a,b,abs(a-b),sep,mult,count,err)
   sq=constants(B,W)
   if not delta:
    dirs=[[int(i==j)for j in range(d)] for i in range(d)]+sp.dirs(d)[2:]+[axis]
    target=sp.D*(1+sp.K0)*3/d
    for r in [1,8,32,128]:
     x=[[(sq(k,.6,u,r)-sq(k,0,u,r))/(.36*target) for u in dirs]for k in range(1,5)]
     emit(speeds,name,r,max(abs(a-1)for row in x for a in row),max(max(row)-min(row)for row in x),max(max(row)-min(row)for row in zip(*x)))
   if delta==0 or (delta==.1 and perturb!='ramp'):
    for r in [8,64]:
     emit(packets,name,perturb,delta,r,*packet(sq,axis,r))
