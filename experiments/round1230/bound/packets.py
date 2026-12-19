from finite import *
def packet(T,m,width,focus,positive,n=400):
 k,w=roots_legendre(n)
 h=np.hypot(c*k,m)
 F=np.exp(-.5*width**2*k**2)
 x,b=roots_legendre(36)
 y=np.exp(1j*R*x[:,None]*k)*np.sqrt(b[:,None]*R/(2*np.pi))
 a=(2*h if positive else h+m)*F
 d=(0 if positive else h-m)*F
 e=np.sum(w*(a**2+d**2))
 amps=[]
 for t in [0,T/4,T/2,3*T/4,T]:
  q=np.exp(-1j*h*(t-focus))
  state=vector(k,m,1)*(a*q*w)+vector(k,m,-1)*(d*q.conj()*w)
  amps.append(np.linalg.norm(state@y.T)**2/e)
 return [m,T,width,focus,int(positive),np.sum(w*d*d)/e,e]+amps
with open('packets.csv','w') as f0:
 w=csv.writer(f0); w.writerow(['m','T','W','focus','positive','negativeE','norm','start','quarter','mid','threeq','end'])
 for T in (256,2000):
  for m in (m1,mc):
   for W,foc in [(12,0),(12,T/2),(18,T/2),(50,T/2)]:
    for pos in (False,True):
     n=T+36
     row=packet(T,m,W,foc,pos,n)
     chk=packet(T,m,W,foc,pos,n+85)
     assert max(abs(np.array(chk)-np.array(row)))<1e-10
     w.writerow(row)
     print(*[round(v,6) for v in row])
