from run import *
def extra():
 for dt in (.05,.1):
    for p in 'cb':
        yield(p,220,0,'flat',2,dt,1100)
        for j in ([0,1,-1,2,-2] if dt==.05 else [0]):
            yield(p,220,j,'mirror',2,dt,1100)
            if p=='c':yield(p,220,j,'reverse',2,dt,1100)
if __name__=='__main__':
 for job in extra():
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
