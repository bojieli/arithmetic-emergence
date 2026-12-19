import numpy as np
p='../../round629/boundary/mixed_0.bin'
a=np.fromfile(p,offset=625*4+5*8).reshape(2,5,5,5,801)
r=np.arange(801)
for seed in (6838,6473,8407,5495,3354,3092):
 q=np.random.default_rng(seed).normal(size=(2,5,5,5,1))*np.array([1,.4])[:,None,None,None,None]*np.exp(-r*r/288)*r*1e-5
 flip=np.roll(q[:,::-1,::-1],(1,1),(1,2))
 for name,b in [('all',q),('even',(q+flip)/2),('odd',(q-flip)/2)]:
  with open(f'{name}_{seed}.bin','wb') as f:
   f.write(open(p,'rb').read(625*4+5*8));(a+b).tofile(f)
