import mpmath as m
m.mp.dps=65
J=[1,-4,6,-9,11,-14,16];W=[73920,13860,-9240,-2464,2016,264,-231]
def low(f,k,p,kind):
 A=m.matrix(5)
 for i in range(5):
  A[i,i]=4-2*m.cos(2*m.pi*(k+f[i])/5)
  for l in (1,2):
   z=m.exp(1j*p*l) if not kind else sum(w*m.exp(1j*p*j*l) for w,j in zip(W,J))/78125
   A[i,(i+l)%5]=-z/2;A[(i+l)%5,i]=-m.conj(z)/2
 return m.eighe(A,eigvals_only=True)[0]/8
for f in [[0,1,3,2,4],[0,1,2,4,3]]:
 for kind in [0,1]:
  def delta(p):
   a=[low(f,k,p,kind) for k in range(5)]
   return max(a)-min(a)
  for power in [2,3,4,5]:
   p=m.mpf(10)**(-power)
   print(f,kind,p,*[m.nstr(z,14) for z in [delta(p),delta(p)/p**(8 if kind else 2),m.log(delta(p)/delta(p/2),2)]])
