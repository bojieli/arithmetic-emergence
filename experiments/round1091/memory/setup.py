from pathlib import Path
import numpy as np
base=Path('../../round649/formation/gaussian_0.0.bin')
with base.open('rb') as f:
    idx=np.fromfile(f,'i',625).reshape(125,5)
    wt=np.fromfile(f,'d',5)
    init=np.fromfile(f,'d').reshape(2,125,801)
m=.41562693777745
M=np.zeros((125,125))
M[np.arange(125)[:,None],idx]=wt
Z=(init[0,:,1]+1j*init[1,:,1]/m)*np.exp(.5/70**2)
A=np.mean(abs(Z)**2)**.5
Y=Z/A
rng=np.random.default_rng(1091)
i,j,z=np.unravel_index(np.arange(125),(5,5,5))
U=np.array([1.9021130325903068]+[.5877852522924738]*4)
B=np.array([U[(i+3*q)%5]*np.exp(2j*np.pi*(q*j+2*z)/5) for q in range(5)])
R=(rng.normal(size=5)+1j*rng.normal(size=5))@B
R/=np.mean(abs(R)**2)**.5
assert max(abs(M@Y-m*m*Y))<1e-10 and max(abs(M@R-m*m*R))<1e-10
noise=.001*(rng.normal(size=125)+1j*rng.normal(size=125))
with open('inputs.bin','wb') as f:
    for a in [idx,wt,np.array([A,m]),Y.real,Y.imag,R.real,R.imag,noise.real,noise.imag]:a.tofile(f)
jobs=[[] for k in range(4)]
for a,mode in enumerate(['peak','linear','rms','random','norm','narrow','space','time','wide']):
 for d in range(1,6):
  h=1 if mode=='space' else 2
  dt=.05 if mode=='time' else .1
  L=1600 if mode=='wide' else 800
  width=70*(3/d)**.5 if mode=='rms' else (50 if mode=='narrow' else 70)
  amp=A*(np.sqrt(np.pi)*m*70)**((3-d)/2) if mode=='norm' else A
  for b in [1,-1]:
   k=np.argmin([sum(t for t,_ in table) for table in jobs])
   jobs[k].append((L/h/dt,f'{mode} {d} {b} {h} {dt} {L} {width:.14g} {amp:.14g}'))
for k,table in enumerate(jobs):Path(f'plan{k}').write_text(''.join(s+'\n' for _,s in table))
print('peak',A,'m',m,'reference',A*A*np.exp(-1/49),'jobs',list(map(len,jobs)))
