"""Secondary global, causal fixed-window reader using prior and present samples only."""
from run import *
def filtered(series,angle=0):
    factor=cmath.exp(-1j*angle)
    return [[factor*sum(x[i] for x in series[max(0,j-25):j+1]) for i in (0,1)] for j in range(len(series))]
if __name__=='__main__':
    out=[]
    for d in range(3):
        path=Path(f'axis{d}_extended1.txt')
        if not path.exists():continue
        data,pre=read(path)
        for k in range(4):
            for blank in (0,1):
                values=projections(data[k,blank],pre,blank)
                q=dict(axis=d,case=k,blank=blank,radius=data[k,blank][0][4],phase=data[k,blank][0][7])
                for name,source,angle in [('known','global',0),('none','blind',0),('midpoint','blind',math.pi/8)]:
                    signal=filtered(values[source],angle)
                    q[name]={key:measure(range(t0,601),signal) for key,t0 in (('all',0),('full',25),('late',480))}
                out.append(q)
                print(d,k,blank,*[(key,[q[key][p]['pair']['count'] for p in ('all','full','late')]) for key in ('known','none','midpoint')])
    Path('filter.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
