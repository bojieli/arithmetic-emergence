from analyze import *
def G(q,n):
 X,Y=np.polynomial.legendre.leggauss(n)
 b=np.zeros_like(q)
 for a,y in zip((X+1)/2,Y/2):
  u=np.tanh(a*q)
  b+=y*np.exp(-u-.5*u*u)
 return q*b
def J(Q,P):
 z=np.fft.fft(Q,axis=-1)/5;p=np.fft.fft(P,axis=-1)/5
 return 2*(z[:,1]*p[:,1].conj()+2*z[:,2]*p[:,2].conj()).imag
for x in [.5,.75,1.,1.5,2.]:
 q=np.linspace(-x,x,10001)
 print('bound,grid,errors',x,len(q),max(abs(G(q,5)-G(q,32))),max(abs(G(q,16)-G(q,32))))
for name in ['long16','longdouble16','long20','longbare16','longbare20','longboost16']:
 f=Path(name+'.bin')
 if not f.exists():continue
 a=np.fromfile(f).reshape(-1,2,10,5)
 q=a[:,0,0];p=a[:,1,0]
 j5=J(G(q,5),p);j32=J(G(q,32),p)
 print(name,'peak_sampled_q',abs(a[:,0]).max(),'center_peak_jerr',max(abs(j5-j32)),'over_initial',max(abs(j5-j32))/abs(j32[0]))
