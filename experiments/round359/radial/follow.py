from run import *
jobs=[('stable5',5,78,.5,2400,6400,.0625,'sync'),('trial5',5,78,.25,1200,800,.125,'sync')]
for d,l in [(4,78),(2,1),(2,78),(3,1),(4,1),(5,1)]:
 jobs.append((f'fine{d}_{l}',d,l,.25,2400,6400,.25,'sync'))
 jobs.append((f'box{d}_{l}',d,l,.5,4800,6400,.25,'sync'))
for d,l in [(2,1),(2,78),(3,1),(4,78)]:
 jobs.append((f'wall{d}_{l}',d,l,.5,2400,6400,.25,'syncwall'))
batch(jobs)
