from pathlib import Path
import numpy as np
files=sorted(Path('.').glob('b*.txt'))
z=np.array([np.loadtxt(p) for p in files])
assert z.shape==(24,10)
print('maximum relative discrepancy',max(abs(z[:,4:6]/z[:,3,None]-1).flat),abs(z[:,8:]).max())
for r in range(3):
 a=z[(z[:,0]==r)&(z[:,2]==.125)]
 a=a[np.argsort(-a[:,1])]
 print('sector',r,'h',a[:,1],'small-amplitude response',a[:,7],'exponents',np.log2(a[:-1,7]/a[1:,7]))
