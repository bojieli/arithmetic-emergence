from score import *
from scipy.special import hyp0f1
# radial frequencies k=u/W and D-dimensional directional average
m=.41562693777745
W=70
u=np.linspace(0,10,4001)
w=np.sqrt(m*m+(u/W)**2)
t=np.arange(0,40100,100)
rot=np.exp(1j*t[:,None]*w)
for d in range(1,6):
 g=u**(d-1)*np.exp(-u*u/2)
 g[0]*=.5
 g/=g.sum()
 g*=hyp0f1(.5*d,-(10*u/W)**2/4)
 a=rot.real@g
 b=rot.imag@(g*m/w)
 da=rot.imag@(-g*w/m)
 J=(a*a-b*da)/np.exp(-1/49)
 sim=np.array([bit*D['linear',d,bit][:,1]/ref for bit in [1,-1]])
 print('d',d,'free exact 40000 %.8g'%J[-1],'pred vs computed late median %.7g %.7g'%(np.median(J[-101:]),np.median(sim[:,-101:])), 'max error over 0-400, 0-5000, entire',*[round(np.max(abs(sim[:,:n]-J[:n])),8) for n in [5,51,401]])
print('d=3 E0',D['peak',3,1][0,4]*4*np.pi)
