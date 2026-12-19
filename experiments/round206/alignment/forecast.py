from timing import *
def linear(n,bias=0.,g=.032,d=40):

 start=-5*d//2;end=-start
 x=[(j-start+n//2)%n-n//2 for j in range(n)]
 def pulse(i):
  z=abs(i)/15
  return exp(-z*z/2)*(1 if z<=2.5 else .5*(1+cos(2*pi*(z-2.5))) if z<3 else 0.)
 u=[pulse(i) for i in x];v=u[:]
 out=[]
 angle=2*pi/n
 radii=[2*(1-cos(j*angle)) for j in range(6)]
 def L(q,j):return K*((2+radii[1])*q[j]-q[j-1]-q[(j+1)%n])+(2+radii[5])*q[j]-q[j-5]-q[(j+5)%n]
 def D(q,j):return K*(.8*((2+radii[1])*q[j]-q[j-1]-q[(j+1)%n])+.2*((2+radii[4])*q[j]-q[j-4]-q[(j+4)%n]))
 def P(q):return [q[j]-L(q,j)/(12*(1+K)) for j in range(n)]
 for t in range(301):
  out.append(u[end]/e[t%4])
  b=bias*e[t%4];b=b/sqrt(1+b*b)
  J=P(P([2*g*b*D(u,j) for j in range(n)]))
  u,v=[2*u[j]-v[j]+.04*(fp(t)*u[j]-L(u,j)+J[j]) for j in range(n)],u
 return out
def disk(n,r):
 return fsum(sin(2*pi*(5*r+j)/n) for i in range(-10,11) for j in range(-10,11) if i*i+j*j<=100)/317
if __name__=='__main__':
 out={}
 for n in (600,800):
  z=linear(n);p=linear(n,.0001)
  H=peak(z,40)[1]
  out[n]=dict(trace=z,uniform=timing(p,z,40),threshold=.5*H,crossing=crossing(z,40,.5*H))
  print(n,H,out[n]['crossing'],out[n]['uniform'])
 Path('prediction.json').write_text(json.dumps(out,indent=1))
