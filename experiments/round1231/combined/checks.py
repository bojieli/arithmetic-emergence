from launch import *
from scipy.interpolate import PchipInterpolator
import csv
for key in cases():
    h,a,r,sine=key
    z=np.load(name(key))['ref']
    r0=np.load(origin/'data'/f'{h}_4_{r}_1.npz')['q']
    d=abs(z-r0).max(axis=0)
    print('archive maximum',h,r,d.max())
    assert d.max()<1e-8
    if r==1:continue
    rest=np.load(name((h,a,1,0)))['ref']
    t=z[:,0];tau=t+z[:,6]/np.sqrt(.95)
    ages=[]
    for j in (7,11):
        def phase(q):
            u=q[:,j]-1j*q[:,j+1]
            return np.unwrap(np.angle(u/u[0]))
        ages.append(PchipInterpolator(phase(rest),rest[:,0])(phase(z)))
    i,l=np.where(tau[None,:]-tau[:,None]>=32-1e-10)
    e,f=((np.array(ages)[:,l]-np.array(ages)[:,i])/(tau[l]-tau[i])-1)*1e6
    print('reference rates, offsets',h,r,np.max(np.abs([e,f,f-e]),axis=1),np.array(ages)[:,960]-240)
    q=np.load(name(key))['q']
    for m in (0,2):
        j=3+m*11
        print('projected phase and energy minimum',m,h,r,np.min(abs(q[:,j-1]+1j*q[:,j])),np.min(q[:,j+8]))
        t0=q[:,0]
        x=q[:,j-2]
        u=(np.sqrt(.95)*t0-x-96)/32
        p=np.polynomial.Polynomial([0,0,0,10,-15,6])*(r-1)
        g=(2*p+p*p).integ()
        s=np.clip(u,0,2)
        D=np.where(s<1,g(s),2*g(1)-g(2-s))*16/np.sqrt(.95)
        T=t0+D;X=x/np.sqrt(.95)-D
        dt=np.sqrt(np.diff(T)**2-np.diff(X)**2)
        path=np.r_[0,np.cumsum(dt)]
        i,l=np.where(path[None,:]-path[:,None]>=32-1e-10)
        print('geometric loss peak ppm',h,r,m,max(((T[l]-T[i])/(path[l]-path[i])-1)*1e6))
for row in csv.DictReader(open('scores.csv')):
    if row['tracker'] not in ['phase','short'] or row['start']!='0':continue
    print(*(row[k] for k in ['h','r','tracker','read1','read2','x240','n','analyticBad','measuredBad','lo','hi','maxDx','clips']))
