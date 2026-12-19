import sys,numpy as np
sys.path.insert(0,"../../round815/disorder")
from ensemble import fast,idx,T,b,moves,N,c
from pathlib import Path
C=1/T
ref={}
for row in open('../../round819/relax/paths.txt').readlines()[1:]:
 t=row.split()
 L,seed,k,p,m,s=map(int,t[:6])
 if L==125 and k==6 and not p and m<2:ref[seed,m,s]=t[-1]
def evaluate(files,dest):
 with open(dest,'w') as out:
    fresh=True
    for src in files:
        with open(src) as f:
            head=next(f)
            if fresh:print(*head.strip().split()[:-1],'gap distinct Wrms Wmax allMax speciesMax',file=out)
            fresh=False
            for row in f:
                t=row.split();p=np.frombuffer(bytes.fromhex(t[-1]),'u1')
                seed,sensor,ticks,sweep=map(int,t[:4])
                if sensor in (3,4):assert ref[seed,sensor-3,sweep]==t[-1]
                assert len(p)==N and (idx[:,p]==np.roll(p,-1)).any(0).all()
                z=C[p].mean(0);v=1/z
                K=v.mean()
                assert abs(K-float(t[-2]))<1e-13
                a=fast(v)
                print(*t[:-1],K/(c*c)-1,len(set(p)),a[3],a[4],a[9],a[11],file=out)
def summary(d):
 print('max strain mean error',max(d['defect']))
 for t in sorted(set(d['sweep'])):
    z=d[d['sweep']==t]
    print('sweep',int(t),'sensor ticks n medians [gap Wrms allMax speciesMax distinct accepted increases missed workup work E-K rms] Wbetter Kbetter Wpass AllPass total_uphill/accepted total_missed/opportunities')
    for s,n in sorted(set(zip(z['sensor'],z['ticks']))):
        a=z[(z['sensor']==s)&(z['ticks']==n)]
        r=z[(z['sensor']==3)&(z['ticks']==0)][:len(a)]
        assert np.array_equal(a['seed'],r['seed'])
        accepted=a['accepted'].sum();up=a['increases'].sum()
        down=accepted-a['bad'].sum();miss=a['missed'].sum()
        out=[np.median(a[k]) for k in 'gap Wrms allMax speciesMax distinct accepted increases missed workup work'.split()]+[np.median(a['E']-a['K']),np.median(a['rms'])]
        print(int(s),int(n),len(a),*['%.5g'%x for x in out],sum(a['Wrms']<r['Wrms']),sum(a['K']<r['K']),sum(a['Wrms']<.01),sum(a['allMax']<.01),'%.5g'%(up/max(1,accepted)),'%.5g'%(miss/max(1,miss+down)))
if __name__=='__main__':
 evaluate(sys.argv[1:],'data.txt')
 summary(np.genfromtxt('data.txt',names=True))
