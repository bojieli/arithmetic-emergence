import numpy as np
p='../../round631/extended/mixed_swap_'
def load(e):
 return np.fromfile(p+e+'.bin',offset=3875*4+31*8).reshape(2,5,5,5,801)
u=load('0');noise=load('1e-05')-u
avg=noise.mean((1,2),keepdims=True);x=noise.mean(2,keepdims=True)-avg
candidates=dict(mean=avg,transverse=noise-avg,xonly=x,noX=noise-x)
for label,n in candidates.items():
 with open('mixed_'+label+'_1e-05.bin','wb') as f:
  f.write(open(p+'0.bin','rb').read(3875*4+31*8));(u+n).tofile(f)
assert np.max(abs(candidates['noX']+candidates['xonly']-noise))<1e-15
