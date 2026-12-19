from run import *
jobs=[]
for n,R in [(16,96),(24,32),(32,12)]:
 for seed in range(2000,2000+R):
   for tag in ['walk','gated','binary','frozen']:
      jobs.append((tag,n,seed,([0,25,50,75,100] if tag=='walk' else [0,50]) if tag!='frozen' else [0]))
with ThreadPoolExecutor(5) as pool:
 for panel in pool.map(run,jobs):
    for row in panel: print(*row)
    sys.stdout.flush()
