from run import *
import subprocess
sched=[]
for h,dt in [(2,.1),(2,.05),(1.5,.1)]:
 for tag in ['aa','bb']:sched.append((tag,0,0,'rest',h,dt,1100))
 for tag,kind in [('ab','pair'),('ab','reverse'),('aa','pair')]:
    if tag=='aa' and dt!=.1: continue
    for j in [0,-1,1,-2,2]:
        if tag=='aa' and j!=0:continue
        sched.append((tag,220,j,kind,h,dt,1100))
for job in sched:
    b=name(job)
    if Path('s'+b).exists():continue
    print('launch',b,flush=True)
    run(job)
    for trial in range(120):
        if Path('measure.py').exists():break
        time.sleep(2)
    subprocess.run([sys.executable,'measure.py',*map(str,job)],check=True)
    Path('scratch.npy').unlink()
    Path(b).unlink()
    print('done',b,flush=True)
