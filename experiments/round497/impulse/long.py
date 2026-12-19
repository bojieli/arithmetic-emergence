from run import *
w=float(sys.argv[1])
for h,dt,L in [(1.5,.1,760),(1,.05,760),(1,.025,760),(.75,.05,760)]:
    for D,v in [(0,0),(240,.04),(480,.04),(120,.04),(0,.04),(240,.08),(480,.08),(120,.08),(0,.08)]:
        start=time.time();run(w,D,v,h,dt,L,720,style='long')
        print(w,h,dt,L,v,D,time.time()-start,flush=True)
