from free import *
C=B/(4*m*m)
t=np.arange(241)*.25;tau=t/g
i,j=np.where(tau[None,:]-tau[:,None]>=20)
def rate(a):return 1e6*(a[j]-a[i])/(tau[j]-tau[i])
L=C*(np.sin(2*m*tau)-np.sin(2*m*g*t)/g**2)
S=rate(L/m)
print('phase and rate times W² at infinite width',max(abs(L)),S[np.argmax(abs(S))])
rows=[]
for W in (12,24,48,96,192,384,768,1536):
 r=free(W,False,tau,96)
 a=free(W,True,t,96)-r
 b=free(W,True,t,96,True)-free(W,False,tau,96,True)
 rows.append(dict(W=W,phase=max(abs(a)),lead=max(abs(L))/W**2,residual=max(abs(a-L/W**2)),forward=max(abs(b)),leading_peak=S[np.argmax(abs(S))]/W**2,measured_peak=calc(W,96)['worst']))
save('wide',rows)
print('orders',*[np.log2(rows[-2][k]/rows[-1][k]) for k in ('phase','residual','forward')])
