from measure import *
from pathlib import Path
f=np.loadtxt('forecast.txt',skiprows=1,usecols=range(1,9))
for i,tag in enumerate(['medium','fine','half','random']):
 path=Path('../../round687/charge')/(tag+'.txt')
 if not path.exists():continue
 data=np.loadtxt(path)
 if data.shape!=(40001,21):continue
 y=parts(data)[:8]
 print(tag,'observed',*y.round(10))
 print(tag,'errors ppm for S, endpoint, stress, residual, Q, A',*(1e6*(f[i,1:-1]-y[1:-1])).round(4))
 print(tag,'passed residual,S,Q',*list(abs(f[i,[4,1,5]]-y[[4,1,5]])<np.array([.00005,.0004,.0004])))
