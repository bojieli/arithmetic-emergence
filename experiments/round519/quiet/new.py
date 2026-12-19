from run import *
w=float(sys.argv[1])
for v in [0,.012,.024]:
 start=time.time()
 run([0],620,w,240 if v else 0,v,1,.05,1000,1600,style='fresh' if v else 'rest')
 print(w,v,time.time()-start,flush=True)
