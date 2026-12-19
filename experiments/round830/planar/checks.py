from grid import *
from ensemble import Vblocks,fast
from collections import defaultdict
def score(n,path):
    A,G,S=solve(n,path)
    audit(n,path,A,S)
    line=np.array([1/(1/T[m]).mean(axis=i)for i,m in enumerate(path.reshape(2,n,n))])
    lower=line.mean()
    trace=np.trace(A.mean(0))/2
    assert lower<=trace+1e-10
    # exact decomposition into mismatch to line optima and perpendicular-gradient energy
    m=path.reshape(2,n,n)
    comp=0;trans=0
    for i in [0,1]:
        opt=np.expand_dims(line[i],axis=i)/T[m[i]]
        field=S[:,:,i].T.reshape(2,n,n,N)
        comp+=np.mean(T[m[i]]*(field[i]-opt)**2)/2
        trans+=np.mean(T[m[1-i]]*field[1-i]**2)/2
    assert abs(trace-lower-comp-trans)<1e-9
    dirs=np.arange(16)*np.pi/16
    branches=[];w=[]
    for a in dirs:
        k=np.array([np.cos(a),np.sin(a)])
        d=k@A@k
        f=fast(d)
        branches.append(f[9])
        w.append(f[3])
    return np.array([lower,trace,trace-lower,comp,trans,max(branches),np.mean(w),max(w)])
def run(prefix,n):
    print(prefix,n,'linefloor trace mismatch parallel transverse maxBranch meanWrms maxWrms')
    stats=defaultdict(list)
    with open(prefix+f'paths{n}.txt') as f:
        for row in f:
            _,seed,kind,*p=row.split()
            stats[kind].append(score(n,np.array(p,int)))
    ref=np.array(stats['neutral'])
    for k,d in stats.items():
        print(k,'median',np.median(d,axis=0),'means',np.mean(d,axis=0),'improved',np.sum(d<ref,axis=0))
if __name__=='__main__':
    np.set_printoptions(precision=7,suppress=True,linewidth=165)
    for n in [6,8,10]:run('',n)
    run('long/',8)
    l=Path('long/panel8.txt').read_text().splitlines()
    assert [l[0]]+[x for x in l[1:] if x.split()[3]!='100']==Path('panel8.txt').read_text().splitlines()
