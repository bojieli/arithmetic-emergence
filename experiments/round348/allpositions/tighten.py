from continuous import *
def run():
 x=np.arange(N)*L/N
 x[x>L/2]-=L
 k=np.arange(N//2+1)*2*np.pi/L
 m=sum(k<=40.)
 h=.015625
 t=nodes(32,h)
 p=np.fft.rfft(bump(R,8,x)[0]).real*2/N;p[0]*=.5;p[-1]*=.5
 P=p[:m]
 spatial=2*(np.sum(abs(p[m:]))+2*tail(8))
 temporal=rem(h,np.sqrt((c*k[m-1])**2+8*mu)+c*k[m-1],2*np.sum(abs(P)))
 out={tag:np.zeros(4) for tag in ('01214','01414')}
 size=2048
 for i in range(0,len(t),13*16):
  T=t[i:i+13*16]
  A=values('01234',k[:m],T)
  for tag,U in out.items():
   F=(A-values(tag,k[:m],T))*P
   for j,g in enumerate((np.cos(32*k[:m]),np.cos(c*np.outer(T,k[:m])))):
    U[j]=max(U[j],np.max(abs(coef(np.sum(F*g,axis=2)))))
   coeff=(F.transpose(0,2,1).reshape(2,m,-1,13)@inv.T).reshape(2,m,-1).transpose(0,2,1)
   cost=(np.abs(coeff)@(k[:m]**2))*(L/size)**2/8
   coeff[:,:,0]*=2
   sums=np.fft.irfft(coeff,n=size,axis=2)*size/2
   U[2]=max(U[2],np.max(abs(sums)))
   U[3]=max(U[3],np.max(np.max(abs(sums),axis=2)+cost))
  if i%(13*16*16)==0:print(T[0],flush=True)
 S={}
 for tag,U in out.items():
  print(tag,U,spatial,temporal,flush=True)
  S[tag]=dict(spatial=float(spatial),temporal=float(temporal),bounds=(U+spatial+temporal).tolist())
 Path('tighten.json').write_text(json.dumps(S))
if __name__=='__main__':run()
