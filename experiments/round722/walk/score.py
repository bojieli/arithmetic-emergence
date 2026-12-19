import numpy as np
def load(p):
 a=np.fromfile(p).reshape(201,20,125)
 assert np.isfinite(a).all()
 return a
data=[]
for h in ('.008','.004','.002','.001'):
 y=load('../../round721/tour/0_2_'+h+'.dat')
 rows=[]
 for s in range(8):
  a=load(f'{s}_{h}.dat')
  assert np.array_equal(a[0],y[0])
  rows.append(np.sqrt(np.mean((a-y)**2)/np.mean(y[0]**2)))
 data.append(rows)
 print(h,'median',np.median(rows),'max',max(rows),rows)
print('ratio',np.median(data[-1])/np.median(data[0]),'pass',np.median(data[-1])<.6*np.median(data[0]) and max(data[-1])<.1)
