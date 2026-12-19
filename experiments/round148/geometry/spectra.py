from algebra import *
from math import *
import ctypes as C,ctypes.util
from cmath import exp
zheev=C.CDLL(C.util.find_library('lapack')).zheev_
K0=.20890894205034987;eta=.41524542946407314+.04*(12*(1+K0)+.2);a0=1+eta;b0=1+1/eta
D=(a0+b0)*(a0+b0-2)/8
def eig(A):
 n=isqrt(len(A)//2);ref=C.byref;I=C.c_int;D=C.c_double
 w=(D*n)();info=I()
 zheev(b'N',b'U',ref(I(n)),A,ref(I(n)),w,(D*(6*n))(),ref(I(3*n)),(D*(3*n))(),ref(info))
 assert info.value==0
 return list(w)
def weyl(B,chi):
 A,B1,free=split(B)
 d=len(B);r=len(A[0])
 pts=list(it.product(range(5),repeat=r));n=len(pts);idx={x:i for i,x in enumerate(pts)}
 hop=[]
 for a,b in zip(A,B1):
  table=[]
  for i,x in enumerate(pts):
   j=idx[tuple((k+t)%5 for k,t in zip(x,a))]
   power=(chi*sum(y*(u+3*v)for y,u,v in zip(b,x,a)))%5
   table.append((2*(i*n+j),2*(j*n+i),exp(1j*tau*power/5)))
  hop.append(table)
 def energy(q):
  H=(C.c_double*(2*n*n))()
  for k in range(n):H[2*(k*n+k)]=2*d
  for qi,op in zip(q,hop):
   s=exp(1j*qi)
   for i,j,v in op:
    z=v*s;H[i]-=z.real;H[i+1]-=z.imag;H[j]-=z.real;H[j+1]+=z.imag
  return eig(H)
 return energy,free,n
def direct(B,chi):
 d=len(B);S=[tuple((1 if j==i else 0)*sign for j in range(d))for i in range(d)for sign in [-1,1]]
 z=(0,)*d
 path={(z,0):1}
 vals=[]
 for k in range(4):
  result={}
  for x,n in path.items():
   for y in S:
    v=group(B,x,(y,0));result[v]=result.get(v,0)+n
  path=result
  vals.append(sum(n*cos(tau*chi*c/5)for (x,c),n in path.items() if x==z))
 return vals
def phase(l):
 u=.04*l;x=a0-u;y=b0-u
 return 2*asin(.5*sqrt(u*(x+y-2+u)*(x+y+x*y)))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def dirs(d):
 return [(1.,)+(0.,)*(d-1),(0.,)*(d-1)+(1.,),(1/sqrt(d),)*d,(1/sqrt(2),-1/sqrt(2))+(0.,)*(d-2)]
def run():
 full={}
 with open('spectra.txt','w')as s,open('speeds.txt','w')as out:
  print('d form chi irrep_size radical_count gap any_gap multiplicity_at_min max_trace_error ground_splitting',file=s)
  print('d form chi refinement convention max_relative_speed2_error relative_range speed2_axis1 last diagonal difference',file=out)
  for d in range(2,7):
   for name,B in forms(d):
    for chi in (1,2):
     energy,free,n=weyl(B,chi)
     values=[]
     for idx in it.product(range(5),repeat=len(free)):
      q=[0]*d
      for i,j in zip(free,idx):q[i]=tau*j/5
      values.extend(energy(q))
     assert len(values)*n==5**d
     full[f'{d}-{name}-{chi}']={'multiplicity':n,'eigenvalues':values}
     gap=values[0]
     adj=[2*d-x for x in values]
     err=max(abs(sum(x**(j+1)for x in adj)/len(adj)-a) for j,a in enumerate(direct(B,chi)))
     assert err<1e-8 and gap>0
     print(d,name,chi,n,len(values)//n,gap,min(values),n*sum(x-min(values)<1e-8 for x in values),err,values[1]-gap,file=s,flush=True)
     for level in [1,2,4,8,16,32,64]:
      e=1/level;p=.6
      H=1+K0-K0*e**2
      l0=gap*K0*e**2
      raw=[]
      for v in dirs(d):
       q=[y*.2*e*p for y in v]
       raw.append(K0*e*e*energy(q)[0]+sum(4*H*sin(2.5*t)**2 for t in q))
      for convention in ('edge','total'):
       if convention=='total':
        fun=lambda x:(phase(x*3/d)/(.8*e))**2
        target=D*(1+K0)*3/d
       else:
        fun=lambda x:x/e**2
        target=1+K0
       u=[(fun(x)-fun(l0))/p**2 for x in raw]
       print(d,name,chi,level,convention,max(abs(x/target-1)for x in u),(max(u)-min(u))/target,*u,file=out)
 Path('spectrum.json').write_text(json.dumps(full,indent=1)+'\n')
if __name__=='__main__':run()
