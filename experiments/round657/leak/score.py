import numpy as np,glob
for f in glob.glob('weak*.txt'):
 a=np.loadtxt(f,ndmin=2)
 if len(a)<25:continue
 if f=='weak_0_.025.txt':b=a[:0]
 else:b=np.loadtxt('../../round634/weak/'+f)[::10]
 n=min(len(a),len(b))
 print(f,a[-1,0],np.max(abs(a[:n]-b[:n])) if n else 'no matched reference')
 assert np.array_equal(a[:n],b[:n])
 e=a[:,6]/np.median(a[6:25,6])
 z=np.convolve(e,np.ones(20)/20,'valid')
 print(e[-1],*[next(iter(a[19:,0][z<v]),None) for v in (.99,.9)])
