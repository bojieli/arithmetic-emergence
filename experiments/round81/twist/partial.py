from paired_score import *
from launch import jobs as original
from paired_launch import jobs
def partial():
    f=next(Path('.').glob('tmp*/stream'))
    F={}
    with f.open('rb') as file:
        for name,args,n in jobs():
            if file.tell()+n>f.stat().st_size:break
            size=n//8
            data=array('d');data.fromfile(file,size)
            q,i=int(name[1]),int(name[3]);keys=list(itertools.product((-1,0,1,2) if not i else (-1,1,2),repeat=2))
            F.setdefault(i,{})[q]={k:data[j*256*61*2+1:(j+1)*256*61*2:2] for j,k in enumerate(keys)}
    return F
if __name__=='__main__':
    G=partial()
    D=G[0];T={q:expand(late(t)) for q,t in D.items()}
    print('max primary disagreement',max(r['active']['max'] for r in compare_to_primary(T).values()))
    C=compare(T)
    print('twin',C['symmetry']['active'])
    for name in ('0','2'):print('q',name,*[C[name]['metrics'][k]['rms'] for k in ('active','joint','joint_nonzero','even_contrast')])
    for i in sorted(G):
        if i and len(G[i])<3:continue
        if not i:continue
        for q in (0,2):
            X=reduced(profiles(late(G[i][q]),late(G[i][1])))
            Y=reduced(profiles(late(D[q]),late(D[1])))
            print('q,i',q,i,*[round(sum(a*b for a,b in zip(X[k],Y[k]))/sum(v*v for v in Y[k]),5) for k in ('B','J','even')])
