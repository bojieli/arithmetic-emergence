exec(open('jobs.py').read().split('jobs=[]')[0])
jobs=[]
for fam in ['pure','mixed','weak']:
    jobs.extend((fam,1,.025,'pde',H) for H in [1e-6,-1e-6,2e-6,-2e-6])
    jobs.extend((fam,.5,.0125,'pde',H) for H in [.001,-.001,.0005,-.0005])
with ThreadPoolExecutor(6) as p:list(p.map(run,jobs))
