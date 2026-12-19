import numpy as np
def stats(name,a,b,rad):
 data=name[(name['R']==rad)&(name['t']>=a)&(name['t']<=b)]
 mean=lambda k:np.trapezoid(data[k],x=data['t'])/(b-a)
 endpoint=lambda k:(data[k][-1]-data[k][0])/(b-a)
 E,S,H,Q,A,U=[mean(k) for k in 'ESHQAU']
 D,P=endpoint('D'),endpoint('P')
 J=np.trapezoid((b-data['t'])*data['J'],x=data['t'])/(b-a)
 return np.r_[E,S,Q,A,U,D,H,P,S+D+H-E,Q-P-S,Q+U-A,E+J-data['E'][0],data['E'][-1]-data['E'][0]+mean('J')*(b-a)]
windows=[(0,50),(50,150),(150,300),(300,1000),(1000,1500),(1500,2500),(2500,4000),(3000,4000)]
for label in ['base','time','space','fine']:
 data=np.genfromtxt(label+'.txt',names=True)
 print(label,'min X',data['min'].min())
 rows=[]
 for r in [60,120,180]:
    if label=='fine':print('a,b,r,E,S,Q,A,U,Ddot,H,Pdot,srcError,GaussError,freeOutgoingError,avgEnergyErr,integratedEnergyErr')
    for a,b in windows:
        z=stats(data,a,b,r)
        if label=='fine':print(a,b,r,*z.round(7))
        rows.append(z)
 x=np.stack(rows)
 print('max relative source, Gauss, avgEnergy, endEnergy errors',np.max(abs(x[:,[8,9,11,12]]/x[:,0,None]),axis=0))
print('R675 apparent -4piR u mean and SD vs E100 and total, no offaxis correction')
for mode in ['main','temporal','bare','wide']:
 d=np.loadtxt('../../round675/open/'+mode+'.txt')
 for a,b in [(0,150),(300,1000),(1000,1500),(30000,40000)]:
    x=d[(d[:,0]>a)&(d[:,0]<=b)]
    A=-400*np.pi*x[:,5]
    print(mode,a,b,A.mean(),A.std(),x[:,2:4].mean(axis=0))
for label in ['outward','fastout','fine']:
 data=np.genfromtxt(label+'.txt',names=True)
 print(label,'R120 means E S Q A Pdot, signed relative errors source Gauss energy')
 for a,b in windows[:5]:
    x=stats(data,a,b,120)
    print(a,b,*x[[0,1,2,3,7]].round(6),*(x[[8,9,12]]/x[0]).round(7))
