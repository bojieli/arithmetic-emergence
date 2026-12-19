import sys
sys.path.insert(0,'../../round718/mixing')
from cell import *
b0=open('../../round721/tour/0_0.bin','rb').read(3504)
d=directional(cell(H),2**-.5,2**-.5)
with open('init.bin','wb') as f:
 f.write(b0[4:]);b[H].tofile(f);d.tofile(f)
print(d.min(),d.mean(),d.max())
