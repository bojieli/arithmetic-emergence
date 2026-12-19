from audit import *
I=np.eye(5)
def K(j):return (2*I-np.roll(I,j,0)-np.roll(I,-j,0))/8
u=np.exp(2j*np.pi*np.arange(5)/5)
m=(2-2*np.cos(2*np.pi/5))/8
for w in [0,.25,.5,.75,1]:
 H=(1-w)*K(1)+w*(3-np.sqrt(5))/2*K(2)
 assert np.max(abs(H@u-m*u))<1e-15 and np.max(abs(H@np.ones(5)))<1e-15
 print('weight',w,'secondary ratio',np.sqrt(np.vdot(u*u,H@(u*u)).real/5/m))
 if not w:continue
 for s in [200,600]:
  a,l1,p=series('../../round1121/plateau/data/f','1_0.05',s)
  b,l2,q=series('data/m' if w==1 else 'data/u'+str(w)[1:],'1_0.05',s)
  print(s,'quiet phase',q[80000]-p[80000],'peak',peak(b-a),'retained',l2)
