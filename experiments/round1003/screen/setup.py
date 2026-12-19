import sys,numpy as np
r,T,sgn,rad=sys.argv[1:]
T=int(T);sgn=int(sgn);rad=float(rad)
c=.712768189823743
j,tag,d={'998':(67500,'arithreturn',25),'969':(35000,'walk',25),'990':(67500,'offset',25),'985':(70000,'finewalk',50)}[r]
a=np.load('../../round'+r+'/'+tag+'/walk.npz');h=1/d
half=int(np.ceil((1.45*T+178)/h))+4
z=np.arange(-half,half+1)*h+100
v=a['v'][j-half:j+half+1]
B=a['T'][v]
chi=np.zeros_like(B)
chi[1:]=np.cumsum(c*c/B[:-1]-1,axis=0)
chi=np.load("chi.npy") if r=="998" else chi-chi.mean(0)
n=round(rad*d)
sl=slice(half-100*d-n,half-100*d+n+1)
z=z[sl];chi=chi[sl]
U=np.zeros((2,len(z)))
for sign in [-1,1]:
  for tau,weight,width in ([(240,1,120),(450,-2,120),(660,1,120)] if r=="998" else [(300,1,150)]):
    f=np.clip(.5+(sign*z/c-tau)/width,0,1)
    amp=-.5*sign*sgn*.008*weight
    U[0]+=amp*f**3*(10+f*(-15+6*f))
    U[1]+=amp*(30/width)*f**2*(1-f)**2*h/2
dest=sys.stdout.buffer
dest.write(np.array(n,'i').tobytes())
dest.write(a['ids'].astype('i').tobytes())
for y in U:
    for g in range(125):
        p=y.copy();p[1:-1]+=.5*chi[1:-1,g]*(y[2:]-y[:-2])
        dest.write(p.tobytes())
for g in range(125):dest.write(B[sl,g].tobytes())
