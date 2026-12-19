from run import *
def plan(lane):
 if lane==2:
    for h,dt in [(2,.2),(2,.1)]:
        for p in ('aa','bb'):yield (p,0,0,'rest',h,dt,1100)
        for D in (220,260):
            for p in ('aa','bb','ab'):
                yield(p,D,0,'pair',h,dt,1100)
                if dt==.2:yield(p,D,1,'pair',h,dt,1100)
 if lane==1:
    for D in (220,260):
        for p in ('bb','aa','ab'):
            for j,kind in [(-1,'pair'),(0,'unscaled')]:
                yield(p,D,j,kind,2,.2,1100)
if __name__=='__main__':
 for job in plan(int(sys.argv[1])):
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
