import numpy as np
for case in ['random66513','random66514','random66501','random66507']:
 with open('../../round665/rotation/'+case+'_1e-05.bin','rb') as f:
  ids=np.fromfile(f,'i',625);w=np.fromfile(f,'d',5);data=np.fromfile(f,'d').reshape(2,125,801)
 r=np.arange(1,801)
 A=np.stack([r*np.exp(-r*r/(2*70**2)),r*np.exp(-r*r/288)])
 c=np.linalg.lstsq(A.T,data[:,:,1:].reshape(-1,800).T,rcond=None)[0].reshape(2,2,125)
 assert np.max(abs((c.reshape(2,-1).T@A).reshape(2,125,-1)-data[:,:,1:]))<1e-13
 with open('init.bin','rb') as f:
  assert np.array_equal(ids,np.fromfile(f,'i',625))
  base=np.fromfile(f,'d').reshape(c.shape)
  assert abs(c[1]-base[1]).max()<1e-13
 with open(case+'.bin','wb') as f:ids.tofile(f);c.tofile(f)
