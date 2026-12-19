from run import *
def cuts():
    for k in ('source','clean'):yield('b',220,0,k,2,.05,1100)
    for j in (0,1,-1,2,-2):yield ('b',220,j,'cut',2,.05,1100)
if __name__=='__main__':
 for job in cuts():
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
