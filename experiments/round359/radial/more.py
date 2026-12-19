from run import *
jobs=[('fine5',5,78,.25,2400,6400,.125,'sync'),('wide5',5,78,.5,4800,6400,.0625,'sync'),('lag5',5,78,.5,2400,6400,.0625,'lag'),('step5',5,78,.5,2400,6400,.03125,'sync'),('long5',5,78,.5,4800,12800,.0625,'sync')]
for d,l,m in [(2,1,'sync'),(4,78,'sync'),(2,78,'sync'),(3,1,'sync'),(3,1,'free'),(2,1,'free'),(4,1,'free'),(5,1,'free')]:
 jobs.append((f'long{m}{d}_{l}',d,l,.5,4800,12800,.25,m))
for d in [4,5]:
 for l in [2,4,8,16,32]:
  jobs.append((f'scan{d}_{l}',d,l,.5,2400,6400,.125 if l>=32 else .25,'sync'))
batch(jobs)
