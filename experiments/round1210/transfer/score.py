from run import *
from scipy.interpolate import PchipInterpolator
import csv
t=np.arange(1441)/8
ref=list(csv.DictReader(open('../../round1207/pair/pairs.csv')))
out=[]
for j,r in [(3,8),(3,16),(4,8)]:
 for s in ([1] if r==16 else [1,0,3,2]):
  beta=speeds[s];tau=t*np.sqrt(1-beta**2)
  for case,(cr,cm) in dict(both=(1,1),tilt2=(0,2),rigid=(0,0)).items():
   ages=[]; amps=[]; loc=[];drift=[]
   for k in (1,2):
    ph=[]
    for l,c in [(-1,cr),(s,cm)]:
     with np.load(name(j,r,k,l,c)) as a:q=a['q']
     z=q[:,1]-1j*q[:,2];theta=np.unwrap(np.angle(z/z[0]))
     assert np.all((np.diff(theta)>0)&(np.diff(theta)<np.pi))
     ph.append(theta);amps.append(abs(z/z[0]));loc.append(q[:,6]/q[0,5]);drift.append(abs(q[:,5]/q[0,5]-1))
    age=PchipInterpolator(ph[0],t,extrapolate=False)(ph[1])
    assert np.isfinite(age).all()
    ages.append(age-tau)
   for start,end in [(0,60),(0,180),(120,180)]:
    idx=np.where((t>=start)&(t<=end))[0]
    i,u=np.triu_indices(len(idx),k=int(np.ceil(20/(tau[1]-tau[0]))))
    i=idx[i];u=idx[u]
    assert (tau[u]-tau[i]).min()>=20
    a,b=[1e6*(x[u]-x[i])/(tau[u]-tau[i]) for x in ages]
    gap=b-a;p=abs(gap).argmax()
    first=max(abs(a));second=max(abs(b));peak=gap[p]
    bad=np.count_nonzero((abs(gap)>500)|(abs(a)>500)|(abs(b)>500))
    low=lambda x:np.min(np.array(x)[:,idx])
    assert low(amps)>.05
    out.append(dict(h=2.**-j,div=r,beta=beta,case=case,start=start,end=end,first=first,second=second,gap=peak,left=t[i[p]],right=t[u[p]],n=len(i),bad=bad,amp=low(amps),ret=low(loc),drift=np.max(np.array(drift)[:,idx])))
    if s==1 and end==60:
     match,=[e for e in ref if (e['h'],e['div'],e['W'],e['A'],e['case'],e['edge'])==(str(2.**-j),str(r),'12','1',case,'1')]
     print('reference discrepancy',case,peak-float(match['peak']))
     assert abs(peak-float(match['peak']))<.001
    if j==4:print(round(beta,3),case,start,end,*[round(v,3) for v in [first,second,peak,low(amps),low(loc)]],bad)
with open('transfer.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
