import os,sys,subprocess,time
gpu,rank=map(int,sys.argv[1:])
os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
sizes=list(range(5,32,2))+[41,51,101]
def jobs():
 for dt in [.05,.025]:
  for seed in range(1,9):
   for n in sizes:yield n,100,dt,seed
 for seed in range(1,17):
  for dt in [.05,.025]:
   for n in sizes:yield n,1000,dt,seed
 for seed in range(1,5):
  for dt in [.05,.025]:
   for n in [5,7,9,11,15,19,25,31,41,51]:yield n,10000,dt,seed
jobs0=list(jobs())
# Spread largest sizes across ranks by estimated cost within stages
for T in [100,1000,10000]:
 loads=[0.]*24
 for i,(n,t,d,s) in sorted(enumerate(jobs0), key=lambda x:(x[1][3],x[1][2]!=.05,-x[1][0])):
  if t!=T:continue
  j=loads.index(min(loads));loads[j]+=(n*n+180)/d
  if j!=rank:continue
  tag=f'{n}_{t}_{d}_{s}'
  if os.path.isfile(tag+'.out'):continue
  print('start',time.time(),tag,flush=True)
  with open(tag+'.part','w') as f:rc=subprocess.call(['./scale',str(n),str(t),str(d),str(s)],stdout=f)
  if rc:print('failed',tag,rc,flush=True);continue
  os.rename(tag+'.part',tag+'.out');print('done',time.time(),tag,flush=True)
