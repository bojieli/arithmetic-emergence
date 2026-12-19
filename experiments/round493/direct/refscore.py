from refine import *
from fresh import freshjob
from score import read
import csv
with open('convergence.csv','w') as f:
 writer=csv.writer(f)
 writer.writerow('w vnom h dt style start method speed ratio pred error historyerror amp maxstep jitter'.split())
 for job in list(refine())+list(freshjob()):
    if not job[1] or not Path('axis_'+'_'.join(map(str,job))+'.npz').exists():continue
    for start in (0,15):
        for estimator in ('peak','centroid'):
            values=read(job,start,estimator)
            writer.writerow([*job,start,estimator,*values])
            if estimator=='peak' and start==0:print(*job,*['%.10g'%q for q in values[:4]])
