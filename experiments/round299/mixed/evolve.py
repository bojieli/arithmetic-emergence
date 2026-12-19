from dispersion import *
def coefficients(s,kind):
 def get(i,k):
  if kind=='none' or (kind=='self'and k not in s.ab[i]):return zero
  return witness(s,i,k)[0]
 return tuple(tuple(get(i,k)for k in range(3))for i in range(3))
def terms(s,coef,U,x):
 source=[];f=[0j]*3
 for (a,b),Vs,W in zip(s.ab,coef,metric(U)):
  m=x[a]*conj(x[b])
  source.append(total(vector(v,m*abs(z)**2)for v,z in zip(Vs,x)))
  for j,(v,z)in enumerate(zip(Vs,x)):
   c=inner(W,v)
   f[a]+=conj(c)*x[b]*abs(z)**2
   f[b]+=c*x[a]*abs(z)**2
   f[j]+=2*(c*m).real*z
 return tuple(source),tuple(f)
def adjust(s,S):
 first=[];second=[]
 for val,d,L in zip(S,s.d,s.L):
  T=unpack(val);v=T[0][1:]
  U=right(d,(0j,*v),zero)
  first.append(tuple(T[0][0]/L if j==0 else (0j if i==0 else a+b)for (i,j),a,b in zip(idx,val,U)))
  second.append((T[0][0]/L,)+(0j,)*9)
 return tuple(first),tuple(second)
def trajectory3(s,g,kind,compatible,case="+",rad=False):
 x,V,_=s.prepare(case,rad)
 co=coefficients(s,kind)
 old=x(-1);now=x(0);prev=scale(V(-1),g);U=scale(V(0),g)
 if compatible:
  b=s.bstar(x,lambda n:metric(V(n)),0)
  dy=lambda n: vector(b,(1 if n else 0)/s.w)
  corr=combine(s.B(x,dy,0),terms(s,co,V(0),now)[0])
  a,c=adjust(s,corr)
  prev=combine(prev,a,g**3);U=combine(U,c,g**3)
 S=[];C=[];res=0
 for n in range(33):
  P,Q=metric(prev),metric(U)
  extra,f=terms(s,co,U,now)
  W=lambda i:P if i<0 else Q
  free=plus(plus(vector(now,s.z),old,-1),f,g**3/s.w)
  nxt=free
  for _ in range(8):
   y=plus(free,s.bstar(lambda t:(old,now,nxt)[t+1],W,0),g/s.w)
   residual=norm(plus(y,nxt,-1));nxt=y
  assert residual<1e-13
  src=combine(s.source(now,nxt),extra,g*g)
  T=tuple(plus(plus(vector(a,2-L),b,-1),c,g)for a,b,c,L in zip(U,prev,src,s.L))
  S.append(src);C.append(tuple(divergence(a,b,c,d)for a,b,c,d in zip(prev,U,T,s.d)))
  old,now,prev,U=now,nxt,U,T
 return max(vmax(s.D(lambda t:S[t],n)) for n in range(1,32)),max(map(vmax,C))
def derivative(s):
 co=coefficients(s,'all');x,V,_=s.prepare('+');U=V(0);X=x(0)
 dX=(.4-.2j,.7+.1j,-.1+.6j);Z=scale(U,1j+.1)
 S,b=terms(s,co,U,X)
 def a(t,w):return actionprod(metric(w),terms(s,co,w,t)[0])
 def p(h):return a(plus(X,dX,h),U)
 return max(abs((p(-2)-8*p(-1)+8*p(1)-p(2))/12-inner(dX,b).real),abs((a(X,combine(U,Z))-a(X,combine(U,Z,-1)))/2-actionprod(metric(Z),S)))
if __name__=='__main__':
 cases=[System(r,e,triangle=True)for r in range(3)for e in (1.,.25)]
 err=max(map(derivative,cases))
 print('max_variation_error',err);assert err<1e-8
 print('g original_D_over_g2 self_D_over_g2 total_D_over_g2 total_D_over_g4 unadjusted_C_over_g3 adjusted_C_over_g3 adjusted_C_over_g5')
 for g in (.006,.003,.0015,.00075):
  worst=[0.]*7
  for s in cases:
   o,_=trajectory3(s,g,'none',False)
   self,_=trajectory3(s,g,'self',False)
   _,c0=trajectory3(s,g,'all',False)
   d,c=trajectory3(s,g,'all',True)
   worst=list(map(max,worst,[o/g**2,self/g**2,d/g**2,d/g**4,c0/g**3,c/g**3,c/g**5]))
  print(g,*['%.9g'%x for x in worst])
 print('held_out_case radiation_on_first_two g max_original_D_over_g2 max_repaired_D_over_g2')
 for c,r in [('-',False),('+',True),('mix',False),('mix',True)]:
  for g in (.006,.0015):
   A=[max(trajectory3(s,g,k,False,c,r)[0]/g**2 for s in cases)for k in ('none','all')]
   print(c,int(r),g,*['%.9g'%v for v in A])
