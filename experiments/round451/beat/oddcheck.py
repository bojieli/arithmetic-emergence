import numpy as np,glob
for f in sorted(glob.glob('odd*_1_0.txt')):
 d=np.loadtxt(f,skiprows=1)
 p=np.loadtxt(f.replace('_0.txt','_1e-05.txt'),skiprows=1)
 assert len(d)==len(p)==2001
 print(f,'max amplification %.4g late rel shift %.4g'%(max(p[:,10])/p[0,10],p[1500:,3].mean()/d[1500:,3].mean()-1))
 for b in np.array_split(d[:-1],4):
    print(b[0,0], 'E100 %.4f I100 %.4f Q100 %.4f'%(b[:,3].mean(),(b[:,9]-4*b[:,8]).mean(),(b[:,9]+b[:,8]).mean()))
