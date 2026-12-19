from pathlib import Path
import json,numpy as np
data=json.loads(Path('directions.json').read_text())
assert data['sha']==json.loads(Path('../../round1357/long/results/cloudml4/1.25_1_0.125_3_1_158.out').read_text())['sha256']
a,b,c,d=np.loadtxt('../../round1357/long/carriers.txt').reshape(8,4,125)[3]
angles=np.deg2rad([11.25,191.25,123.75,303.75])
rows=[]
for m in np.array(data['real'])+1j*np.array(data['imag']):
 for p in np.exp(1j*angles):
  v=(a+1j*b+.006*p*m)/np.sqrt(1+.006**2)
  q=np.stack([v.real,v.imag,c,d])
  assert abs(q@q.T/125-.5*np.eye(4)).max()<1e-12
  rows.extend(q)
np.savetxt('carriers.txt',rows,fmt='%.17g')
orig=np.loadtxt('../../round1369/seeded/carriers.txt').reshape(2,4,4,125)
here=np.array(rows).reshape(2,4,4,125)
for x,y in zip(orig,here):
 center=x.mean(axis=0)
 dx=(x[0]-x[1])/2
 dy=(x[2]-x[3])/2
 expected=center+np.cos(angles)[:,None,None]*dx+np.sin(angles)[:,None,None]*dy
 assert abs(expected-y).max()<1e-14
