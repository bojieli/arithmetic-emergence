import numpy as np,sys
cols='accepted changed x y xy trace gap medianGap speedRMS equalFr visits'.split()
def run(n):
    d=np.genfromtxt(f'panel{n}.txt',dtype=None,encoding=None,names=True)
    def arr(arm,sweep):
        sel=(d['arm']==arm)&(d['sweeps']==sweep)
        return np.stack([d[k][sel]for k in cols],1)
    print(n,cols)
    for sweep in np.unique(d['sweeps']):
        baseline=arr('neutral',sweep)
        for name in ['neutral','trace','x']:
            z=arr(name,sweep)
            print(n,name,sweep,len(z),'med',np.median(z,0))
            if sweep and name!='neutral':
                wins=z<baseline
                print('improves',wins.sum(0),'joint',np.sum(wins[:,6]&wins[:,7]),'ratio',np.median(z[:,6:9]/baseline[:,6:9],0))
                assert np.all(z[:,5 if name=='trace' else 2]<arr(name,0)[:,5 if name=='trace' else 2])
if __name__=='__main__':
 np.set_printoptions(precision=7,suppress=True,linewidth=180)
 for n in sys.argv[1:]:run(n)
