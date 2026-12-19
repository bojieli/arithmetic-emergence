from run import *
w=.38798
v=float(sys.argv[1])
for v0 in ([0,v] if v==.016 else [v]):
 start=time.time();run([0],700,w,100 if v0 else 0,v0,1,.05,1040,1620,style='chosen' if v0 else 'rest')
 print(w,v0,time.time()-start,flush=True)
