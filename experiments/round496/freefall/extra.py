from run import *
def extras(lane):
 h,dt=(1.5,.1) if lane==2 else (2,.05)
 for p in ('aa','bb'):yield(p,0,0,'rest',h,dt,1100)
 for D in (220,260):
    for p in ('aa','bb','ab'):yield(p,D,0,'pair',h,dt,1100)
if __name__=='__main__':
 for job in extras(int(sys.argv[1])):
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
