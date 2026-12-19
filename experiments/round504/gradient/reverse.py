from run import *
def revjobs(lane):
 key='a' if lane==1 else 'b'
 yield (key*2,0,0,'mirror',2,.1,1100)
 for p in (['ab','cb'] if lane==1 else ['db','aa']):
    for j in (0,1,-1,2,-2):yield (p,220,j,'reverse',2,.1,1100)
 h,dt=(1.5,.1) if lane==1 else (2,.05)
 for j in (0,1,-1,2,-2): yield ('ab',220,j,'reverse',h,dt,1100)
if __name__=='__main__':
 for job in revjobs(int(sys.argv[1])):
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
