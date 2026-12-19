import numpy as np,glob
for f in sorted(glob.glob('u0*.txt')):
    a=np.loadtxt(f,skiprows=1)
    assert a[-1,0]==12000
    t,c,b,x,e,p=a.T
    w=np.hanning(len(t));w/=w.sum()
    print(f,*['%.9g'%v for v in [c[0],min(c),max(c),e[0],min(e),max(e),e[-1],w@p]])
