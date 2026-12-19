from audit import *
def repairunit(t,d):
 # Source vector per unit scalar recoil coefficient, including 1/w via pairforce evaluation on R P / |P|².
 v,_=pairforce(t,vector(rev(t[4]),1/inner(t[4],t[4])))
 v=v[1:];L=dot(d,d);dv=dot(d,v)
 return tuple(0j if i*j==0 else (1 if i==j else sqrt(2))*1j*((d[i-1]*v[j-1]+d[j-1]*v[i-1])/L-d[i-1]*d[j-1]*dv/L**2)for i,j in idx)
def chi(t,A,U):
 P=t[4]
 return plus(vector(A,inner(P,rev(U))),vector(P,inner(A,rev(U))))
def targets(info,d):
 return [repairunit(t,d)for t in info]
def adjust(info,d,A,now,V):
 # Coefficient of g² in the effective source at n=0, calculated before time evolution.
 S=(0j,)*10
 for t,a,(x,y) in zip(info,A,now):
  theta,w,z,F,P=t
  r=exp(-1j*theta);v=inner(P,rev(V))/w
  u=(x,x*r);b=(y,y*r)
  dx=(0,y*v);dy=(0,x*conj(v))
  S=plus(S,plus(plus(force(F,dx,b),force(F,u,dy)),chi(t,a,V)))
 T=unpack(S);L=dot(d,d);q=T[0][1:]
 a00=T[0][0]/L
 def entry(i,j):
  if not i*j:return a00 if not i+j else 0.
  return T[i][j]-1j*((d[i-1]*q[j-1]+d[j-1]*q[i-1])/L-d[i-1]*d[j-1]*dot(d,q)/L**2)
 return tuple(entry(i,j)*(1 if i==j else sqrt(2))for i,j in idx),(a00,)+(0j,)*9
def repair(info,d,phi,g,N,init=False):
 A=targets(info,d);old,now,U0,U=launch(info,d,phi,g);L=dot(d,d)
 if init:
  a,b=adjust(info,d,A,now,vector(U,1/g))
  U0,U=plus(U0,a,g**3),plus(U,b,g**3)
 out=[];cons=[];maximag=0
 for _ in range(N+1):
  nxt=[];src=[0j]*10
  for t,a,x,y in zip(info,A,old,now):
   J=chi(t,a,U);val=inner(U,rev(J));maximag=max(maximag,abs(val.imag))
   # scalar real-intensity variation, shifts the central recurrence coefficient
   theta,w,z,F,P=t
   mod=(theta,w,z+.5*g*g*val.real/w,F,P)
   c,k=[coeff(F,vector(rev(V),g))for V in (U0,U)]
   q=step(mod,x,y,c,k)
   f=force(F,(y[0],q[0]),(y[1],q[1]))
   intensity=.5*inner(y,y).real
   src=plus(plus(src,f),J,g*intensity)
   nxt.append(q)
  U1=tuple((2-L)*x-y+g*s for x,y,s in zip(U,U0,src))
  cons.append(divergence(U0,U,U1,d));out.append(src)
  old,now,U0,U=now,nxt,U,U1
 return max(length(divergence(*out[i-1:i+2],d)) for i in range(1,N)),max(map(length,cons)),maximag
def test():
 rng=random.Random(283)
 uniform=lambda:complex(rng.uniform(-1,1),rng.uniform(-1,1))
 worst=[0.]*7;small=[1e12]*4;big=[0.]*4;count=0
 G=(.004,.002,.001,.0005)
 stats={g:[0.]*5 for g in G};repaired={g:[0.]*7 for g in G}
 for key,(info,d) in panel():
  A=targets(info,d)
  for t,a in zip(info,A):
   x,y=[[uniform()for _ in I]for j in range(2)]
   er,norm=defect(t,d,x,y)
   u,v=[[uniform()for _ in range(10)]for j in range(2)]
   w=chi(t,a,u)
   adj=inner(v,rev(w))-inner(chi(t,a,v),rev(u))
   val,la=pairforce(t,u)
   fix=length(plus(divergence(w,w,w,d),val))
   m=[er,length([adj]),fix,abs(dot(d,val[1:])-la),abs(val[0])]
   worst[:5]=map(max,worst[:5],m)
  for phase in I:
   phi=phase*pi/2
   coef,long=predict(info,d,phi)
   amp=length(coef)
   props=[amp,abs(long),hypot(*d),min(abs(sin(t[0])) for t in info)]
   small=list(map(min,small,props));big=list(map(max,big,props));count+=1
   worst[5]=max(worst[5],abs(dot(d,coef[1:])-long))
   worst[6]=max(worst[6],abs(coef[0]))
   for g in G:
    T,C,dr=observe(info,d,phi,g,5)
    obs=max(map(length,T))
    err=max(length(plus(vector(v,1/g**2),coef,-1))for v in T)
    row=[obs/g**2,err,max(abs(v[0])for v in T)/g**2,dr,max(map(length,C))/g**3]
    stats[g]=list(map(max,stats[g],row))
    if key[2] in [0,5]:
     a,b,im=repair(info,d,phi,g,32)
     _,cl,_=repair(info,d,phi,g,32,True)
     row=[a,a/g**2,a/g**4,b/g**3,im,cl/g**3,cl/g**5]
     repaired[g]=list(map(max,repaired[g],row))
 print('launches',count,'pairs',count//2)
 print('random_bilinear adjoint cancellation longitudinal time panel_long panel_time')
 print(*(f'{t:.8g}'for t in worst))
 print('coef_norm abs_long abs_d min_sintheta')
 for name,row in [('min',small),('max',big)]:print(name,*(f'{t:.9g}'for t in row))
 print('g max_div_over_g2 max_error_div_over_g2 max_abs_time_over_g2 recurrence max_constraint_over_g3')
 for g,row in stats.items():print(g,*(f'{x:.8g}'for x in row))
 print('repair_g max_div max_div_over_g2 max_div_over_g4 max_constraint_over_g3 imaginary adjusted_constraint_over_g3 adjusted_constraint_over_g5')
 for g,row in repaired.items():print(g,*(f'{x:.8g}'for x in row))
 assert max(worst)<1e-10 and min(small)>1e-8
 assert stats[.0005][1]<stats[.004][1]/30
 assert repaired[.0005][1]<repaired[.004][1]/20
if __name__=='__main__':test()
