import numpy as np,csv,sys
from pathlib import Path
sys.path.insert(0,'../../round1319/feedback')
from series import pairs,m
t=np.arange(9601)*.5
def phase(s,i):
 p=Path('../../round1321/flux/case3.bin') if (s,i)==(1,4) else Path(f'../../round1322/balance/run{s}_{i}.bin')
 a=np.fromfile(p,dtype='<f8').reshape(-1,383)
 assert np.array_equal(a[:,0],t)
 P=(pairs[3][::2]+1j*pairs[3][1::2]).T/125
 z=a[:,8:133]@P-1j*(a[:,133:258]@P)/m
 return np.unwrap(np.angle(z),axis=0)
def predict(q,s):
 clock=t[:,None]*m
 return clock+np.column_stack([np.interp(t/s**2,t,x) for x in (q-clock).T])
def rates(q):
 r=((q[4800:]-q[2400:-2400])/(q[2400]-q[0])-1)*1e6
 return np.c_[r,r[:,0]-r[:,1]]
if __name__=='__main__':
 rows=[]
 for i in [2,3,4]:
  q=phase(1,i)
  truth=rates(phase(1.125,i))
  assert np.max(abs(rates(predict(q,1))-rates(q)))<1e-6
  for s in [1,1.125]:
   r=rates(predict(q,s))
   for k,name in enumerate(['ordinary','central','pair']):
    x=r[:,k]-truth[:,k]
    row=dict(ratio=i/4,model=s,branch=name,predicted=abs(r[:,k]).max(),actual=abs(truth[:,k]).max(),rms=np.mean(x*x)**.5,maximum=abs(x).max())
    rows.append(row)
    print(i/4,s,name,*[round(v,1) for v in list(row.values())[3:]])
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
