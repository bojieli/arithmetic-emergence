from meas import *
w=float(sys.argv[1])
for h,dt,L in [(1,.05,280),(.5,.025,280)]:
    for v,D in [(0,0)]+[(v,D) for v in [.04,.08] for D in [0,40,120]]:
      start=time.time();run(w,D,v,h,dt,L,240,style='mom')
      print(w,h,dt,L,v,D,time.time()-start,flush=True)
