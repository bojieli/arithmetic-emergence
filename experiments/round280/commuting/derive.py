from math import *
K0=.20890894205034952
theta=2*pi/5
chi=[1.]*5
for _ in range(400):
 v=[chi[(j-1)%5]+chi[(j+1)%5]+(4+2*cos(theta*j))*chi[j] for j in range(5)]
 chi=[z/v[0] for z in v]
M=fsum(z*z for z in chi)/5
lam=K0*(8-v[0])
def linear(which):
 Kx=lam/(2-2*cos(theta)) if which=='matched' else K0
 cell=[sqrt(M) if which=='flat' else sqrt(2*M)*cos(theta*j) for j in range(5)]
 eigen=0 if which=='flat' else 2*Kx*(1-cos(theta))
 density=[.25*Kx*((cell[j]-cell[j-1])**2+(cell[j]-cell[(j+1)%5])**2) for j in range(5)]
 mh=[fsum(z*cos(theta*j*r) for j,z in enumerate(density))/5 for r in range(3)]
 assert abs(mh[0]-eigen*M/2)<1.e-15 and abs(mh[1])<1.e-15 and abs(mh[2]+.5*cos(theta)*mh[0])<1.e-15
 assert max(abs(Kx*(2*x-cell[j-1]-cell[(j+1)%5])-eigen*x) for j,x in enumerate(cell))<1.e-14
 return Kx,cell,eigen,mh
if __name__=='__main__':
 print('lambda',lam,'M',M,'m0',lam*M/2)
 for w in ('matched','untuned','flat'):print(w,linear(w))
