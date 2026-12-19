from checks import *
def weighted(t,d,slot):
 theta,w,z,F,P=t
 u=exp(-1j*theta);v=conj(u);D=u-v
 Q=unpack(force(F,(1,v),(1,u)))[0]
 R=unpack(force(F,(1,u),(1,v)))[0]
 p=unpack(P)[0]
 # Slot 0 is the coefficient multiplying |x|², from the y recoil. Slot 1 multiplies |y|².
 if slot==0:
  h=(R[0]-p[0])/(w*D)
  V=[(v*v*a-b)/(w*D)for a,b in zip(R[1:],p[1:])]
 else:
  h=(p[0]-Q[0])/(w*D)
  V=[(a-u*u*b)/(w*D)for a,b in zip(p[1:],Q[1:])]
 L=dot(d,d);dv=dot(d,V)
 def entry(i,j):
  if i==j==0:return 0.
  if i==0:return 1j*h*d[j-1]/L
  return 1j*((d[i-1]*V[j-1]+d[j-1]*V[i-1])/L-d[i-1]*d[j-1]*dv/L**2)
 return tuple(entry(i,j)*(1 if i==j else sqrt(2))for i,j in idx)
def trial(info,d,phi,g,kind):
 L=dot(d,d)
 now=[(1.,.55),(1.3*exp(1j*phi),.8)]
 old=[vector(x,exp(1j*t[0]))for x,t in zip(now,info)]
 U=vector(plus(*(vector(t[4],x*conj(y))for t,(x,y)in zip(info,now))),g/L);U0=U
 slots=[]
 for t in info:
  a=repairunit(t,d)
  if kind=='average':slots.append([vector(a,.5)]*2)
  elif kind=='none':slots.append([(0j,)*10]*2)
  else:slots.append([weighted(t,d,j)for j in (0,1)])
 # Initial compatibility computed with frozen free intensities
 effective=[plus(*(vector(a,abs(b)**2)for a,b in zip(T,y)))for T,y in zip(slots,now)]
 if kind=='exact':
  first,second=adjust(info,d,effective,now,vector(U,1/g))
  U0,U=plus(U0,first,g**3),plus(U,second,g**3)
 out=[];cons=[]
 for n in range(33):
  nxt=[];source=[0j]*10
  for t,T,x,y in zip(info,slots,old,now):
   V=[chi(t,a,U)for a in T]
   # Correct both central coefficients by shifting the old amplitudes before the same solve.
   prev=tuple(a-b*g*g*inner(U,rev(W)).real/t[1]for a,b,W in zip(x,y,V))
   c,k=[coeff(t[3],vector(rev(F),g))for F in (U0,U)]
   q=step(t,prev,y,c,k)
   F=force(t[3],(y[0],q[0]),(y[1],q[1]))
   contact_source=plus(*(vector(a,abs(b)**2)for a,b in zip(V,y)))
   source=plus(source,plus(F,contact_source,g))
   nxt.append(q)
  U1=tuple((2-L)*x-y+g*s for x,y,s in zip(U,U0,source))
  cons.append(divergence(U0,U,U1,d));out.append(source)
  old,now,U0,U=now,nxt,U,U1
 return max(length(divergence(*out[i-1:i+2],d))for i in range(1,32)),max(map(length,cons))
if __name__=='__main__':
 print('g bare_over_g2 average_over_g2 split_over_g2 split_over_g4 adjusted_constraint_over_g5')
 for g in (.004,.002,.001,.0005):
  row=[0.]*5
  for tag,(info,d) in panel():
   if tag[2] not in (1,8):continue
   for phase in (.41,1.73):
    (a,_),(b,_),(c,u)=[trial(info,d,phase,g,j)for j in ('none','average','exact')]
    row=list(map(max,row,[a/g**2,b/g**2,c/g**2,c/g**4,u/g**5]))
  print(g,*['%.8g'%x for x in row])
  assert row[1]>.001 and row[2]<.001 and row[-1]<100
