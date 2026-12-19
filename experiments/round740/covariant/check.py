import numpy as np,sys
for tag in sys.argv[1:]:
 s=np.fromfile(tag+'_boost.bin').reshape(2,-1,5,5,5)
 assert np.all(np.isfinite(s)) and not np.diff(s,axis=3).any()
 print(tag, np.max(abs(s),axis=(1,2,3,4)),[np.max(abs(s[:,round((160-x)*len(s[0])/320)])) for x in (10,50,90,110,130,150,160)])
 print('x=0',s[:,s.shape[1]//2,0,0])
