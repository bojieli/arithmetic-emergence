import sys
sys.path.insert(0,'../../round936/readout')
from validate import *
windows=[(740,900),(900,1072)]
for k in [0,1]:
 y=[]
 for tag in ['pair','inverse']:
  f='938/triple/'+tag
  row=[]
  for q in 'lmp':
   a=np.loadtxt(f'{tag}_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)
   assert abs(a[:,0,:,3]).max()<1e-5
   row.append(score_one(q,f,1080,k,windows))
  y.append(row)
 y=np.array(y)
 d=y[:,1:]-y[:,:1]
 a=(d[0]-d[1])/2
 print(k,'individual',y,'contrast',d,'odd',a)
 print('RMS individual signed odd',rms(y),rms(d),rms(a),'pass',rms(a)[1]<=rms(a)[0]/2)
