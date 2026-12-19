from model import *
def evolve(s,x,V,g,active,N=12):
 # Direct scalar solve. Freeze the inactive coupling, leaving its free tensor unmeasured.
 old=x(-1);now=x(0);prev=scale(V(-1),g);U=scale(V(0),g)
 S=[];C=[];res=0
 def selected(t):return tuple(a if j in active else zero for j,a in enumerate(metric(t)))
 for n in range(N+1):
  P,Q=selected(prev),selected(U)
  def W(i):return P if i<0 else Q
  free=plus(vector(now,s.z),old,-1)
  nxt=free
  for _ in range(8):
   force=s.bstar(lambda t: (old,now,nxt)[t+1],W,0)
   y=plus(free,force,g/s.w)
   residual=norm(plus(y,nxt,-1));nxt=y
  assert residual<1e-13
  src=s.source(now,nxt)
  T=tuple(plus(plus(vector(a,2-L),b,-1),c,g if j in active else 0.) for j,(a,b,c,L)in enumerate(zip(U,prev,src,s.L)))
  S.append(src);C.append(tuple(divergence(a,b,c,d)for a,b,c,d in zip(prev,U,T,s.d)))
  old,now,prev,U=now,nxt,U,T
 D=[s.D(lambda i:S[i],n)for n in range(1,N)]
 for n in range(1,N):
  for j in active:
   res=max(res,norm(plus(plus(plus(C[n+1][j],C[n][j],s.L[j]-2),C[n-1][j]),D[n-1][j],-g)))
 return D,res
def obs(s,x,V):
 W=cache(lambda n:metric(V(n)))
 C,b,y=peak(s,x,W)
 mixed=[];self=[];isolated=[]
 # Independent directional differences of the matter action, evaluated only on hard drivers.
 for j in (0,1):
  wk=mask(W,j);a=cache(lambda n:s.numerical(x,wk,n))
  isolated.append([s.M(x,a,n) for n in range(1,12)])
 mixed=[(v[0],u[1])for u,v in zip(*isolated)]
 self=[(u[0],v[1])for u,v in zip(*isolated)]
 # Independent second-order scalar history, including kick at n=0.
 U=[(0j,)*3,(0j,)*3]
 for n in range(13):U.append(plus(plus(vector(U[-1],s.z),U[-2],-1),b(n),1/s.w))
 B=cache(lambda n:s.B(x,lambda t:U[t+1],n))
 checks=[0.]*6
 for n in range(1,12):
  J=s.M(x,b,n)
  row=[norm(plus(b(n),s.numerical(x,W,n),-1)),vmax(combine(J,s.D(B,n),-1)),vmax(combine(J,s.D(C,n))),
       vmax(combine(J,combine(mixed[n-1],self[n-1]),-1)),vmax(s.D(V,n)),vmax(s.D(cache(lambda m:s.source(x(m),x(m+1))),n))]
  checks=list(map(max,checks,row))
 return mixed,self,checks
def stationary(s,x):
 # Prediction using only the two positive free vertices and the mixed sign vertices of the measured transfer.
 from cmath import exp
 t=exp(-1j*s.t);D=t-conj(t);X=x(0)
 def flow(j):
  p=s.info[j][0][4]
  return inner(p,rev(p)).real/s.L[j]
 out=[]
 for j in range(2):
  k=1-j
  F=s.F[j];P=unpack(s.info[j][0][4])[0];Q=unpack(force(F,(1,conj(t)),(1,t)))[0]
  c=X[0]*conj(X[j+1])*abs(X[k+1])**2*flow(k)/(s.w*D)
  out.append(tuple(c*(p-q*(1 if i==0 else t*t)) for i,(p,q)in enumerate(zip(P,Q))))
 return tuple(out)
def run():
 G=(.006,.003,.0015)
 check=[0.]*6;st=0;gap=1e12;rows={g:[0.]*4 for g in G}
 with open('panels.txt','w')as out:
  print('r eps signs TT max_self max_mixed max_longitudinal_mixed max_mixed_time',file=out)
  for r in (0,1,2):
   for e in (1.,.25):
    s=System(r,e)
    for case in ('+','-','mix'):
     for rad in (False,True):
      x,V,small=s.prepare(case,rad);gap=min(gap,small)
      mix,self,res=obs(s,x,V)
      check=list(map(max,check,res))
      long=max(abs(dot(q[1:],d))/norm(d) for v in mix for q,d in zip(v,s.d))
      time=max(abs(q[0])for v in mix for q in v)
      vals=[max(map(vmax,self)),max(map(vmax,mix)),long,time]
      print(r,e,case,int(rad),*['%.10g'%v for v in vals],file=out)
      if not rad and case=='+':
       st=max(st,max(vmax(combine(stationary(s,x),v,-1))for v in mix))
      for g in G:
       full,rec=evolve(s,x,V,g,(0,1))
       lone=[evolve(s,x,V,g,(j,))[0]for j in (0,1)]
       for n,(F,M,H) in enumerate(zip(full,mix,self)):
        measured=tuple(vector(plus(row,lone[j][n][j],-1),1/g**2) for j,row in enumerate(F))
        vals=[vmax(measured),vmax(combine(measured,M,-1)),vmax(combine(scale(F,1/g**2),combine(M,H),-1)),rec]
        rows[g]=list(map(max,rows[g],vals))
 print('min_abs_denominator %.9g max_stationary_formula_error %.9g'%(gap,st))
 print('matter_derivative linearized_history corrected_div mixed_decomposition free_tensor_div free_source_div')
 print(*['%.9g'%v for v in check])
 print('g max_scaled_mixed error_scaled_mixed error_scaled_total tensor_recurrence')
 for g in G:print(g,*['%.10g'%x for x in rows[g]])
 assert max(check+[st])<1e-8 and rows[G[0]][1]>12*rows[G[-1]][1]
if __name__=='__main__':run()
