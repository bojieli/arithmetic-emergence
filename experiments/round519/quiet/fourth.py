from run import *
gpu=int(sys.argv[1]);v=.016
for w in ([.394591845,.38798] if gpu==2 else [.407,.3894]):
 for speed in [0,v]:
    start=time.time()
    run([0],525,w,180 if speed else 0,speed,1,.05,905,1350,style='quad' if speed else 'rest')
    print(w,speed,time.time()-start,flush=True)
