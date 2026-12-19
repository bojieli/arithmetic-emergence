from decompose import *
from pathlib import Path
L=(p-m)*.5
D=(p+m)*.25+opp*.5-z
C=(p+m)*.25-opp*.5
for name,a,b in [('single',1.,0.),('mix',.5,-1.)]:
    pred=z+L*(a+b)/2+D*(a*a+b*b)/2+C*a*b
    print(name,'model quadratic prediction mean sd j',pred.mean(0),pred.std(0),pred[:,1])
    if Path(name+'_4.npz').exists():
        r=score(name)
        print(name,'wave prediction mean sd j',r.mean(0),r.std(0),r[:,1],'gap',np.sqrt(np.mean((r-pred)**2,axis=0)))
for j in [0,2]:
    vals=[np.load(f'degree_{j}_{l}.npz')['net'][1] for l in [-1,1,3,5,7]]
    inc=np.array(vals[1:])-vals[0]
    print('j',j,'absolute',vals,'incremental',inc,'total',inc.sum(),'actual',opp[j,1]-vals[0])
