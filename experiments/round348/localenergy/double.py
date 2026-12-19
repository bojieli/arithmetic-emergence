from bounds import *
from bump import bump
R=20.;L=120.;N=2**18
def tail(carrier):
 # B^(m)=P_m(z) B(z)/(1-z²)^(2m), recurrence by product rule.
 m=6
 from numpy.polynomial import Polynomial
 P=Polynomial([1]);x=Polynomial([0,1]);Q=1-x*x
 for j in range(m):P=P.deriv()*Q*Q+P*(4*j*x*Q-2*x)
 M=math.e*sum(abs(P.coef))*(2*m/math.e)**(2*m)/R**m
 k0=np.pi*N/L
 return (4*R/L)*M*(L/(2*np.pi))/(m-1)/(k0-carrier)**(m-1)
def go():
 x=np.arange(N)*L/N
 x[x>L/2]-=L
 Y=[0,4,8]
 k=np.arange(N//2+1)*2*np.pi/L
 m=sum(k<=40.)
 t=nodes(32.,.03125)
 p=np.array([np.fft.rfft(bump(R,w,x)[0]).real*2/N for w in Y]);p[:,0]*=.5;p[:,-1]*=.5
 P=np.concatenate([p[:,:m],p[:,:m]*np.cos(8*k[:m])],axis=0)
 def calc(tag,T):
  out=[]
  for i in range(0,len(T),128):out.append(values(tag,k[:m],T[i:i+128])@P.T)
  return np.concatenate(out,axis=1)
 A=calc('01234',t)
 O={}
 for tag in ('01214','01414'):
  B=calc(tag,t)
  for j,w in enumerate(Y):
   q=(A-B)[:,:,[j,j+3]].transpose(0,2,1)
   v=coef(q)
   s=tail(w)
   discard=float(np.sum(abs(p[j,m:])))
   spatial=2*(discard+2*s)
   temporal=rem(.03125,np.sqrt((c*k[m-1])**2+8*mu),2*np.sum(abs(p[j,:m])))
   grid=float(np.max(abs(np.concatenate([q[:,:,::26],q[:,:,-1:]],axis=2))))
   upper=float(np.max(abs(v)))+temporal+spatial
   print(tag,w,'grid',grid,'upper',upper,'discard',discard,'spatial',spatial,'temporal',temporal,flush=True)
   O[f'{tag}/20/{w}']=dict(grid=grid,upper=upper,discard=discard,tail=float(s),spatial=spatial,temporal=float(temporal))
 Path('double.json').write_text(json.dumps(O))
if __name__=='__main__':go()
