from geometry import *
base=np.loadtxt('../../round1316/interference/carriers.txt').reshape(8,4,125)
c=base[3,2]+1j*base[3,3]
assert np.max(abs(a-(base[3,0]+1j*base[3,1])))<1e-14
assert np.max(abs(M@c-m1*m1*c))<1e-13
scale=np.linalg.norm(P.T@(X*c))/np.sqrt(250)
data=[]
for t in [-.025,.025,-.1,.1,-.2,.2,-.4,.4]:
 u=(X+np.exp(1j*t)*Y)/np.sqrt(2)
 assert np.max(abs(M@u-m0*m0*u))<1e-13
 Z=np.stack((u.real,u.imag,c.real,c.imag))
 assert np.max(abs(Z@Z.T/125-np.eye(4)/2))<1e-13
 norm=np.linalg.norm(P.T@(u*c))/np.sqrt(125)
 assert abs(norm-scale*abs(1-np.exp(1j*t)))<1e-13
 print(t,norm)
 data.append(Z)
np.savetxt('carriers.txt',np.array(data).reshape(-1,125),fmt='%.17g')
