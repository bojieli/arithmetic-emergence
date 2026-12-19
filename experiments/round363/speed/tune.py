from speed import *
def ratio(law,p):
 h,d=symbol(law,p)
 h5=4*np.sin(2.5*p)**2/25
 d5=.4*np.sin(5*p)
 g=h-h5;q=d-d5
 # 4h - d² = C + B b - q² b²
 C=25*h5*h5
 B=4*g-2*d5*q
 D=np.sqrt(B**2+4*C*q*q)
 with np.errstate(invalid='ignore',divide='ignore'):
  return np.where(B>=0,(D+B)/(2*q*q),2*C/(D-B))
def difference(law,beta):
 A,B=rational(law,beta)
 v=add(B,scale(A,-1))
 assert sum(v)==0
 return [sum(v[:i]) for i in range(1,len(v))]
for law in ['L3','L7']:
 pp=np.linspace(.004,pi-.0001,32768)
 j=np.argmin(ratio(law,pp))
 p=pp[j]
 if j:
  p=minimize_scalar(lambda t:ratio(law,t),bounds=(pp[j-1],pp[j+1]),method='bounded',options={'xatol':1.e-12}).x
 threshold=ratio(law,p)
 if law=='L3' and threshold>25/72:
  p=0.;threshold=25/72
 lo=F(round(float(threshold)*1e6)-1,10**6)
 hi=lo+F(2,10**6)
 x=F(round(np.cos(p)*10**12),10**12)
 print(law,'candidate',p,threshold,'lo hi cos',lo,hi,x,flush=True)
 print('exact pass',positive(difference(law,lo)),flush=True)
 assert evalat(difference(law,hi),x)<0
 print('exact fail verified')
 beta=F(1,2**int(np.ceil(-np.log2(float(lo)))))
 print('simple beta',beta,'exact pass',positive(difference(law,beta)))
 N=2**18
 x=np.arange(N);x[x>N//2]-=N
 p=2*pi*np.fft.fftfreq(N)
 h,d=symbol(law,p)
 h5=4*np.sin(2.5*p)**2/25
 for t in [1024,4096,8192]:
  q=np.fft.ifft(np.cos(t*np.sqrt(h5+float(beta)*(h-h5))))
  q=abs(q)**2;q/=q.sum()
  print('time, fraction beyond 1.02',t,q[abs(x)>1.02*t].sum())
exact=difference('L3',F(25,72))
assert sum(exact)==0
print('L3 exact threshold 25/72',positive([sum(exact[:i]) for i in range(1,len(exact))]))
