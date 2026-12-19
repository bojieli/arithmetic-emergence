from theory import *
def direct(n,L,r,p,sigma,law,local,d):
 N=5*n*L;h=.2/n;k=K0/n**2
 z=[cmath.exp(2j*pi*j/N) for j in range(N)]
 a=[0j]*N;b=[0j]*N
 for m,theta,x,y in launch(n,L,r,p,sigma,law,local,d):
  for j in range(N):
   w=z[(j*m)%N];a[j]+=x*w;b[j]+=y*w
 def center():
  return sum(w*(x.conjugate()*y).imag for w,x,y in zip(z,a,b))
 def lap(u,mode):
  g1,g2,m=(.8*k,.2*k,4) if mode else (k,W-k,5)
  diag=k*cell[r]+2*(g1+g2)
  return [diag*t-g1*(x+y)-g2*(i+j) for t,x,y,i,j in zip(u,u[1:]+u[:1],u[-1:]+u[:-1],u[m:]+u[:m],u[-m:]+u[:-m])]
 def filt(u):return [t-x/C for t,x in zip(u,lap(u,0))]
 q0=center()
 for tick in range(round(24/h)):
  hh=lap(a,0)
  if r:ee=lap(a,law) if law else hh
  else:ee=filt(lap(filt(a),law))
  f=2+.04*fp[tick%4];g=.08*d*e[tick%4]
  a,b=[f*x-y-.04*i+g*j for x,y,i,j in zip(a,b,hh,ee)],a
 return cmath.phase(center()*q0.conjugate())*L/(2*pi)
if __name__=='__main__':Path('observations.json').write_text(json.dumps([direct(*args) for args in controls()],indent=2)+'\n')
