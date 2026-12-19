from pathlib import Path
import glob,numpy as np
E=18.242752486263
def first(t,mask):
    return int(t[mask][0]) if mask.any() else -1
def read(path):
    lines=[l for l in open(path) if l.endswith('\n')]
    return np.loadtxt(lines[1:])
def score(name,y,details=True):
    t=y[:,0];core=y[:,1];initial=core[0]
    fractions=y[:,4:7]/E
    print(name,'through',int(t[-1]),'first quarter',first(t,fractions[:,0]>.25),'seed %.4g max %.5g'%(initial,max(core)),'gain %.5g'%(max(core)/initial if initial else 0),'threshold100 1e4 unity',*[first(t,core>v) for v in ([100*initial,1e4*initial,1] if initial else [1e-5,1e-3,1])], 'E50,E100,E200 late',*('%.5f'%a for a in fractions[-201:].mean(0)))
    if not details:return
    for start in range(0,int(t[-1])-4999,5000):
        z=y[(t>=start)&(t<start+5000)]
        q=z[:,7:12].sum(axis=0);sq=q[2:4].sum()
        print(start,'max/mean %.4g %.4g E50 %.4f ±%.4f E100 %.4f E200 %.4f k2 %.4f lowest %.4f'%(z[:,1].max(),z[:,1].mean(),z[:,4].mean()/E,z[:,4].std()/E,z[:,5].mean()/E,z[:,6].mean()/E,sq/q.sum() if q.sum() else 0,z[:,14:16].sum()/sq if sq else 0))
if __name__=='__main__':
    import sys
    for name in sorted(glob.glob('data/*.txt')):
        y=read(name);score(Path(name).stem,y,len(sys.argv)==1)
