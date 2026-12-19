from run import *
def fine():
    yield ('b',0,0,'rest',2,.025,1100)
    for p,D in [('a',220),('d',300)]:
        yield(p,D,0,'uniform',2,.025,1100)
        for j in (0,1,-1):
            yield(p,D,j,'reverse',2,.025,1100)
if __name__=='__main__':
 for job in fine():
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
