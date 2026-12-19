from theory import *
def direct(n,b,eta,T,law,m,amp):
 q=p=eta
 for j in range(5*n*T):q,p=2*q-p+.04*(fp[j%4]*q-q**5/n**b),q
 N=100*n;K=K0/n**2
 mode=[cos(2*pi*m*i/N) for i in range(N)]
 def lap(u):
  return [K*(2*x-a-z)+(W-K)*(2*x-v-y) for x,a,z,v,y in zip(u,u[-1:]+u[:-1],u[1:]+u[:1],u[-5:]+u[:-5],u[5:]+u[:5])]
 result=0.
 for s in (1,-1):
  for start in (0,1):
   a=[q+(1-start)*s*amp*z for z in mode];h=[p+start*s*amp*z for z in mode]
   for f in fp:
    l=lap(a);u=[x-y/C for x,y in zip(a,l)]
    B=[x/sqrt(1+x*x) for x in u];src=[]
    for i,x in enumerate(u):
     force=0.;mu=0.
     for shift,weight in (((1,.8*K),(4,.2*K)) if law else ((1,K),(5,W-K))):
      for d in (-shift,shift):
       j=(i+d)%N;diff=x-u[j]
       force+=weight*(B[i]+B[j])*diff;mu+=.5*weight*diff*diff
     src.append(gamma*(force+mu/(1+x*x)**1.5)-x**5/n**b)
    a,h=[2*x-y+.04*(f*x-z+t-v/C) for x,y,z,t,v in zip(a,h,l,src,lap(src))],a
   result+=s*math.fsum(x*y for x,y in zip(h if start else a,mode))/(amp*N)
 return (math.acos(.5*result)*n/.8)**2
if __name__=='__main__':Path('observations.json').write_text(json.dumps([direct(*args) for args in controls()],indent=2)+'\n')
