from run import *
def halfdelays(periods):
 d=np.array([0.])
 for p in periods:d=np.r_[d,d+p/2]
 return d
def dispatch(w,L,dt,S,v,D,delays,k,tail=2100,extend=None):
    T=round(2*S+D+max(delays))+tail if extend==None else extend
    run([],S,w,0,0,1,dt,L,T,style='rest')
    a=time.time()
    run(delays,S,w,D,v,1,dt,L,T,style=k)
    print(k,w,L,dt,S,v,D,T,time.time()-a,flush=True)
if __name__=='__main__':
 import subprocess
 original=subprocess.check_output
 def override(args,**kw):
    args[0]='./single';return original(args,**kw)
 subprocess.check_output=override
 w=float(sys.argv[1])
 from lock import plans
 for p in plans:dispatch(w,*p)
