from calc import *
def run(args):
 name,N,S,dt,amp=args;f=np.array(list(map(int,name)));B=N//5
 x,y,z=np.indices((N,5,5)).reshape(3,-1)
 def I(a,b,c):return ((a%N)*5+b%5)*5+c%5
 nbr=[I(x+h,y,z) for h in [1,-1,3,-3]]+[I(x,y+h,z+h*f[x%5]) for h in [1,-1]]
 def M(q):return (4*q-.5*sum(q[j] for j in nbr[:4])-sum(q[j] for j in nbr[4:]))/8
 def T(q):return 2*q-np.roll(q,125)-np.roll(q,-125)
 def G(q):
  t=T(q);return t/25+T(t)/300
 q=np.zeros(len(x));v=q.copy()
 for sign in [1,-1]:
  j,w,m,u=packet(f,N,S,sign)
  k=(1-sign)//2
  P=np.exp(2j*np.pi*np.arange(N)[:,None]*j/N)*u[:,np.arange(N)%5].T
  ang=np.exp(2j*np.pi*(k*y+z)/5)*amp/np.sqrt(B)
  q+=2*(P.sum(1)[x]*ang).real
  v+=2*((P@w)[x]*ang).imag
 E=lambda q,v:(v@v+q@G(q)+(q+.5*q*q)@M(q+.5*q*q))/50
 E0=E(q,v);A0=(v@v+q@(G(q)+M(q)))/50
 assert abs(A0/(4*amp**2)-1)<1e-11
 p=2*np.pi*np.fft.fftfreq(B)/5
 modes=[band(f,h,1,2) for h in p]
 w=np.array([a[0][4] for a in modes]);V=np.array([a[1][:,4] for a in modes])
 def proj(a):
  # Fourier transform over labels and y and project fourth excited branch.
  a=a.reshape(N,5,5)
  u=np.fft.fft(a,axis=2)[:,:,2]/5
  Y=np.fft.fft(u,axis=1)/5
  X=np.fft.fft(Y[:,1].reshape(B,5),axis=0)/np.sqrt(B)
  r=(X*V.conj()*np.exp(-1j*p[:,None]*np.arange(5))).sum(1)
  return u,Y,r
 values=[];errors=[]
 for i in range(round(160/dt)+1):
  g=(1+q)*M(q+.5*q*q)+G(q)
  if i>=round(80/dt) and i%round(4/dt)==0:
   vel=v-.5*dt*g
   errors.append(abs(E(q,vel)/E0-1))
   a,b,c=proj(q);u,h,r=proj(vel)
   m,n,_=proj(G(q)+M(q))
   values.append([np.sum(abs(r)**2+abs(w*c)**2),np.sum(abs(h[:,1])**2+(b[:,1].conj()*n[:,1]).real),np.sum(abs(u)**2+(a.conj()*m).real)/5,np.sum(abs(h[:,3:])**2+(b[:,3:].conj()*n[:,3:]).real)])
  v-=dt*(.5 if i==0 else 1)*g;q+=dt*v
 observed=np.mean(values,axis=0)/A0**2
 ref=np.array(calc((name,N,S,160))[4:7])
 return [*args,*observed,*ref,*(observed[:3]/ref-1),max(errors)]
if __name__=='__main__':
 jobs=[(f,1320,S,h,A) for f in ['01234','01324'] for S in (40,160) for h,A in [(.1,.001),(.05,.001),(.05,.0005)]]
 with ProcessPoolExecutor(12) as pool:
  for r in pool.map(run,jobs):print(*r,flush=True)
