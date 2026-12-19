from radial import g,W,f,np
import csv
from scipy.special import j0,roots_laguerre,roots_hermitenorm
v=1/np.sqrt(5);A=.009208151015845567
def modes(K,key,n=40):
 x,u=roots_hermitenorm(n);y,w=roots_laguerre(n)
 m=np.sqrt((2-2*np.cos(2*np.pi*K/5))/8)
 Z=W/g if key=='matched' else W
 k=m/2+x/Z;pr=np.sqrt(2*y)/W
 omega=np.sqrt(m*m+k[:,None]**2+pr[None,:]**2)
 F=m if key=='phase' else g*m
 rho=F+(v*x/Z if key=='matched' else 0.)
 mask=.5*(1+np.asarray(rho).reshape(-1,1)/omega)
 weight=u[:,None]*w[None,:]/np.sqrt(2*np.pi)
 p=g*(k[:,None]-v*omega)
 return k,pr,omega,p,mask,weight
def estimate(K,key,n):
 k,r,o,p,b,a=modes(K,key,n);c=a*b
 amp=c.sum();wz=1/np.sqrt((p*p*c).sum()/amp-((p*c).sum()/amp)**2)
 wr=np.sqrt(2*amp/(c*r[None,:]**2).sum())
 return dict(K=K,key=key,amp=amp,intensity=amp*amp,at10=(c*j0(10*r)).sum(),mean_p=(p*c).sum()/amp,wz=wz,wr=wr,vol=(wr*wr*wz)**(1/3),curv=np.sqrt(3/(2/wr**2+1/wz**2)))
def write(filename,rows):
 with open(filename+'.csv','w') as f:
  g=csv.DictWriter(f,fieldnames=rows[0]);g.writeheader();g.writerows(rows)
if __name__=='__main__':
 rows=[]
 for K in (1,2):
  for key in ['phase','rate','matched']:
   row=estimate(K,key,40);ref=estimate(K,key,64)
   assert all(abs(v-ref[n])<1e-10 for n,v in row.items() if n!='key')
   print(row);rows.append(row)
 write('widths',rows)
