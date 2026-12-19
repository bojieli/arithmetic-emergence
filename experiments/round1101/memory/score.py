import numpy as np,csv
from run import plans
R=.009208151015845567**2*np.exp(-1/49)
with open('scores.csv','w') as f:
 out=csv.writer(f)
 out.writerow('id launch mode h dt L W T bit write correct opposite erased medJ q05J high sign neutral E0 E100 Etot'.split())
 for i,p in enumerate(plans):
  for b in [1,-1]:
   a=np.loadtxt(f'{i}_{b}.txt')
   assert a.shape==(p[-1]//100+1,6) and np.isfinite(a).all()
   if p[-1]<40000:
    diff=a-np.loadtxt(f'2_{b}.txt')[:len(a)]
    print('full vs subspace',b,max(abs(diff[:,1]))/R,max(abs(diff[:,4]))/a[0,4]);continue
   z=a[-101:];J=b*z[:,1]/R
   row=[i,*p,b,a[0,1]*b/R,sum(J>.1),sum(J<-.1),sum(abs(J)<=.1),np.median(J),np.quantile(J,.05),sum(J>.5),sum(J>0),np.median(z[:,3]),a[0,4],np.median(z[:,5])/a[0,4],np.median(z[:,4])/a[0,4]]
   out.writerow(row)
   print(i,b,*['%.6g'%q for q in row[9:]])
