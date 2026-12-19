from phase import *
def run(d,A,phi,g):
 p=[[A*cos(th*j+phi)*sin(th*(z if z<=2 else z-5)) for j in range(5)] for z in range(5)]
 q=[row[:] for row in p]
 assert p[0]==q[0]==[0.]*5
 k=Kx/d**2
 norm=fsum(x*x for row in q for x in row)/25
 energy=.5*k*fsum((x-row[j-1])**2 for row in q for j,x in enumerate(row))/25
 assert abs(norm-A*A/4)<1.e-15
 assert abs(energy-L1*A*A/(8*d*d))<1.e-15
 def lap(v):return [k*(2*x-v[j-1]-v[(j+1)%5]) for j,x in enumerate(v)]
 def filt(v):return [x-L/C for x,L in zip(v,lap(v))]
 for t in range(20*d):
  n=[fsum(x)/5 for x in zip(*q)]
  u=[[x-y for x,y in zip(row,n)] for row in q]
  S=filt(n);b=[x/sqrt(1+x*x) for x in S]
  F=[0.]*5;R=[[0.]*5 for _ in range(5)]
  for i in range(5):
   for j in (i-1,(i+1)%5):
    ds=S[i]-S[j]
    for z in range(5):
     dc=u[z][i]-u[z][j]
     R[z][i]+=k*(b[i]+b[j])*dc
     F[i]+=.1*k*(1-b[i]**2)**1.5*dc*dc
    F[i]+=k*((b[i]+b[j])*ds+.5*(1-b[i]**2)**1.5*ds*ds)
  N=filt([g*x-y**5/d**4 for x,y in zip(F,S)])
  for z in range(5):
   L=lap(q[z])
   for j,x in enumerate(q[z]):
    p[z][j]=2*x-p[z][j]+.04*(gain(t)*x-L[j]+N[j]+g*R[z][j])
  p,q=q,p
  if t==0:
   first=q[0][:]
   target=[.04*g*A*A*L1/(4*d*d)*(1-cos(th)*(1-L2/(C*d*d))*cos(2*th*j+2*phi)) for j in range(5)]
   assert all(abs(x-y)<=1.e-10*abs(y) for x,y in zip(first,target))
 return dict(norm=norm,spatial=energy,first=first,target=target,last=q[0],mean=fsum(q[0])/5)
def check(d,A):
 a=run(d,A,0.,G);b=run(d,A,pi/2,G)
 assert run(d,0.,0.,G)['last']==[0.]*5
 assert run(d,A,0.,0.)['last']==[0.]*5
 Q=G*a3*A*A*L1/4;t=4.
 mean=.5*Q*(t*t/2+(1-cos(2*w*t))/(4*w*w))
 J=.5*((1-cos(m*t))/(m*m)+(cos(2*w*t)-cos(m*t))/(m*m-4*w*w))
 diff=2*Q*cos(th)*J
 obs=b['last'][0]-a['last'][0]
 return dict(first=a,second=b,mean=mean,gap=diff,observed=obs,mean_error=max(abs(r['mean']/mean-1) for r in (a,b)),gap_error=abs(obs/diff-1))
if __name__=='__main__':
 out={}
 for A in (.01,.05):
  for d in (1,2,4,8,16,32,64):
   r=check(d,A*sqrt(M));out[f'{A}/{d}']=r
   print(A,d,r['mean_error'],r['gap_error'],r['observed'],r['gap'])
 Path('closure.json').write_text(json.dumps(out,indent=1))
