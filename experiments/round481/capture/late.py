from extra import run,ThreadPoolExecutor
with ThreadPoolExecutor(3) as pool:
    list(pool.map(run,[(n,1,.05,e,L,c,50000) for n,e,L,c in [('w05',600,600,.08),('w05',1200,1400,.01),('g100',1200,1400,.01)]]))
