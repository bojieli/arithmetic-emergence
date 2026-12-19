import sys
slots=[int(x) for x in sys.argv[2].split(',')]   # slot indices 0..7 to receive jobs
stage=sys.argv[1]
jobs=[]
def add(name,args): jobs.append('%s %s'%(name,args))
if stage=='s2':
  for rho in ('2.5e-5','1e-4','4e-4'):
   for sv in ('0.05','0.15','0.3'):
    for seed in (1,2,3):
     for tag,rule,fr,pin in (('revpin','rev',0,1),('origpin','orig',0,1),('fzpin','rev',1,1),('revfree','rev',0,0)):
      add('s2_%s_r%s_v%s_s%d'%(tag,rho,sv,seed),'--N 128 --T 3000 --rho0 %s --sigv %s --seed %d --rule %s --freeze %d --pin %d --light 10 --full 100 --proj 1000'%(rho,sv,seed,rule,fr,pin))
  for rho in ('2.5e-5','1e-4','4e-4'):
   for tag,rule,fr in (('revpin','rev',0),('fzpin','rev',1),('origpin','orig',0)):
     add('c2_%s_r%s'%(tag,rho),'--N 128 --T 1500 --ic cold --rho0 %s --rule %s --freeze %d --pin 1 --light 5 --full 100 --proj 1000'%(rho,rule,fr))

if stage=='s3':   # linear growth (cold), big box
  for seed in (1,2):
   for rho in ('2.5e-5','1e-4','4e-4'):
    for tag,rule,fr in (('revpin','rev',0),('fzpin','rev',1),('origpin','orig',0)):
     add('c3_%s_r%s_s%d'%(tag,rho,seed),'--N 256 --T 1500 --ic cold --rho0 %s --seed %d --rule %s --freeze %d --pin 1 --light 5 --full 100 --proj 500'%(rho,seed,rule,fr))
if stage=='s4':   # big box, long time (hierarchy, lifetimes)
  for seed in (1,2,3):
   for rho,sv in (('1e-4','0.15'),('4e-4','0.15'),('1e-4','0.05'),('2.5e-5','0.15')):
    for tag,rule,fr in (('revpin','rev',0),('fzpin','rev',1),('origpin','orig',0)):
     add('b4_%s_r%s_v%s_s%d'%(tag,rho,sv,seed),'--N 256 --T 8000 --rho0 %s --sigv %s --seed %d --rule %s --freeze %d --pin 1 --light 20 --full 100 --proj 1000'%(rho,sv,seed,rule,fr))
if stage=='s5':   # resolution dx=1 and 125-component
  for seed in (1,2,3):
   for tag,rule,fr in (('revpin','rev',0),('fzpin','rev',1),('origpin','orig',0)):
    add('r5_dx1_%s_s%d'%(tag,seed),'--N 256 --dx 1 --dt 0.2 --T 1500 --rho0 1e-4 --sigv 0.15 --seed %d --rule %s --freeze %d --pin 1 --light 10 --full 100 --proj 500'%(seed,rule,fr))
    add('r5_dx2_%s_s%d'%(tag,seed),'--N 128 --dx 2 --dt 0.4 --T 1500 --rho0 1e-4 --sigv 0.15 --seed %d --rule %s --freeze %d --pin 1 --light 10 --full 100 --proj 500'%(seed,rule,fr))
  for seed in (1,2,3):
   for rho in ('1e-4','4e-4'):
    for yn in ('0','1e-3'):
     add('y5_revpin_r%s_yn%s_s%d'%(rho,yn,seed),'--N 128 --NY 5 --T 3000 --rho0 %s --seed %d --rule rev --pin 1 --ynoise %s --light 20 --full 200 --proj 1000'%(rho,seed,yn))

if stage=='e6':   # entropy-instrumented central set (final code)
  for rho,sv in (('1e-4','0.15'),('1e-4','0.05'),('4e-4','0.15'),('2.5e-5','0.05')):
   for seed in (1,2,3):
    for tag,rule,fr,pin in (('revpin','rev',0,1),('origpin','orig',0,1),('fzpin','rev',1,1),('revfree','rev',0,0)):
      add('e6_%s_r%s_v%s_s%d'%(tag,rho,sv,seed),'--N 128 --T 4000 --rho0 %s --sigv %s --seed %d --rule %s --freeze %d --pin %d --light 20 --full 50 --proj 1000'%(rho,sv,seed,rule,fr,pin))

if stage=='s7':   # cold free-background (no pin): test P0 prediction
  for seed in (1,2):
   for rho in ('2.5e-5','1e-4','4e-4'):
     add('c7_revfree_r%s_s%d'%(rho,seed),'--N 256 --T 600 --ic cold --rho0 %s --seed %d --rule rev --freeze 0 --pin 0 --light 2 --full 50 --proj 500'%(rho,seed))
jobs.sort(key=lambda s: hash(s)%1000)
per={s:[] for s in slots}
for i,j in enumerate(jobs): per[slots[i%len(slots)]].append(j)
for s in slots: open('jobs_%s_%d.txt'%(stage,s),'w').write('\n'.join(per[s])+'\n')
print(len(jobs))
