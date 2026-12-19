from run import *
from design import periods4,weight
multi=[0,462,782,1411,1803,2433,2753,3214]
other=[0,320,650,999,1769,2105,2428,3214]
sign=[1,-1,-1,1,-1,1,1,-1]
def signed(x):return [s*(t+1) for s,t in zip(sign,x)]
if __name__=='__main__':
 w=float(sys.argv[1]);dt=float(sys.argv[2]);L=int(sys.argv[3]);v=float(sys.argv[4])
 import run as runner,subprocess
 original=subprocess.check_output
 def override(args,**kw):
    args[0]='./echo';return original(args,**kw)
 runner.subprocess.check_output=override
 for k,delays in [('rest',[]),('multi',multi),('other',other)]:
    start=time.time()
    run(signed(delays),120,w,80,v if delays else 0,1,dt,L,5634,style=k)
    print(k,w,dt,L,v,time.time()-start,flush=True)
