from angular import *
def alljobs():
 for k in ('reverse','mirror'):
    for j in [1,-1,2,-2]:yield ('b',220,j,k,2,.05,1100)
 for k in ('rad','cut'):yield ('b',220,0,k,2,.05,1100)
if __name__=='__main__':
 for job in alljobs():
    if Path('w_'+name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
