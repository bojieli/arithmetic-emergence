from bound import *
def extra(i,r,n,k,tau):
 z=np.genfromtxt('adapted_energy.csv',delimiter=',',names=True)
 a=z[(z['i']==i)&(z['r']==r)&(z['n']==22)]
 b=z[(z['i']==i)&(z['r']==r)&(z['n']==32)]
 print('grid',i,r,max(max(abs(a[j][::16]-b[j])) for j in ['ratio','total','local']))
 g=a['local']-.5*a['total']
 L,E,_=bound(i,r)
 def loss(h):return (L+.5*E)*h*h/8
 h=.25
 j=np.where(np.minimum(g[:-1],g[1:])-loss(h)<tau)[0]
 times=(a['t'][j,None]+np.arange(1,k)*h/k).ravel()
 fresh=run(i,r,n,(11,13,7,10),times)
 u=np.minimum(g[:-1],g[1:])-loss(h)
 if len(j):
  w=np.array([v['local']-.5*v['total'] for v in fresh]).reshape(len(j),k-1)
  u[j]=np.minimum(w.min(axis=1),np.minimum(g[j],g[j+1]))-loss(h/k)
 print('margin',i,r,g.min(),len(times),u.min(),flush=True)
 return fresh,dict(i=i,r=r,L=L,E=E,margin=g.min(),extra=len(times),bound=u.min())
if __name__=='__main__':
 rows=[];details=[]
 for i in [0,1]:
  for r in [.8,1.25]:
   a,b=extra(i,r,22,4,.003)
   rows+=a;details.append(b)
 save('extra',rows);save('bound',details)
