import numpy as np
a=np.load('../../round843/response/pilot1.0_0.125.npz')
b=np.load('../../round902/roundtrip/pilot1.0_0.125.npz')
for i,d in enumerate(a['D']):
 j=list(b['D']).index(d)
 f=np.load(f'forecast_{d}_1.0_0.125.npz')['x']
 diff=f[0,2,:721]-a['R'][0,i,0]
 diff2=f[0,2]-b['R'][0,j,0]
 print(d,'W→W first-leg max age error vs T720 through 688 / 712 / 720',max(abs(diff[:-32])),max(abs(diff[:-8])),max(abs(diff)),'max scalar error',max(abs(f[0,3,:721]-a['B'][:,i,0])),'max age error vs T1080',max(abs(diff2)))
 x=a['R'][:,i,:,:721]-b['R'][:,j,:,:721]
 u=np.arange(660,721)
 print(d,'R843 original − extended one-way slopes 660…720 ppm scalar and full',np.polyfit(u,((x[1]-x[0])[:,u]*1e6).T,1)[0])
