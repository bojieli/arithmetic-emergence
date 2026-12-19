from run import *
def fine():
 for j in jobs():
    if j[-2]==.05:yield j[:-2]+(.025,1100)
if __name__=='__main__':
 for job in fine():
    if Path(name(job)).exists():continue
    t=time.time();run(job);print(name(job),time.time()-t,flush=True)
