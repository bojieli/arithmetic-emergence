"""Find compact integer lower-bound certificates. They apply without the symmetry restriction."""
from search import pools
from pathlib import Path
import json
def dual(n,d,tries=256):
    P=pools(n,d)
    lists=[]
    for i,pool in enumerate(P):
        y,z=divmod(i,5)
        lists.append([tuple(t*25+(a+y)%5*5+(b+z)%5 for t,(a,b) in enumerate(path[:-1])) for path in pool])
    w=[0]*(25*(d-1))
    for epoch in range(tries):
        subgrad=[-1]*len(w)
        F=-sum(w)
        for options in lists:
            score,path=min((sum(w[j] for j in path),path) for path in options)
            F+=score
            for j in path:subgrad[j]+=1
        if F>0:
            print(n,d,'certificate',epoch,F,flush=True)
            return dict(n=n,d=d,w=w,margin=F)
        w=[a+b for a,b in zip(w,subgrad)]
    print(n,d,'none',flush=True)
if __name__=='__main__':
    result=[dual(n,d) for n,d in ((2,6),(2,7),(1,7),(1,8),(2,8))]
    Path('witness.json').write_text(json.dumps(result,indent=1)+'\n')
