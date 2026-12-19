from run import *
def extras(lane):
 own='c' if lane==2 else 'd'
 for key in [own,'a' if lane==2 else 'b']:yield(key*2,0,0,'rest',2,.05,1100)
 for D,dt in [(220,.05),(260,.1)]:
    for p in ([own*2,own+'a',own+'b']+(['cd'] if lane==2 else [])):
        yield(p,D,0,'pair',2,dt,1100)
if __name__=='__main__':
 for job in extras(int(sys.argv[1])):
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
