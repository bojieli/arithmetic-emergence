from pathlib import Path
from score import read
import numpy as np
def get(tag,on):
    p=(Path('../../round709/halo') if on<2400 else Path('.'))/f'{tag}{on}.txt'
    lines=p.read_text().splitlines()
    E,F=[np.array([list(map(float,t.split()[1:])) for t in lines if t.startswith(k+' ')]) for k in ('E','F')]
    assert E.shape[0]==2601
    return E,F
def run(tag):
    for on in [400,1200,2400,3200]:
        E,F=get(tag,on)
        print(tag,on)
        print('onset detector. time in thousands. D150 D400 Donset total second H L J')
        for s in [250000,750000]:
            e=s+500000
            a=F[(F[:,0]>=s)&(F[:,1]<=e)&(F[:,2]==on)&(F[:,3]==0)]
            f=a[a[:,4]==0]
            j=a[a[:,4]==2]
            D=E[s//500]-E[e//500]
            print(s//1000,*['%.7g'%x for x in [D[2],D[3],D[-3],*f[:,[6,7,8,9]].sum(0)*1e5,j[:,8].sum()*1e5]])
        print('radius ∆Eshell net current diff Hdiff Ldiff carrier diff residual')
        radii=[150,400]+([1200] if on>=1200 else [])+([on] if on>1200 else [])
        for i,r in enumerate(radii):
            if i==0:continue
            a=F[(F[:,0]>=250000)&(F[:,1]<=1250000)&(F[:,3]==0)]
            def diff(z,col):
                b=a[a[:,4]==z]
                return (b[b[:,2]==radii[i-1],col].sum()-b[b[:,2]==r,col].sum())*1e5
            D=E[2500]-E[500]
            print(r,*['%.7g'%x for x in [D[2+i]-D[1+i],diff(0,6),diff(0,8),diff(0,9),diff(1,7),diff(0,6)-diff(0,7)-diff(1,7)]])
if __name__=='__main__':
    run('npair')
    run('nsel')
