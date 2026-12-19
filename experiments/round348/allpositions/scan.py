from continuous import *
def run():
 x=np.arange(N)*L/N
 x[x>L/2]-=L
 Y=[4,8,16,32]
 k=np.arange(N//2+1)*2*np.pi/L
 m=sum(k<=56.)
 h=.015625
 t=nodes(32,h)
 p=np.array([np.fft.rfft(bump(R,w,x)[0]).real*2/N for w in Y]);p[:,0]*=.5;p[:,-1]*=.5
 P=p[:,:m]
 # For each block of 16 time intervals, update sample maxima and uniform envelopes.
 out={tag:np.zeros((len(Y),6)) for tag in ('01214','01414')}
 for i in range(0,len(t),13*16):
  T=t[i:i+13*16]
  A=values('01234',k[:m],T)
  for tag,U in out.items():
   D=A-values(tag,k[:m],T)
   coeff=(D.transpose(0,2,1).reshape(2,m,-1,13)@inv.T).reshape(2,m,-1)
   for j,G in enumerate(P):
    U[j,0]=max(U[j,0],np.max(abs(G)@np.abs(coeff)))
    ids=list(range(0,len(T),52))
    if i+len(T)==len(t):ids.append(len(T)-1)
    F=D[:,ids,:]*G
    U[j,1]=max(U[j,1],np.max(abs(F@np.cos(32*k[:m]))))
    U[j,2]=max(U[j,2],np.max(abs(np.sum(F*np.cos(c*np.outer(T[ids],k[:m])),axis=2))))
    F[:,:,0]*=2
    samples=np.fft.irfft(F,n=8192,axis=2)[:,:,:4097]*4096
    a,b,l=np.unravel_index(np.argmax(abs(samples)),samples.shape)
    if abs(samples[a,b,l])>U[j,3]:U[j,3:]=[abs(samples[a,b,l]),T[ids[b]],l*120/8192]
  if i%(13*16*16)==0:print(T[0],flush=True)
 S={}
 for tag,U in out.items():
  for j,w in enumerate(Y):
   s=tail(w)
   discard=float(np.sum(abs(p[j,m:])))
   spatial=2*(discard+2*s)
   temporal=rem(h,np.sqrt((c*k[m-1])**2+8*mu),2*np.sum(abs(p[j,:m])))
   ub=float(U[j,0])+temporal+spatial
   print(tag,w,U[j],ub,spatial,flush=True)
   S[f'{tag}/{w}']=dict(upper=ub,spatial=spatial,temporal=float(temporal),fixed=float(U[j,1]),moving=float(U[j,2]),peak=float(U[j,3]),time=float(U[j,4]),location=float(U[j,5]))
 Path('scan.json').write_text(json.dumps(S))
if __name__=='__main__':run()
