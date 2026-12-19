def incident(t,r,width,center,null=False):
 c=np.sqrt(.95/4)
 lo=np.maximum(-1,(t-r/c-center)/width)
 hi=np.minimum(1,(t+r/c-center)/width)
 ix=lo<hi
 x,w=np.polynomial.legendre.leggauss(10)
 u=(lo[ix,None]*(1-x)+hi[ix,None]*(1+x))/2
 v=np.zeros_like(t)
 v[ix]=width**2*(hi[ix]-lo[ix])*c/(4*r)*(((1-u*u)**6*(.47915742374995507*(1-15*u*u) if null else 1))@w)/(12/np.sqrt(11)*(10/11)**5)
 return v

from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
T=np.arange(35961)*.5+1204
knots=np.arange(0,19651,150)
def read(a,rows,site,h,i):
 u=a[:,i];row=rows[i]
 q=u[:,5:9:2]+1j*u[:,6:9:2]
 v=u[:,9:13:2]+1j*u[:,10:13:2]
 r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
 z=(q-1j*v/mass)[8:-8] if site=='core' else r[8:-8]-1j*velocity(r)/mass
 p=np.unwrap(np.angle(z),axis=0)
 t=4+1200*(p-p[0])/[480.413,416.719]
 j=np.arange(2400,len(t)-24)
 s=np.vstack((np.zeros(2),np.cumsum(t,axis=0)))
 x=(s[j+13]-s[j-12])/25
 assert x.min()>0 and x.max()<knots[-1]
 tau=T+[0,.02,-.02,.02,-.02][i]*incident(T,h if site=='core' else 10.,576,12000,i>2)
 ok=row['pre']<1e-8 and row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
 return x,tau,bool(ok and np.diff(x,axis=0).min()>0)
def age(x,c):
 return x+np.column_stack([np.interp(y,knots,z) for y,z in zip(x.T,c)])
