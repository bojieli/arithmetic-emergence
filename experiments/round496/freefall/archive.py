from score import *
from long import plan
from extra import extras
from pathlib import Path
# Store central traces at full cadence for all jobs. Keep only counter-2 and scalar.
for lane in (2,1):
 for job in [*jobs(lane),*plan(lane),*extras(lane)]:
    if not Path(name(job)).exists():continue
    if job[3]=='rest':continue
    p,D,j,kind,h,dt,T=job
    z,W=read(job)
    for side in [0,1]:
        if side==1 and kind=='uniform':continue
        row=observe(job,1 if side else -1,40)
        rest=reference(p[side],h,dt,T)
        zfile=Path('compact') / (name(job)[:-4]+'_'+str(side)+'.npz')
        zfile.parent.mkdir(exist_ok=True)
        if zfile.exists():continue
        np.savez_compressed(zfile,x=row[0],v=row[1],phi=row[2],amp=row[3],gradient=row[4],rest=rest)
