import csv,numpy as np
from pathlib import Path
def get(n,k,col='calibrated'):
 rows=csv.DictReader(open(Path(f'../../round{n}/compact/timing.csv')))
 return np.array([float(row[col]) for row in rows if k is None or row['name']==k]).reshape(5,3)
if __name__=='__main__':
 z=get(540,'cut');p=get(540,'mirror');n=get(544,'minus');o=get(547,None,'centered')
 F1=np.fft.fft(.5*(p-n),axis=0)[1]/5
 C=(p+n-2*o)/4
 wave=np.exp(2j*np.pi*np.arange(5)/5)[:,None]*F1
 obs={k:z-z.mean(0)+2*(m*wave).real for k,m in [('ii',-1j),('i1',.5-.5j)]}
 for k,y in obs.items():print(k,'centered',y[:,1])
 print('C',C[:,1])
 np.savez('empirical.npz',full=p,C=C,**obs)
