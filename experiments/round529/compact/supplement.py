from run import *
def more():
    yield ('a',0,0,'rest',1,.05,1100)
    for p in 'bc':
        for kind in ['uniform','reverse']:yield (p,220,0,kind,1,.05,1100)
    for j in [0,1,-1,2,-2]:yield ('b',220,j,'rad',2,.05,1100)
if __name__=='__main__':
 for job in more():
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
